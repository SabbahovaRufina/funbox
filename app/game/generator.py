import random
from app.models import Lobby
from app.game.models import GameSession, Catastrophe, Role, PlayerCard, PlayerState, CARD_FIELDS
from app.game.content import PROFESSION, HEALTH, BIO, HOBBY, PSYCHE, BAGGAGE, FACT, SPECIAL, CATASTROPHES, ROLES
from app.game.models import Phase
import math


FIELD_POOLS = {
    "profession": PROFESSION,
    "health": HEALTH,
    "bio": BIO,
    "psyche": PSYCHE,
    "hobby": HOBBY,
    "baggage": BAGGAGE,
    "fact": FACT,
    "special": SPECIAL,
}


def _deps_met(field: str, item: dict, chosen_keys: set[tuple[str, str]]) -> bool:
    """Все ли required-карты уже есть у игрока."""
    requires = item.get("requires") or []
    return all(tuple(req) in chosen_keys for req in requires)


def _pick_card(
    field: str,
    role_tag: str,
    gender: str,
    age: str | None,
    used_ids: set[str],
    rng: random.Random,
    chosen_keys: set[tuple[str, str]] | None = None,
    strict_tag: bool = False,
):
    pool = FIELD_POOLS[field]
    chosen_keys = chosen_keys or set()

    if role_tag == "neutral":
        allowed_tags = {"neutral"}
    elif strict_tag:
        allowed_tags = {role_tag}
    else:
        allowed_tags = {role_tag, "neutral"}

    def _gender_ok(it): return it["gender"] in (gender, "neutral")
    def _roles_ok(it):  return bool(set(it.get("roles", ["neutral"])) & allowed_tags)
    def _age_ok(it):
        if age is None:
            return True
        return bool(set(it.get("age", ["neutral"])) & {age, "neutral"})

    # жёсткий фильтр: гендер + роли + возраст + зависимости + уникальность
    candidates = [
        it for it in pool
        if _gender_ok(it)
        and _roles_ok(it)
        and _age_ok(it)
        and _deps_met(field, it, chosen_keys)
        and f"{field}:{it['id']}" not in used_ids
    ]

    # мягкие фолбэки по убыванию строгости
    if not candidates:
        candidates = [
            it for it in pool
            if _gender_ok(it) and _roles_ok(it) and _age_ok(it)
            and _deps_met(field, it, chosen_keys)
        ]
    if not candidates:
        candidates = [
            it for it in pool
            if _gender_ok(it) and _roles_ok(it) and _age_ok(it)
        ]
    if not candidates:
        candidates = [it for it in pool if _gender_ok(it)]

    item = rng.choice(candidates)
    used_ids.add(f"{field}:{item['id']}")
    return item


def _make_cards(
    role_tag: str,
    gender: str,
    used_ids: set[str],
    rng: random.Random,
) -> list[PlayerCard]:
    """
    Генерирует полный набор карт для одного игрока.
    Возраст определяется bio-картой — она пикается первой,
    дальше по нему фильтруются остальные карты.
    Карты с 'requires' выпадают только если у игрока уже есть нужные карты.
    """
    last_local: set[str] = set()
    chosen: dict[str, dict] = {}

    for _ in range(10):  # ретраи на случай «обратных» зависимостей
        local_used = set(used_ids)
        last_local = local_used

        # 1) bio — определяет возраст
        bio_item = _pick_card(
            "bio", role_tag, gender, age=None,
            used_ids=local_used, rng=rng, chosen_keys=set(),
        )
        bio_age = next(
            (a for a in bio_item.get("age", ["neutral"]) if a != "neutral"),
            "neutral",
        )

        chosen = {"bio": bio_item}
        chosen_keys: set[tuple[str, str]] = {("bio", bio_item["id"])}

        # 2) остальные карты — с учётом возраста и уже выбранного
        for field in FIELD_POOLS:
            if field == "bio":
                continue
            item = _pick_card(
                field, role_tag, gender, age=bio_age,
                used_ids=local_used, rng=rng,
                chosen_keys=chosen_keys,
                strict_tag=(field == "profession"),
            )
            chosen[field] = item
            chosen_keys.add((field, item["id"]))

        # 3) финальная проверка (вдруг зависимость указывает «вперёд»)
        if all(_deps_met(f, it, chosen_keys) for f, it in chosen.items()):
            used_ids.update(local_used)
            return [
                PlayerCard(
                    id=f"{field}:{item['id']}",
                    field=field,
                    title=item["title"],
                    description=item.get("description", ""),
                )
                for field, item in chosen.items()
            ]

    # если за 10 попыток не сошлось — отдаём что есть
    used_ids.update(last_local)
    return [
        PlayerCard(
            id=f"{field}:{item['id']}",
            field=field,
            title=item["title"],
            description=item.get("description", ""),
        )
        for field, item in chosen.items()
    ]


def _make_gender_list(total: int, rng: random.Random) -> list[str]:
    """
    Генерирует список полов для игроков.
    Мужчин: ceil(total / 2)
    Женщин: floor(total / 2)
    Возвращает перемешанный список (чтобы порядок был случайным).
    """
    males_count = math.ceil(total / 2)
    females_count = total - males_count
    genders = ["male"] * males_count + ["female"] * females_count
    rng.shuffle(genders)

    return genders


def _assign_role_tags(cat: Catastrophe, total: int, rng: random.Random) -> list[str]:
    """
    Раздает скрытые теги ролей для генерации карт.
    Идет строго по порядку тегов катастрофы (от важных к менее важным).
    На каждый тег выделяется РОВНО по 2 человека.
    Если на очередной тег не хватает 2 человек — этот тег и все последующие пропускаются,
    а оставшиеся игроки получают "neutral".
    """
    assigned = []

    for tag in cat.role_tags:
        if tag == "neutral":
            continue
        if len(assigned) + 2 <= total:
            assigned.extend([tag, tag])
        else:
            break
    while len(assigned) < total:
        assigned.append("neutral")
    rng.shuffle(assigned)

    return assigned


def generate_game(lobby: Lobby) -> GameSession:
    rng = random.Random()
    total = lobby.count_players()

    cat = Catastrophe(**rng.choice(CATASTROPHES))

    capacity = math.floor(total / 2)
    important_tags = cat.role_tags[:capacity]
    roles_dict = {r["id"]: r for r in ROLES}
    required_by_id = {r["id"]: r for r in cat.required_roles}

    role_pool = [
        Role(
            id=tag,
            title=roles_dict[tag]["title"],
            description=required_by_id.get(tag, {}).get("description", ""),
        )
        for tag in important_tags
        if tag in roles_dict
    ]

    genders = _make_gender_list(total, rng)
    role_tags = _assign_role_tags(cat, total, rng)

    used_ids: set[str] = set()
    players: dict[str, PlayerState] = {}
    for i, p in enumerate(lobby.all_players()):
        players[p.id] = PlayerState(
            player_id=p.id,
            role_tag=role_tags[i],
            gender=genders[i],
            cards=_make_cards(role_tags[i], genders[i], used_ids, rng),
        )

    return GameSession(
        code=lobby.code,
        catastrophe=cat,
        capacity=capacity,
        roles=role_pool,
        players=players,
        phase=Phase.SETUP,
        starting_count=total,
    )