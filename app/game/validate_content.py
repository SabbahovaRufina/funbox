"""Валидатор content.py.

Проверяет:
  1. Уникальность id (внутри пула — error, между пулами — warning).
  2. Наличие обязательных полей: gender, roles, age (+ id, title).
  3. Строгое соответствие значений:
       gender ∈ {male, female, neutral}                (строка, не список)
       roles  ⊂ {id из ROLES}                         (непустой список)
       age    ⊂ {young, middle, old, neutral}         (непустой список)

Запуск:
    python -m app.game.validate_content
    # exit 0 — чисто, exit 1 — есть ошибки
"""
from __future__ import annotations
from dataclasses import dataclass

from .content import (
    ROLES, GENDER_TAGS, AGE_TAGS,
    PROFESSION, BIO, HEALTH, HOBBY, PSYCHE, BAGGAGE, FACT, SPECIAL, ACTION,
)


POOLS: dict[str, list[dict]] = {
    "PROFESSION": PROFESSION,
    "BIO":        BIO,
    "HEALTH":     HEALTH,
    "HOBBY":      HOBBY,
    "PSYCHE":     PSYCHE,
    "BAGGAGE":    BAGGAGE,
    "FACT":       FACT,
    "SPECIAL":    SPECIAL,
    "ACTION":     ACTION,
}

ROLE_IDS: set[str] = {r["id"] for r in ROLES}


# --- Какие поля обязательны в каждом элементе -----------------------------
# По умолчанию требуем все три (gender, roles, age) — как вы просили.
# Если SPECIAL/ACTION временно не заполнены — раскомментируйте послабление
# ниже, и валидатор перестанет ругаться на отсутствие этих полей именно там.
REQUIRED_FIELDS: dict[str, tuple[str, ...]] = {
    name: ("id", "title", "gender", "roles", "age")
    for name in POOLS
}
# REQUIRED_FIELDS["SPECIAL"] = ("id", "title", "description")
# REQUIRED_FIELDS["ACTION"]  = ("id", "title", "description")


# --- Правила для enum-полей ------------------------------------------------
# Каждая функция возвращает (ok, ожидание_текстом).
ENUM_VALIDATORS = {
    "gender": lambda v: (
        isinstance(v, str) and v in GENDER_TAGS,
        f"строка из {sorted(GENDER_TAGS)}",
    ),
    "roles": lambda v: (
        isinstance(v, list)
        and len(v) > 0
        and all(isinstance(x, str) and x in ROLE_IDS for x in v),
        f"непустой список из {sorted(ROLE_IDS)}",
    ),
    "age": lambda v: (
        isinstance(v, list)
        and len(v) > 0
        and all(isinstance(x, str) and x in AGE_TAGS for x in v),
        f"непустой список из {sorted(AGE_TAGS)}",
    ),
}


@dataclass
class Issue:
    level: str          # "error" | "warning"
    pool: str
    item_id: str | None
    message: str

    def __str__(self) -> str:
        return (
            f"[{self.level.upper():7}] {self.pool:<12} "
            f"{str(self.item_id or '-'):<42} {self.message}"
        )


# ---------- проверка одного элемента ----------

def _validate_item(
    pool: str,
    item: dict,
    seen_local: set[str],
    seen_global: dict[str, str],
) -> list[Issue]:
    out: list[Issue] = []

    if not isinstance(item, dict):
        return [Issue("error", pool, None, f"элемент не dict: {item!r}")]

    # ---- id (уникальность) ----
    iid = item.get("id")
    if not isinstance(iid, str) or not iid.strip():
        out.append(Issue("error", pool, None, "id отсутствует или пуст"))
        iid = None
    else:
        if iid in seen_local:
            out.append(Issue("error", pool, iid, "дубликат id внутри пула"))
        seen_local.add(iid)

        prev_pool = seen_global.get(iid)
        if prev_pool is not None and prev_pool != pool:
            out.append(Issue(
                "warning", pool, iid,
                f"id также встречается в {prev_pool}",
            ))
        else:
            seen_global.setdefault(iid, pool)

    # ---- обязательные поля + их валидация ----
    for f in REQUIRED_FIELDS[pool]:
        if f not in item:
            out.append(Issue("error", pool, iid, f"отсутствует поле {f!r}"))
            continue

        v = item[f]
        if v is None or (isinstance(v, str) and not v.strip()):
            out.append(Issue("error", pool, iid, f"поле {f!r} пустое"))
            continue

        checker = ENUM_VALIDATORS.get(f)
        if checker is not None:
            ok, expected = checker(v)
            if not ok:
                out.append(Issue(
                    "error", pool, iid,
                    f"поле {f!r}={v!r}: ожидается {expected}",
                ))

    # ---- description, если есть, должен быть строкой ----
    if "description" in item and not isinstance(item["description"], str):
        out.append(Issue("error", pool, iid, "description должен быть строкой"))

    return out


# ---------- проверка пулов ----------

def validate_pools() -> list[Issue]:
    issues: list[Issue] = []
    seen_global: dict[str, str] = {}

    for pool_name, pool in POOLS.items():
        if not isinstance(pool, list):
            issues.append(Issue("error", pool_name, None, "пул не список"))
            continue
        if not pool:
            issues.append(Issue("warning", pool_name, None, "пул пуст"))
            continue

        seen_local: set[str] = set()
        for item in pool:
            issues.extend(_validate_item(pool_name, item, seen_local, seen_global))

    return issues


# ---------- проверка ROLES ----------

def validate_roles() -> list[Issue]:
    issues: list[Issue] = []
    seen: set[str] = set()

    if not isinstance(ROLES, list) or not ROLES:
        return [Issue("error", "ROLES", None, "ROLES пуст или не список")]

    for r in ROLES:
        if not isinstance(r, dict):
            issues.append(Issue("error", "ROLES", None, f"элемент не dict: {r!r}"))
            continue
        rid = r.get("id")
        if not isinstance(rid, str) or not rid.strip():
            issues.append(Issue("error", "ROLES", None, "роль без id"))
            continue
        if rid in seen:
            issues.append(Issue("error", "ROLES", rid, "дубликат id роли"))
        seen.add(rid)
        if not isinstance(r.get("title"), str) or not r["title"].strip():
            issues.append(Issue("error", "ROLES", rid, "роль без title"))

    return issues


# ---------- агрегатор + отчёт ----------

def validate_all() -> list[Issue]:
    return validate_roles() + validate_pools()


def report(issues: list[Issue]) -> bool:
    for i in issues:
        print(i)
    err = sum(1 for i in issues if i.level == "error")
    wrn = sum(1 for i in issues if i.level == "warning")
    print(f"\nОшибок: {err}, предупреждений: {wrn}")
    return err == 0


if __name__ == "__main__":
    import sys
    sys.exit(0 if report(validate_all()) else 1)