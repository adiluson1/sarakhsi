from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, EmailStr, Field

Lang = str  # "ru" | "en" | "ar", валидируется в deps.resolve_lang


# --- Публичные ответы (уже разрешённый язык) ---

class ServiceOut(BaseModel):
    id: int
    slug: str
    order: int
    icon: str | None
    is_featured: bool
    link: str | None
    title: str
    description: str
    cta: str | None
    lang_resolved: Lang


class ContentItemOut(BaseModel):
    id: int
    section: str
    slug: str
    order: int
    title: str | None
    subtitle: str | None
    text: str | None
    extra: dict[str, Any]


class ArticleListItem(BaseModel):
    id: int
    slug: str
    title: str
    excerpt: str
    category: str | None
    read_minutes: int | None
    cover_image: str | None
    published_at: datetime | None
    lang_resolved: Lang


class ArticleOut(ArticleListItem):
    body: str


class ArticlePage(BaseModel):
    items: list[ArticleListItem]
    total: int
    page: int
    page_size: int


class BookOut(BaseModel):
    id: int
    slug: str
    order: int
    title: str
    author: str | None
    description: str | None
    category: str | None
    cover_image: str | None
    #: Публичный путь файла: /media/books/… Пусто — файл ещё не загружен.
    file_path: str | None
    file_size: int | None
    #: Расширение без точки: подпись формата на кнопке (PDF, EPUB).
    file_format: str | None
    pages: int | None
    year: int | None
    published_at: datetime | None
    lang_resolved: Lang


class PodcastOut(BaseModel):
    id: int
    slug: str
    order: int
    episode: int | None
    title: str
    speaker: str | None
    description: str | None
    cover_image: str | None
    audio_path: str | None
    audio_size: int | None
    duration_seconds: int | None
    published_at: datetime | None
    lang_resolved: Lang


class TestimonialOut(BaseModel):
    id: int
    author_name: str
    author_role: str | None
    initials: str | None
    text: str
    order: int
    lang_resolved: Lang


class SitePayload(BaseModel):
    """Всё содержимое одностраничника одним запросом."""

    settings: dict[str, str]
    content: dict[str, list[ContentItemOut]]
    services: list[ServiceOut]
    testimonials: list[TestimonialOut]
    articles: list[ArticleListItem]
    books: list[BookOut]
    podcasts: list[PodcastOut]
    lang: Lang


# --- Контактная форма ---

class ContactIn(BaseModel):
    name: str = Field(min_length=2, max_length=200)
    phone: str = Field(min_length=5, max_length=50)
    email: EmailStr | None = None
    topic: str | None = Field(default=None, max_length=200)
    message: str | None = Field(default=None, max_length=5000)


class ContactSubmissionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    phone: str
    email: str | None
    topic: str | None
    message: str | None
    created_at: datetime
    is_processed: bool


# --- Админ: полные многоязычные payload'ы ---

class SiteSettingAdminIn(BaseModel):
    key: str = Field(min_length=1, max_length=120)
    group: str = "general"
    order: int = 0
    kind: str = "text"
    note: str | None = None
    value_ru: str | None = None
    value_en: str | None = None
    value_ar: str | None = None
    value_ky: str | None = None


class SiteSettingAdminOut(SiteSettingAdminIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class SiteSettingPatch(BaseModel):
    """Частичное обновление одной настройки по ключу."""

    value_ru: str | None = None
    value_en: str | None = None
    value_ar: str | None = None
    value_ky: str | None = None


class ContentItemAdminIn(BaseModel):
    section: str = Field(min_length=1, max_length=60)
    slug: str = Field(min_length=1, max_length=120)
    order: int = 0
    is_active: bool = True
    title_ru: str | None = None
    title_en: str | None = None
    title_ar: str | None = None
    title_ky: str | None = None
    subtitle_ru: str | None = None
    subtitle_en: str | None = None
    subtitle_ar: str | None = None
    subtitle_ky: str | None = None
    text_ru: str | None = None
    text_en: str | None = None
    text_ar: str | None = None
    text_ky: str | None = None
    extra: dict[str, Any] = Field(default_factory=dict)


class ContentItemAdminOut(ContentItemAdminIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ServiceAdminIn(BaseModel):
    slug: str = Field(min_length=1, max_length=100)
    order: int = 0
    icon: str | None = None
    is_featured: bool = False
    link: str | None = None
    title_ru: str
    title_en: str | None = None
    title_ar: str | None = None
    title_ky: str | None = None
    description_ru: str
    description_en: str | None = None
    description_ar: str | None = None
    description_ky: str | None = None
    cta_ru: str | None = None
    cta_en: str | None = None
    cta_ar: str | None = None
    cta_ky: str | None = None
    is_active: bool = True


class ServiceAdminOut(ServiceAdminIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ArticleAdminIn(BaseModel):
    slug: str = Field(min_length=1, max_length=200)
    title_ru: str
    title_en: str | None = None
    title_ar: str | None = None
    title_ky: str | None = None
    excerpt_ru: str
    excerpt_en: str | None = None
    excerpt_ar: str | None = None
    excerpt_ky: str | None = None
    body_ru: str
    body_en: str | None = None
    body_ar: str | None = None
    body_ky: str | None = None
    category_ru: str | None = None
    category_en: str | None = None
    category_ar: str | None = None
    category_ky: str | None = None
    read_minutes: int | None = None
    cover_image: str | None = None
    published_at: datetime | None = None
    is_published: bool = False


class ArticleAdminOut(ArticleAdminIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class BookAdminIn(BaseModel):
    slug: str = Field(min_length=1, max_length=200)
    order: int = 0
    cover_image: str | None = None
    file_path: str | None = None
    file_size: int | None = None
    pages: int | None = None
    year: int | None = None
    published_at: datetime | None = None
    is_published: bool = False
    title_ru: str
    title_en: str | None = None
    title_ar: str | None = None
    title_ky: str | None = None
    author_ru: str | None = None
    author_en: str | None = None
    author_ar: str | None = None
    author_ky: str | None = None
    description_ru: str | None = None
    description_en: str | None = None
    description_ar: str | None = None
    description_ky: str | None = None
    category_ru: str | None = None
    category_en: str | None = None
    category_ar: str | None = None
    category_ky: str | None = None


class BookAdminOut(BookAdminIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class PodcastAdminIn(BaseModel):
    slug: str = Field(min_length=1, max_length=200)
    order: int = 0
    episode: int | None = None
    cover_image: str | None = None
    audio_path: str | None = None
    audio_size: int | None = None
    duration_seconds: int | None = None
    published_at: datetime | None = None
    is_published: bool = False
    title_ru: str
    title_en: str | None = None
    title_ar: str | None = None
    title_ky: str | None = None
    speaker_ru: str | None = None
    speaker_en: str | None = None
    speaker_ar: str | None = None
    speaker_ky: str | None = None
    description_ru: str | None = None
    description_en: str | None = None
    description_ar: str | None = None
    description_ky: str | None = None


class PodcastAdminOut(PodcastAdminIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class UploadOut(BaseModel):
    """Ответ загрузчика файлов: путь кладётся в поле записи, размер — рядом."""

    path: str
    size: int
    name: str


class TestimonialAdminIn(BaseModel):
    author_name: str
    author_name_en: str | None = None
    author_name_ar: str | None = None
    author_name_ky: str | None = None
    author_role_ru: str | None = None
    author_role_en: str | None = None
    author_role_ar: str | None = None
    author_role_ky: str | None = None
    initials: str | None = None
    initials_en: str | None = None
    initials_ar: str | None = None
    initials_ky: str | None = None
    text_ru: str
    text_en: str | None = None
    text_ar: str | None = None
    text_ky: str | None = None
    order: int = 0
    is_active: bool = True


class TestimonialAdminOut(TestimonialAdminIn):
    model_config = ConfigDict(from_attributes=True)

    id: int
