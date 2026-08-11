# -*- coding: utf-8 -*-
"""Переводы исходного контента: русский живёт в seed_data.py, остальные языки — в JSON.

Держать четыре языка внутри seed_data.py нечитаемо, поэтому русский текст остаётся
исходником, а переводы лежат по файлу на язык: translations/en.json, ar.json, ky.json.
Ключ однозначно адресует поле конкретной записи:

    setting:<key>                          -> site_settings.value_<lang>
    content:<section>/<slug>:<field>       -> content_items.<field>_<lang>
    content:<section>/<slug>:extra:<path>  -> языковой словарь внутри JSON-поля extra
    service:<slug>:<field>                 -> services.<field>_<lang>
    article:<slug>:<field>                 -> articles.<field>_<lang>
    testimonial:<order>:<field>            -> testimonials.<field>_<lang>

Наложение только дозаполняет: значение, уже прописанное прямо в seed_data.py,
переводом из JSON не перетирается.
"""

import json
from pathlib import Path
from typing import Any, Iterator

from app.deps import DEFAULT_LANG, SUPPORTED_LANGS

TRANSLATIONS_DIR = Path(__file__).parent / "translations"

#: Языки, для которых существуют файлы переводов (все, кроме исходного русского).
OVERLAY_LANGS: tuple[str, ...] = tuple(l for l in SUPPORTED_LANGS if l != DEFAULT_LANG)

FIELDS: dict[str, tuple[str, ...]] = {
    "setting": ("value",),
    "content": ("title", "subtitle", "text"),
    "service": ("title", "description", "cta"),
    "article": ("title", "excerpt", "category", "body"),
    "testimonial": ("author_role", "text"),
}


def load(lang: str) -> dict[str, Any]:
    path = TRANSLATIONS_DIR / f"{lang}.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def i18n_nodes(value: Any, path: str = "") -> Iterator[tuple[str, dict]]:
    """Находит внутри extra словари вида {"ru": ...} — их разрешает resolve_i18n."""
    if isinstance(value, dict):
        if value and set(value) <= set(SUPPORTED_LANGS):
            yield path, value
            return
        for key, sub in value.items():
            yield from i18n_nodes(sub, f"{path}.{key}" if path else key)
    elif isinstance(value, list):
        for index, sub in enumerate(value):
            yield from i18n_nodes(sub, f"{path}[{index}]")


def row_keys(kind: str, row: dict) -> Iterator[tuple[str, str]]:
    """Пары (ключ перевода, имя поля) для одной записи — только там, где есть русский."""
    if kind == "setting":
        ident = row["key"]
    elif kind == "content":
        ident = f"{row['section']}/{row['slug']}"
    elif kind == "testimonial":
        ident = str(row["order"])
    else:
        ident = row["slug"]

    for field in FIELDS[kind]:
        if row.get(f"{field}_{DEFAULT_LANG}"):
            yield f"{kind}:{ident}:{field}", field

    for path, node in i18n_nodes(row.get("extra") or {}):
        if node.get(DEFAULT_LANG):
            yield f"{kind}:{ident}:extra:{path}", f"extra:{path}"


def _is_filled(row: dict, field: str, lang: str) -> bool:
    """Уже есть значение на этом языке (прописано прямо в seed_data)?"""
    if field.startswith("extra:"):
        path = field.split(":", 1)[1]
        for node_path, node in i18n_nodes(row.get("extra") or {}):
            if node_path == path:
                return bool(node.get(lang))
        return False
    return bool(row.get(f"{field}_{lang}"))


def _assign(row: dict, field: str, lang: str, value: Any) -> bool:
    """Проставляет перевод, если поле ещё пустое. True — если что-то записали."""
    if field.startswith("extra:"):
        path = field.split(":", 1)[1]
        for node_path, node in i18n_nodes(row.get("extra") or {}):
            if node_path == path:
                if node.get(lang):
                    return False
                node[lang] = value
                return True
        return False

    column = f"{field}_{lang}"
    if row.get(column):
        return False
    row[column] = value
    return True


def apply_translations(tables: dict[str, list[dict]]) -> dict[str, Any]:
    """Накладывает переводы на списки сидера. Возвращает сводку для диагностики."""
    report: dict[str, Any] = {"applied": {}, "missing": {}, "unknown": {}}

    for lang in OVERLAY_LANGS:
        translations = load(lang)
        seen: set[str] = set()
        applied = 0
        missing: list[str] = []

        for kind, rows in tables.items():
            for row in rows:
                for key, field in row_keys(kind, row):
                    seen.add(key)
                    value = translations.get(key)
                    if value in (None, ""):
                        if not _is_filled(row, field, lang):
                            missing.append(key)
                        continue
                    if _assign(row, field, lang, value):
                        applied += 1

        report["applied"][lang] = applied
        report["missing"][lang] = missing
        report["unknown"][lang] = sorted(set(translations) - seen)

    return report


def source_keys(tables: dict[str, list[dict]]) -> dict[str, Any]:
    """Все переводимые ключи с русским исходником — основа для файлов переводов."""
    out: dict[str, Any] = {}
    for kind, rows in tables.items():
        for row in rows:
            for key, field in row_keys(kind, row):
                if field.startswith("extra:"):
                    path = field.split(":", 1)[1]
                    node = next(n for p, n in i18n_nodes(row["extra"]) if p == path)
                    out[key] = node[DEFAULT_LANG]
                else:
                    out[key] = row[f"{field}_{DEFAULT_LANG}"]
    return out
