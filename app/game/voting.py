import random
from dataclasses import dataclass

from .models import GameSession, VotingRound, Vote, Phase


TOTAL_ROUNDS = 4


# --- расписание выбываний ---

def eliminations_for_round(total_players: int, round_number: int) -> int:
    """
    Сколько игроков выбывает в указанном раунде голосования.

    Расписание зависит от общего числа игроков на старте игры:
        3-4   -> [0, 0, 1, 1]
        5-6   -> [0, 1, 1, 1]
        7-8   -> [1, 1, 1, 1]
        9-10  -> [1, 1, 1, 2]
        11-12 -> [1, 1, 2, 2]
    """
    if total_players <= 4:
        schedule = [0, 0, 1, 1]
    elif total_players <= 6:
        schedule = [0, 1, 1, 1]
    elif total_players <= 8:
        schedule = [1, 1, 1, 1]
    elif total_players <= 10:
        schedule = [1, 1, 1, 2]
    else:
        schedule = [1, 1, 2, 2]

    if round_number < 1 or round_number > len(schedule):
        return 0
    return schedule[round_number - 1]


# --- игровое состояние ---

def alive_players(game: GameSession) -> list[str]:
    """Список id всех живых (не выбывших) игроков."""
    return [pid for pid in game.players if pid not in game.eliminated]


def valid_targets(game: GameSession, voter_id: str) -> set[str]:
    """Множество id игроков, за которых может проголосовать voter_id
    (живые, кроме себя самого)."""
    alive = set(alive_players(game))
    alive.discard(voter_id)
    return alive


def all_alive_voted(game: GameSession) -> bool:
    """True, если все живые уже сделали ход (проголосовали или воздержались)."""
    vr = game.voting_round
    if not vr or vr.finished:
        return False
    return all(pid in vr.votes for pid in alive_players(game))


# --- старт раунда ---

def start_voting_round(game: GameSession) -> VotingRound:
    """Создаёт новый раунд голосования и переводит игру в Phase.VOTING."""
    round_number = game.reveal_rounds_done
    if round_number < 1:
        round_number = 1

    eliminations = eliminations_for_round(game.starting_count, round_number)

    vr = VotingRound(round_number=round_number, eliminations=eliminations)
    game.voting_round = vr
    game.phase = Phase.VOTING
    return vr


# --- приём голоса ---

@dataclass
class VoteResult:
    ok: bool
    reason: str = ""
    all_voted: bool = False


def cast_vote(
    game: GameSession,
    voter_id: str,
    target_ids: list[str],
) -> VoteResult:
    """
    Принимает голос игрока.

    target_ids=[] — воздержание (валидный ход, закрывает раунд).
    target_ids содержит 1 или 2 id — голос против них.
    Невалидные/дублирующиеся/чужие/выбывшие цели молча отбрасываются;
    максимум 2 цели. Если после фильтрации ничего не осталось — это
    фактически воздержание.
    """
    vr = game.voting_round
    if not vr or vr.finished:
        return VoteResult(ok=False, reason="no_active_round")
    if game.phase != Phase.VOTING:
        return VoteResult(ok=False, reason="wrong_phase")

    if voter_id not in game.players:
        return VoteResult(ok=False, reason="unknown_voter")
    if voter_id in game.eliminated:
        return VoteResult(ok=False, reason="eliminated")
    if voter_id in vr.votes:
        return VoteResult(ok=False, reason="already_voted")

    valid = valid_targets(game, voter_id)

    picked: list[str] = []
    for tid in target_ids or []:
        if tid in picked:
            continue
        if tid not in valid:
            continue
        picked.append(tid)
        if len(picked) >= 2:
            break

    vr.votes[voter_id] = Vote(voter_id=voter_id, target_ids=picked)

    all_voted = all(pid in vr.votes for pid in alive_players(game))
    return VoteResult(ok=True, all_voted=all_voted)


# --- закрытие раунда ---

def finish_voting_round(game: GameSession) -> list[str]:
    """
    Закрывает текущий раунд голосования, определяет выбывших.
    Возвращает список id выбывших в этом раунде (может быть пустым).

    Правила подсчёта:
      * учитываются только голоса по живым целям;
      * если eliminations == 0 или живых <= 1 — никто не выбывает;
      * сортировка по числу голосов desc;
      * ничья на границе выбывания — случайный выбор из группы
        (в т.ч. если у всех 0 голосов — рандом среди всех живых).
    """
    vr = game.voting_round
    if not vr or vr.finished:
        return []

    alive = alive_players(game)
    alive_set = set(alive)

    if vr.eliminations <= 0 or len(alive) <= 1:
        vr.finished = True
        vr.eliminated = []
        return []

    # подсчёт голосов только по живым целям
    counts: dict[str, int] = {pid: 0 for pid in alive}
    for vote in vr.votes.values():
        for tid in vote.target_ids:
            if tid in alive_set:
                counts[tid] += 1

    # группировка по числу голосов (desc)
    by_votes: dict[int, list[str]] = {}
    for pid, n in counts.items():
        by_votes.setdefault(n, []).append(pid)

    eliminated_now: list[str] = []
    slots = vr.eliminations

    for n in sorted(by_votes.keys(), reverse=True):
        if slots <= 0:
            break
        group = by_votes[n]
        if len(group) <= slots:
            eliminated_now.extend(group)
            slots -= len(group)
        else:
            # ничья на границе — случайный выбор
            random.shuffle(group)
            eliminated_now.extend(group[:slots])
            slots = 0

    vr.eliminated = eliminated_now
    vr.finished = True
    game.eliminated.extend(eliminated_now)
    return eliminated_now