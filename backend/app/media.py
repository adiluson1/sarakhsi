# -*- coding: utf-8 -*-
"""Файловое хранилище: книги, аудио подкастов и обложки.

Файлы лежат на диске в MEDIA_ROOT (том `media`, общий у бекенда и nginx), а в
базе хранится только публичный путь вида `/media/books/kniga-ab12cd.pdf`.
Раздаёт их nginx напрямую (в разработке — сам FastAPI, см. main.py): так
скачивание книги и перемотка аудио не занимают воркер uvicorn.
"""

import re
import secrets
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import BinaryIO

from fastapi import HTTPException

from app.config import settings

#: Публичный префикс URL. Совпадает с location /media/ в nginx.
MEDIA_URL = "/media"

#: Кусок, которым читаем загружаемый файл: 1 МБ в память за раз.
CHUNK = 1024 * 1024


@dataclass(frozen=True)
class Kind:
    """Вид загрузки: куда класть и что принимать."""

    folder: str
    extensions: tuple[str, ...]


KINDS: dict[str, Kind] = {
    "book": Kind("books", (".pdf", ".epub", ".doc", ".docx")),
    "podcast": Kind("podcasts", (".mp3", ".m4a", ".ogg", ".wav")),
    "cover": Kind("covers", (".jpg", ".jpeg", ".png", ".webp")),
}


def kind_limit(kind: str) -> int:
    """Предел размера в мегабайтах — из настроек, чтобы менялся без правки кода."""
    return {
        "book": settings.max_book_mb,
        "podcast": settings.max_podcast_mb,
        "cover": settings.max_cover_mb,
    }[kind]


def get_kind(kind: str) -> Kind:
    if kind not in KINDS:
        raise HTTPException(status_code=400, detail=f"Unknown upload kind: {kind}")
    return KINDS[kind]


def media_root() -> Path:
    return Path(settings.media_root)


def slugify(value: str) -> str:
    """Латиница, цифры и дефисы: кириллица транслитерируется, остальное режется."""
    value = "".join(TRANSLIT.get(ch, ch) for ch in value.lower())
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value[:60] or "file"


TRANSLIT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e", "ж": "zh",
    "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o",
    "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "h", "ц": "ts",
    "ч": "ch", "ш": "sh", "щ": "sch", "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu",
    "я": "ya", "ң": "n", "ө": "o", "ү": "u",
}


def save(kind: str, filename: str, stream: BinaryIO) -> tuple[str, int]:
    """Пишет поток на диск потоково. Возвращает (публичный путь, размер в байтах).

    Размер проверяется по ходу записи: заявленному Content-Length верить нельзя,
    а держать сотню мегабайт аудио в памяти — тем более.
    """
    spec = get_kind(kind)
    suffix = Path(filename or "").suffix.lower()
    if suffix not in spec.extensions:
        raise HTTPException(
            status_code=400,
            detail=f"Допустимые форматы: {', '.join(spec.extensions)}",
        )

    limit_mb = kind_limit(kind)
    limit = limit_mb * 1024 * 1024
    folder = media_root() / spec.folder
    folder.mkdir(parents=True, exist_ok=True)

    name = f"{slugify(Path(filename).stem)}-{secrets.token_hex(3)}{suffix}"
    target = folder / name

    size = 0
    try:
        with target.open("wb") as out:
            while chunk := stream.read(CHUNK):
                size += len(chunk)
                if size > limit:
                    raise HTTPException(
                        status_code=413,
                        detail=f"Файл больше {limit_mb} МБ",
                    )
                out.write(chunk)
    except Exception:
        target.unlink(missing_ok=True)
        raise

    if size == 0:
        target.unlink(missing_ok=True)
        raise HTTPException(status_code=400, detail="Пустой файл")

    return f"{MEDIA_URL}/{spec.folder}/{name}", size


def resolve(public_path: str) -> Path:
    """Публичный путь -> файл на диске. Защищает от выхода за пределы хранилища."""
    if not public_path.startswith(f"{MEDIA_URL}/"):
        raise HTTPException(status_code=400, detail="Не путь хранилища")
    root = media_root().resolve()
    target = (root / public_path[len(MEDIA_URL) + 1:]).resolve()
    if not target.is_relative_to(root):
        raise HTTPException(status_code=400, detail="Не путь хранилища")
    return target


def remove(public_path: str) -> bool:
    """Удаляет файл. False — файла и так не было."""
    target = resolve(public_path)
    if not target.is_file():
        return False
    target.unlink()
    return True
