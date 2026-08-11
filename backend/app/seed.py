# -*- coding: utf-8 -*-
"""Идемпотентный сидер: наполняет БД содержимым макета sarakhsi-site.html.

Запуск:
    docker compose exec backend python -m app.seed          # добавить недостающие записи
    docker compose exec backend python -m app.seed --fill   # + дозаполнить пустые поля
    docker compose exec backend python -m app.seed --force  # перезаписать значения

Три режима отличаются отношением к уже существующим строкам:

    (по умолчанию)  строка есть — не трогаем вовсе;
    --fill          заполняем только те поля, которые сейчас пусты, — так в базу
                    попадают новые переводы, не затирая правки из админки;
    --force         возвращаем все поля к исходным значениям из макета.

`--fill` безопасен при каждом деплое: он не может изменить непустое значение.
Единственный побочный эффект — поле, намеренно очищенное через админку, будет
заполнено снова.
"""

import argparse
import sys

from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.orm.attributes import flag_modified

from app.db import SessionLocal
from app.deps import DEFAULT_LANG, SUPPORTED_LANGS
from app.models import Article, ContentItem, Service, SiteSetting, Testimonial
from app.seed_data import ARTICLES, CONTENT, SERVICES, SETTINGS, TESTIMONIALS, TRANSLATION_REPORT


def _deep_fill(current, incoming) -> bool:
    """Добавляет в current то, чего в нём нет; существующие значения не трогает.

    Нужно для JSON-поля extra: у языковых словарей вида {"ru": …} появляются
    новые языки, а уже отредактированные значения должны остаться как есть.
    """
    changed = False
    for key, value in incoming.items():
        if key not in current or current[key] in (None, "", [], {}):
            current[key] = value
            changed = True
        elif isinstance(value, dict) and isinstance(current[key], dict):
            changed |= _deep_fill(current[key], value)
        elif isinstance(value, dict) and set(value) <= set(SUPPORTED_LANGS):
            # Поле было одноязычной строкой, а стало языковым словарём: сохраняем
            # текущее значение как русское и добавляем остальные языки.
            current[key] = {**value, DEFAULT_LANG: current[key]}
            changed = True
    return changed


def _sync(db: Session, model, unique_filter, payload: dict, mode: str) -> str:
    obj = db.scalar(select(model).where(*unique_filter))
    if obj is None:
        db.add(model(**payload))
        return "created"

    if mode == "force":
        for key, value in payload.items():
            setattr(obj, key, value)
        return "updated"

    if mode == "fill":
        changed = False
        for key, value in payload.items():
            if value in (None, "", {}):
                continue
            if key == "extra":
                if _deep_fill(obj.extra or {}, value):
                    flag_modified(obj, "extra")
                    changed = True
            elif getattr(obj, key, None) in (None, ""):
                setattr(obj, key, value)
                changed = True
        return "filled" if changed else "skipped"

    return "skipped"


def run(mode: str = "skip") -> dict[str, int]:
    stats = {"created": 0, "updated": 0, "filled": 0, "skipped": 0}

    def bump(result: str) -> None:
        stats[result] += 1

    with SessionLocal() as db:
        for row in SETTINGS:
            bump(_sync(db, SiteSetting, (SiteSetting.key == row["key"],), row, mode))

        for row in CONTENT:
            bump(_sync(
                db, ContentItem,
                (ContentItem.section == row["section"], ContentItem.slug == row["slug"]),
                row, mode,
            ))

        for row in SERVICES:
            payload = {"is_active": True, **row}
            bump(_sync(db, Service, (Service.slug == payload["slug"],), payload, mode))

        for row in ARTICLES:
            payload = {k: v for k, v in row.items() if k != "order"}
            payload["is_published"] = True
            bump(_sync(db, Article, (Article.slug == payload["slug"],), payload, mode))

        for row in TESTIMONIALS:
            payload = {"is_active": True, **row}
            bump(_sync(
                db, Testimonial,
                (Testimonial.author_name == payload["author_name"],
                 Testimonial.order == payload["order"]),
                payload, mode,
            ))

        db.commit()

    return stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Seed Sarakhsi site content")
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--fill", action="store_true",
        help="дозаполнить пустые поля существующих записей (например, новые переводы)",
    )
    group.add_argument(
        "--force", action="store_true",
        help="перезаписать существующие записи значениями из макета",
    )
    args = parser.parse_args()
    mode = "force" if args.force else "fill" if args.fill else "skip"

    stats = run(mode=mode)
    total = sum(stats.values())
    print(
        f"seed[{mode}]: {total} записей — создано {stats['created']}, "
        f"обновлено {stats['updated']}, дозаполнено {stats['filled']}, "
        f"пропущено {stats['skipped']}"
    )
    for lang, missing in TRANSLATION_REPORT["missing"].items():
        unknown = TRANSLATION_REPORT["unknown"][lang]
        note = f", лишних ключей в файле {len(unknown)}" if unknown else ""
        print(f"  перевод {lang}: наложено {TRANSLATION_REPORT['applied'][lang]}, "
              f"без перевода {len(missing)}{note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
