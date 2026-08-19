from datetime import datetime
from typing import Any

from sqlalchemy import BigInteger, Boolean, DateTime, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class SiteSetting(Base):
    """Одиночные строки сайта: названия, слоганы, подписи кнопок, контакты, SEO.

    Всё, что не является списком, лежит здесь и правится через админку.
    """

    __tablename__ = "site_settings"

    id: Mapped[int] = mapped_column(primary_key=True)
    key: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    group: Mapped[str] = mapped_column(String(60), default="general", index=True)
    order: Mapped[int] = mapped_column(Integer, default=0)
    kind: Mapped[str] = mapped_column(String(20), default="text")  # text|textarea|url|raw
    note: Mapped[str | None] = mapped_column(String(300))
    value_ru: Mapped[str | None] = mapped_column(Text)
    value_en: Mapped[str | None] = mapped_column(Text)
    value_ar: Mapped[str | None] = mapped_column(Text)
    value_ky: Mapped[str | None] = mapped_column(Text)


class ContentItem(Base):
    """Универсальный список-блок: статистика, принципы, договоры, преимущества,
    команда, аккредитации, кейсы, FAQ, пункты меню и футера.

    Секция задаётся полем `section`; специфика блока — в JSON-поле `extra`.
    Внутри `extra` любые словари вида {"ru": ..., "en": ..., "ar": ...}
    автоматически разрешаются в текущий язык с fallback на ru.
    """

    __tablename__ = "content_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    section: Mapped[str] = mapped_column(String(60), index=True)
    slug: Mapped[str] = mapped_column(String(120), index=True)
    order: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    title_ru: Mapped[str | None] = mapped_column(Text)
    title_en: Mapped[str | None] = mapped_column(Text)
    title_ar: Mapped[str | None] = mapped_column(Text)
    title_ky: Mapped[str | None] = mapped_column(Text)

    subtitle_ru: Mapped[str | None] = mapped_column(Text)
    subtitle_en: Mapped[str | None] = mapped_column(Text)
    subtitle_ar: Mapped[str | None] = mapped_column(Text)
    subtitle_ky: Mapped[str | None] = mapped_column(Text)

    text_ru: Mapped[str | None] = mapped_column(Text)
    text_en: Mapped[str | None] = mapped_column(Text)
    text_ar: Mapped[str | None] = mapped_column(Text)
    text_ky: Mapped[str | None] = mapped_column(Text)

    extra: Mapped[dict[str, Any]] = mapped_column(JSONB, default=dict)


class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    order: Mapped[int] = mapped_column(Integer, default=0)
    icon: Mapped[str | None] = mapped_column(String(50))
    is_featured: Mapped[bool] = mapped_column(Boolean, default=False)
    link: Mapped[str | None] = mapped_column(String(200))
    title_ru: Mapped[str] = mapped_column(String(300))
    title_en: Mapped[str | None] = mapped_column(String(300))
    title_ar: Mapped[str | None] = mapped_column(String(300))
    title_ky: Mapped[str | None] = mapped_column(String(300))
    description_ru: Mapped[str] = mapped_column(Text)
    description_en: Mapped[str | None] = mapped_column(Text)
    description_ar: Mapped[str | None] = mapped_column(Text)
    description_ky: Mapped[str | None] = mapped_column(Text)
    cta_ru: Mapped[str | None] = mapped_column(String(200))
    cta_en: Mapped[str | None] = mapped_column(String(200))
    cta_ar: Mapped[str | None] = mapped_column(String(200))
    cta_ky: Mapped[str | None] = mapped_column(String(200))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class Article(Base):
    __tablename__ = "articles"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(200), unique=True, index=True)
    title_ru: Mapped[str] = mapped_column(String(300))
    title_en: Mapped[str | None] = mapped_column(String(300))
    title_ar: Mapped[str | None] = mapped_column(String(300))
    title_ky: Mapped[str | None] = mapped_column(String(300))
    excerpt_ru: Mapped[str] = mapped_column(Text)
    excerpt_en: Mapped[str | None] = mapped_column(Text)
    excerpt_ar: Mapped[str | None] = mapped_column(Text)
    excerpt_ky: Mapped[str | None] = mapped_column(Text)
    body_ru: Mapped[str] = mapped_column(Text)
    body_en: Mapped[str | None] = mapped_column(Text)
    body_ar: Mapped[str | None] = mapped_column(Text)
    body_ky: Mapped[str | None] = mapped_column(Text)
    category_ru: Mapped[str | None] = mapped_column(String(100))
    category_en: Mapped[str | None] = mapped_column(String(100))
    category_ar: Mapped[str | None] = mapped_column(String(100))
    category_ky: Mapped[str | None] = mapped_column(String(100))
    read_minutes: Mapped[int | None] = mapped_column(Integer)
    cover_image: Mapped[str | None] = mapped_column(String(500))
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    is_published: Mapped[bool] = mapped_column(Boolean, default=False)


class Testimonial(Base):
    __tablename__ = "testimonials"

    id: Mapped[int] = mapped_column(primary_key=True)
    #: Русское имя; служит ключом сидера, переводы — в author_name_<lang>.
    author_name: Mapped[str] = mapped_column(String(200))
    author_name_en: Mapped[str | None] = mapped_column(String(200))
    author_name_ar: Mapped[str | None] = mapped_column(String(200))
    author_name_ky: Mapped[str | None] = mapped_column(String(200))
    author_role_ru: Mapped[str | None] = mapped_column(String(300))
    author_role_en: Mapped[str | None] = mapped_column(String(300))
    author_role_ar: Mapped[str | None] = mapped_column(String(300))
    author_role_ky: Mapped[str | None] = mapped_column(String(300))
    initials: Mapped[str | None] = mapped_column(String(8))
    initials_en: Mapped[str | None] = mapped_column(String(8))
    initials_ar: Mapped[str | None] = mapped_column(String(8))
    initials_ky: Mapped[str | None] = mapped_column(String(8))
    text_ru: Mapped[str] = mapped_column(Text)
    text_en: Mapped[str | None] = mapped_column(Text)
    text_ar: Mapped[str | None] = mapped_column(Text)
    text_ky: Mapped[str | None] = mapped_column(Text)
    order: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class Book(Base):
    """Книга или методический материал: карточка в библиотеке + файл для скачивания."""

    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(200), unique=True, index=True)
    order: Mapped[int] = mapped_column(Integer, default=0)
    title_ru: Mapped[str] = mapped_column(String(300))
    title_en: Mapped[str | None] = mapped_column(String(300))
    title_ar: Mapped[str | None] = mapped_column(String(300))
    title_ky: Mapped[str | None] = mapped_column(String(300))
    author_ru: Mapped[str | None] = mapped_column(String(300))
    author_en: Mapped[str | None] = mapped_column(String(300))
    author_ar: Mapped[str | None] = mapped_column(String(300))
    author_ky: Mapped[str | None] = mapped_column(String(300))
    description_ru: Mapped[str | None] = mapped_column(Text)
    description_en: Mapped[str | None] = mapped_column(Text)
    description_ar: Mapped[str | None] = mapped_column(Text)
    description_ky: Mapped[str | None] = mapped_column(Text)
    category_ru: Mapped[str | None] = mapped_column(String(100))
    category_en: Mapped[str | None] = mapped_column(String(100))
    category_ar: Mapped[str | None] = mapped_column(String(100))
    category_ky: Mapped[str | None] = mapped_column(String(100))
    cover_image: Mapped[str | None] = mapped_column(String(500))
    #: Публичный путь файла в хранилище: /media/books/…
    file_path: Mapped[str | None] = mapped_column(String(500))
    #: Размер файла в байтах — подписывается на кнопке скачивания.
    file_size: Mapped[int | None] = mapped_column(BigInteger)
    pages: Mapped[int | None] = mapped_column(Integer)
    year: Mapped[int | None] = mapped_column(Integer)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    is_published: Mapped[bool] = mapped_column(Boolean, default=False)


class Podcast(Base):
    """Выпуск подкаста: слушается прямо на странице, файл лежит в хранилище."""

    __tablename__ = "podcasts"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(200), unique=True, index=True)
    order: Mapped[int] = mapped_column(Integer, default=0)
    #: Номер выпуска — показывается перед заголовком.
    episode: Mapped[int | None] = mapped_column(Integer)
    title_ru: Mapped[str] = mapped_column(String(300))
    title_en: Mapped[str | None] = mapped_column(String(300))
    title_ar: Mapped[str | None] = mapped_column(String(300))
    title_ky: Mapped[str | None] = mapped_column(String(300))
    speaker_ru: Mapped[str | None] = mapped_column(String(300))
    speaker_en: Mapped[str | None] = mapped_column(String(300))
    speaker_ar: Mapped[str | None] = mapped_column(String(300))
    speaker_ky: Mapped[str | None] = mapped_column(String(300))
    description_ru: Mapped[str | None] = mapped_column(Text)
    description_en: Mapped[str | None] = mapped_column(Text)
    description_ar: Mapped[str | None] = mapped_column(Text)
    description_ky: Mapped[str | None] = mapped_column(Text)
    cover_image: Mapped[str | None] = mapped_column(String(500))
    #: Публичный путь аудио в хранилище: /media/podcasts/…
    audio_path: Mapped[str | None] = mapped_column(String(500))
    audio_size: Mapped[int | None] = mapped_column(BigInteger)
    duration_seconds: Mapped[int | None] = mapped_column(Integer)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    is_published: Mapped[bool] = mapped_column(Boolean, default=False)


class ContactSubmission(Base):
    __tablename__ = "contact_submissions"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    phone: Mapped[str] = mapped_column(String(50))
    email: Mapped[str | None] = mapped_column(String(200))
    topic: Mapped[str | None] = mapped_column(String(200))
    message: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    is_processed: Mapped[bool] = mapped_column(Boolean, default=False)
