import secrets
from typing import Any

from fastapi import Header, HTTPException, Query

from app.config import settings

SUPPORTED_LANGS = ("ru", "en", "ar", "ky")
DEFAULT_LANG = "ru"


def resolve_lang(lang: str = Query(default=DEFAULT_LANG)) -> str:
    return lang if lang in SUPPORTED_LANGS else DEFAULT_LANG


def pick(obj, field: str, lang: str) -> tuple[str | None, str]:
    """Значение поля на запрошенном языке с fallback на ru.

    Возвращает (значение, фактический язык)."""
    value = getattr(obj, f"{field}_{lang}", None)
    if value:
        return value, lang
    return getattr(obj, f"{field}_{DEFAULT_LANG}", None), DEFAULT_LANG


def pick_opt(obj, field: str, lang: str) -> str | None:
    value, _ = pick(obj, field, lang)
    return value


def resolve_i18n(value: Any, lang: str) -> Any:
    """Рекурсивно разрешает языковые словари внутри JSON.

    {"ru": "...", "en": "..."} -> строка на нужном языке (fallback ru).
    Списки и обычные словари обходятся рекурсивно.
    """
    if isinstance(value, dict):
        keys = set(value.keys())
        if keys and keys <= set(SUPPORTED_LANGS):
            return value.get(lang) or value.get(DEFAULT_LANG)
        return {k: resolve_i18n(v, lang) for k, v in value.items()}
    if isinstance(value, list):
        return [resolve_i18n(v, lang) for v in value]
    return value


def require_admin_token(x_admin_token: str = Header(default="")) -> None:
    if not secrets.compare_digest(x_admin_token, settings.admin_token):
        raise HTTPException(status_code=401, detail="Invalid admin token")
