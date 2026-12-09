from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import time
import asyncio

from .lobby import lobby_store
from .manager import manager
from .models import MIN_PLAYERS
from .game.generator import generate_game
from .game import reveal as reveal_mod
from .game.models import Phase

app = FastAPI(title="Jackbox Lite")

STATIC_DIR = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


# реестр фоновых задач по коду лобби (чтобы не плодить дубли)
_reveal_tasks: dict[str, asyncio.Task] = {}
_reveal_tick_tasks: dict[str, asyncio.Task] = {}
# локи на игру (по коду лобби) — защита от гонок reveal
_game_locks: dict[str, asyncio.Lock] = {}

GRACE_SECONDS = 300.0

def _remaining_seconds(game) -> int:
    r = getattr(game, "reveal_round", None)
    if not r or r.deadline is None:
        return 0
    return max(0, round(r.deadline - time.monotonic()))

def _game_lock(code: str) -> asyncio.Lock:
    """Возвращает asyncio.Lock для указанного лобби, создавая его при первом обращении."""
    return _game_locks.setdefault(code, asyncio.Lock())


@app.get("/")
async def root():
    return FileResponse(STATIC_DIR / "landing.html")

@app.get("/host")
async def host_page():
    return FileResponse(STATIC_DIR / "host.html")

@app.get("/player")
async def player_page():
    return FileResponse(STATIC_DIR / "player.html")


# --- HTTP ---

@app.post("/lobby")
async def create_lobby():
    """Хост создаёт лобби и получает код."""
    lobby = lobby_store.create()
    return {"code": lobby.code}


@app.get("/lobby/{code}/exists")
async def lobby_exists(code: str):
    """Проверяет, существует ли лобби с указанным кодом."""
    lobby = lobby_store.get(code)
    return {"exists": lobby is not None}

# --- WebSocket: хост ---

@app.websocket("/ws/host/{code}")
async def ws_host(websocket: WebSocket, code: str):
    """WebSocket хоста лобби: приём сообщений и очистка при отключении."""
    code = code.upper()
    lobby = lobby_store.get(code)
    if not lobby:
        await websocket.close(code=4004)
        return

    lobby.host_connected = True
    lobby.host_disconnected_at = None
    await manager.connect_host(code, websocket)

    # полный snapshot вместо одиночного players_update
    await _send_host_snapshot(code)

    try:
        while True:
            msg = await websocket.receive_json()
            await handle_host_message(code, msg)
    except WebSocketDisconnect:
        pass
    finally:
        manager.disconnect_host(code)
        lobby = lobby_store.get(code)
        if lobby:
            lobby.host_connected = False
            lobby.host_disconnected_at = time.monotonic()
        asyncio.create_task(_cleanup_lobby_later(code, GRACE_SECONDS))


async def handle_host_message(code: str, msg: dict) -> None:
    """Обрабатывает сообщение от хоста лобби по его типу."""
    lobby = lobby_store.get(code)
    if not lobby:
        return

    mtype = msg.get("type")

    if mtype == "start_game":
        if lobby.started:
            await manager.send_to_host(code, {"type": "error", "data": {"reason": "already_started"}})
            return
        if not lobby.can_start():
            await manager.send_to_host(code, {
                "type": "error",
                "data": {
                    "reason": "not_enough_players",
                    "need": MIN_PLAYERS,
                    "have": lobby.count_players(),
                },
            })
            return

        lobby.started = True
        lobby.game = generate_game(lobby)
        # 1) хосту — катастрофа
        await manager.broadcast_all(code, {
            "type": "catastrophe",
            "data": _catastrophe_payload(lobby.game, lobby),
        })

        # 2) каждому игроку — его карты
        for player_id, state in lobby.game.players.items():
            await manager.send_to_player(code, player_id, {
                "type": "your_cards",
                "data": {
                    "role_tag": state.role_tag,
                    "gender": state.gender,
                    "cards": [
                        {"id": c.id, "field": c.field, "title": c.title,
                         "description": c.description}
                        for c in state.cards
                    ],
                },
            })

        # 3) всем — сигнал, что игра началась
        await manager.broadcast_all(code, {"type": "game_started", "data": {}})

        # 4) ждём, пока все игроки изучат карты и нажмут «Готов»
        await _broadcast_ready_update(code)

    elif mtype == "ping":
        await manager.send_to_host(code, {"type": "pong"})


# --- WebSocket: игрок ---

@app.websocket("/ws/player/{code}")
async def ws_player(
    websocket: WebSocket,
    code: str,
    name: str = "Player",
    player_id: str | None = None,
):
    """WebSocket игрока: вход в лобби, реконнект по player_id, очистка при выходе."""
    code = code.upper()
    lobby = lobby_store.get(code)
    if not lobby:
        await websocket.close(code=4004)
        return

    is_reconnect = bool(player_id and player_id in lobby.players)

    if is_reconnect:
        player = lobby.players[player_id]
        player.connected = True
        player.disconnected_at = None
    else:
        name = name.strip()
        if not name:
            await websocket.close(code=4001)
            return
        if lobby.is_name_too_long(name):
            await websocket.close(code=4005)
            return
        if lobby.is_name_taken(name):
            await websocket.close(code=4002)
            return
        if not lobby.can_accept_players():
            await websocket.close(4003)
            return
        player = lobby.add_player(name=name)
        player.connected = True

    await manager.connect_player(code, player.id, websocket)

    # полный snapshot вместо разрозненных welcome/players_update
    await _send_player_snapshot(code, player.id)

    try:
        while True:
            msg = await websocket.receive_json()
            await handle_player_message(code, player.id, msg)
    except WebSocketDisconnect:
        pass
    finally:
        manager.disconnect_player(code, player.id)
        lobby = lobby_store.get(code)
        if lobby:
            p = lobby.players.get(player.id)
            if p:
                p.connected = False
                p.disconnected_at = time.monotonic()
            await manager.broadcast_all(code, {
                "type": "players_update",
                "data": [p.to_dict() for p in lobby.all_players()],
            })
        asyncio.create_task(_cleanup_player_later(code, player.id, GRACE_SECONDS))


async def handle_player_message(code: str, player_id: str, msg: dict) -> None:
    mtype = msg.get("type")

    if mtype == "ping":
        await manager.send_to_player(code, player_id, {"type": "pong"})
        return

    if mtype == "player_ready":
        lobby = lobby_store.get(code)
        if not lobby or not lobby.game:
            return
        game = lobby.game
        if game.phase != Phase.SETUP:
            return
        st = game.players.get(player_id)
        if not st or st.ready:
            return
        st.ready = True
        all_ready = all(s.ready for s in game.players.values())
        await _broadcast_ready_update(code)
        if all_ready:
            await _start_first_reveal(code)
        return

    if mtype == "reveal_cards":
        lobby = lobby_store.get(code)
        if not lobby or not lobby.game:
            return
        game = lobby.game
        if game.phase != Phase.REVEAL:
            await manager.send_to_player(code, player_id, {
                "type": "error", "data": {"reason": "wrong_phase"},
            })
            return

        card_ids = msg.get("data", {}).get("card_ids", [])
        if not isinstance(card_ids, list):
            card_ids = []

        async with _game_lock(code):
            result = reveal_mod.apply_reveal(game, player_id, card_ids)

        if not result.ok:
            await manager.send_to_player(code, player_id, {
                "type": "error", "data": {"reason": result.reason},
            })
            return

        # подтверждение игроку
        await manager.send_to_player(code, player_id, {
            "type": "reveal_ack",
            "data": {"revealed": result.revealed},
        })

        # всем — что раскрыто (хосту нужно для экрана)
        await manager.broadcast_all(code, {
            "type": "cards_revealed",
            "data": {
                "player_id": player_id,
                "cards": [
                    _card_public(game, player_id, cid)
                    for cid in result.revealed
                ],
            },
        })

        if result.round_finished:
            await _on_reveal_round_finished(code)


def _start_reveal_timeout_task(code: str) -> None:
    """
    Запускает фоновый процесс (asyncio.Task), который будет следить
    за таймером текущего хода.

    1. Если для этого лобби уже есть активный таймер — отменяет его (чтобы не было дублей).
    2. Определяет on_event — что делать, когда время выйдет
       (разослать сообщение о таймауте и передать ход следующему).
    3. Запускает фоновую задачу и сохраняет её в реестре _reveal_tasks.
    """
    old = _reveal_tasks.pop(code, None)
    if old and not old.done():
        old.cancel()

    async def on_event(c: str, evt: dict) -> None:
        await manager.broadcast_all(c, evt)
        if "next_player_id" in evt["data"] and evt["data"]["next_player_id"]:
            lobby = lobby_store.get(c)
            if lobby and lobby.game:
                r = lobby.game.reveal_round
                remaining = (
                    max(0, round(r.deadline - time.monotonic()))
                    if (r and r.deadline) else 0
                )
                await manager.broadcast_all(c, {
                    "type": "reveal_turn",
                    "data": {
                        "current_player_id": evt["data"]["next_player_id"],
                        # было: lobby.game.reveal_round.duration
                        "deadline_in": remaining,
                    },
                })

    lobby = lobby_store.get(code)
    if not lobby or not lobby.game:
        return

    task = asyncio.create_task(
        reveal_mod.run_reveal_timeout(
            lobby.game, code, on_event, _game_lock(code)
        )
    )
    _reveal_tasks[code] = task
    _start_reveal_tick_task(code)


def _ready_payload(game) -> dict:
    ready_ids = [pid for pid, st in game.players.items() if st.ready]
    return {
        "ready_ids": ready_ids,
        "ready_count": len(ready_ids),
        "total": len(game.players),
    }


async def _broadcast_ready_update(code: str) -> None:
    lobby = lobby_store.get(code)
    if not lobby or not lobby.game:
        return
    await manager.broadcast_all(code, {
        "type": "ready_update",
        "data": _ready_payload(lobby.game),
    })


async def _start_first_reveal(code: str) -> None:
    """Стартует первый reveal-раунд, только если все игроки готовы."""
    async with _game_lock(code):
        lobby = lobby_store.get(code)
        if not lobby or not lobby.game:
            return
        game = lobby.game
        if game.phase != Phase.SETUP:
            return
        if not game.players or not all(s.ready for s in game.players.values()):
            return
        for st in game.players.values():
            st.ready = True
        rr = reveal_mod.start_reveal_round(game, duration=60)
        payload = {
            "type": "reveal_started",
            "data": {
                "round_number": rr.round_number,
                "reveal_limit": rr.reveal_limit,
                "order": rr.order,
                "current_player_id": reveal_mod.current_player_id(game),
                "deadline_in": max(0, round(rr.deadline - time.monotonic())) if rr.deadline else 0,
            },
        }
    await manager.broadcast_all(code, payload)
    _start_reveal_timeout_task(code)


def _card_public(game, player_id: str, card_id: str) -> dict:
    st = game.players[player_id]
    for c in st.cards:
        if c.id == card_id:
            return {"id": c.id, "field": c.field,
                    "title": c.title, "description": c.description}
    return {"id": card_id}


async def _on_reveal_round_finished(code: str) -> None:
    lobby = lobby_store.get(code)
    if not lobby or not lobby.game:
        return
    game = lobby.game

    await manager.broadcast_all(code, {
        "type": "reveal_round_finished",
        "data": {
            "round_number": game.reveal_round.round_number,
            "rounds_done": game.reveal_rounds_done,
        },
    })

    # Дальше два варианта:
    #  A) авто-старт следующего круга (пока у кого-то есть нераскрытые карты)
    #  B) ждать команды хоста
    # Возьмём A с лимитом: пока есть у кого раскрывать — следующий круг.
    has_unrevealed = any(
        len(reveal_mod.revealed_for(game, pid)) < len(st.cards)
        for pid, st in game.players.items()
    )
    if has_unrevealed:
        rr = reveal_mod.start_reveal_round(game, duration=60)
        await manager.broadcast_all(code, {
            "type": "reveal_started",
            "data": {
                "round_number": rr.round_number,
                "reveal_limit": rr.reveal_limit,
                "order": rr.order,
                "current_player_id": reveal_mod.current_player_id(game),
                # было: "deadline_in": rr.duration,
                "deadline_in": max(0, round(rr.deadline - time.monotonic())) if rr.deadline else 0,
            },
        })
        _start_reveal_timeout_task(code)
    else:
        game.phase = Phase.VOTING
        await manager.broadcast_all(code, {
            "type": "phase_changed", "data": {"phase": "voting"},
        })

def _start_reveal_tick_task(code: str) -> None:
    """
    Каждые 2 с рассылает фактический remaining — клиенты по нему ресинкаются.
    Завершается, когда раунд закрыт (finished / deadline is None).
    """
    old = _reveal_tick_tasks.pop(code, None)
    if old and not old.done():
        old.cancel()

    async def run():
        try:
            while True:
                await asyncio.sleep(2.0)
                lobby = lobby_store.get(code)
                if not lobby or not lobby.game:
                    return
                r = lobby.game.reveal_round
                if not r or r.finished or r.deadline is None:
                    return
                remaining = max(0.0, r.deadline - time.monotonic())
                await manager.broadcast_all(code, {
                    "type": "reveal_tick",
                    "data": {
                        "current_player_id": reveal_mod.current_player_id(lobby.game),
                        "remaining": remaining,
                        "round_number": r.round_number,
                    },
                })
        except asyncio.CancelledError:
            pass

    _reveal_tick_tasks[code] = asyncio.create_task(run())


async def _send_host_snapshot(code: str) -> None:
    """Отправляет хосту полное состояние — для реконнекта после F5."""
    lobby = lobby_store.get(code)
    if not lobby:
        return

    await manager.send_to_host(code, {
        "type": "players_update",
        "data": [p.to_dict() for p in lobby.all_players()],
    })

    g = lobby.game
    if not g or not lobby.started:
        return

    await manager.send_to_host(code, {
        "type": "catastrophe",
        "data": _catastrophe_payload(g, lobby),
    })
    await manager.send_to_host(code, {"type": "game_started", "data": {}})

    if g.phase == Phase.REVEAL and g.reveal_round and not g.reveal_round.finished:
        rr = g.reveal_round
        await manager.send_to_host(code, {
            "type": "reveal_started",
            "data": {
                "round_number": rr.round_number,
                "reveal_limit": rr.reveal_limit,
                "order": rr.order,
                "current_player_id": reveal_mod.current_player_id(g),
                "deadline_in": _remaining_seconds(g),
            },
        })

    elif g.phase == Phase.VOTING:
        await manager.send_to_host(code, {
            "type": "phase_changed", "data": {"phase": "voting"},
        })
    elif g.phase == Phase.SETUP:
        await manager.send_to_host(code, {
            "type": "ready_update",
            "data": _ready_payload(g),
        })


    for pid, ids in g.revealed.items():
        if not ids:
            continue
        await manager.send_to_host(code, {
            "type": "cards_revealed",
            "data": {
                "player_id": pid,
                "cards": [_card_public(g, pid, cid) for cid in ids],
            },
        })

async def _send_player_snapshot(code: str, player_id: str) -> None:
    """Отправляет игроку полное состояние — для реконнекта после F5."""
    lobby = lobby_store.get(code)
    if not lobby:
        return
    player = lobby.players.get(player_id)
    if not player:
        return

    await manager.send_to_player(code, player_id, {
        "type": "welcome",
        "data": {"player_id": player.id, "name": player.name},
    })
    await manager.broadcast_all(code, {
        "type": "players_update",
        "data": [p.to_dict() for p in lobby.all_players()],
    })

    g = lobby.game
    if not g:
        return

    await manager.send_to_player(code, player_id, {
        "type": "catastrophe",
        "data": _catastrophe_payload(g, lobby),
    })

    st = g.players.get(player_id)
    if st:
        await manager.send_to_player(code, player_id, {
            "type": "your_cards",
            "data": {
                "role_tag": st.role_tag,
                "gender": st.gender,
                "cards": [
                    {"id": c.id, "field": c.field,
                     "title": c.title, "description": c.description}
                    for c in st.cards
                ],
            },
        })

    await manager.send_to_player(code, player_id, {"type": "game_started", "data": {}})

    if g.phase == Phase.REVEAL and g.reveal_round and not g.reveal_round.finished:
        rr = g.reveal_round
        await manager.send_to_player(code, player_id, {
            "type": "reveal_started",
            "data": {
                "round_number": rr.round_number,
                "reveal_limit": rr.reveal_limit,
                "order": rr.order,
                "current_player_id": reveal_mod.current_player_id(g),
                "deadline_in": _remaining_seconds(g),
            },
        })

    elif g.phase == Phase.VOTING:
        await manager.send_to_player(code, player_id, {
            "type": "phase_changed", "data": {"phase": "voting"},
        })
    elif g.phase == Phase.SETUP:
        await manager.send_to_player(code, player_id, {
            "type": "ready_update",
            "data": _ready_payload(g),
        })

    for pid, ids in g.revealed.items():
        if not ids:
            continue
        await manager.send_to_player(code, player_id, {
            "type": "cards_revealed",
            "data": {
                "player_id": pid,
                "cards": [_card_public(g, pid, cid) for cid in ids],
            },
        })

async def _cleanup_player_later(code: str, player_id: str, grace: float) -> None:
    """Через grace секунд удаляет игрока, если он так и не вернулся."""
    await asyncio.sleep(grace)
    lobby = lobby_store.get(code)
    if not lobby:
        return
    p = lobby.players.get(player_id)
    if p and not p.connected:
        lobby.remove_player(player_id)
        await manager.broadcast_all(code, {
            "type": "players_update",
            "data": [p.to_dict() for p in lobby.all_players()],
        })
        g = lobby.game
        if g and g.phase == Phase.SETUP:
            await _broadcast_ready_update(code)
            if g.players and all(s.ready for s in g.players.values()):
                await _start_first_reveal(code)
    lobby_store.delete_if_empty(code)

async def _cleanup_lobby_later(code: str, grace: float) -> None:
    """Через grace секунд удаляет лобби, если хост и игроки не вернулись."""
    await asyncio.sleep(grace)
    lobby = lobby_store.get(code)
    if not lobby:
        return
    if lobby.host_connected:
        return
    if any(p.connected for p in lobby.players.values()):
        return

    lobby_store.delete_if_empty(code)

    if not lobby_store.get(code):
        t = _reveal_tasks.pop(code, None)
        if t and not t.done():
            t.cancel()
        t2 = _reveal_tick_tasks.pop(code, None)
        if t2 and not t2.done():
            t2.cancel()
        _game_locks.pop(code, None)


def _catastrophe_payload(game, lobby) -> dict:
    c = game.catastrophe
    return {
        "title": c.title,
        "description": c.description,   # катастрофа
        "bunker": c.bunker,             # бункер
        "required_roles": [             # только роли, попавшие в игру
            {"id": r.id, "title": r.title, "description": r.description}
            for r in game.roles
        ],
        "goals": c.goals,               # цели команды
        "capacity": game.capacity,
        "players_count": lobby.count_players(),
    }

