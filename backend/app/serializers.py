"""Преобразование ORM-объектов в публичные схемы с разрешением языка."""

from pathlib import PurePosixPath

from app.deps import pick, pick_opt, resolve_i18n
from app.models import Article, Book, ContentItem, Podcast, Service, Testimonial
from app.schemas import (
    ArticleListItem,
    BookOut,
    ContentItemOut,
    PodcastOut,
    ServiceOut,
    TestimonialOut,
)


def service_out(s: Service, lang: str) -> ServiceOut:
    title, resolved = pick(s, "title", lang)
    return ServiceOut(
        id=s.id,
        slug=s.slug,
        order=s.order,
        icon=s.icon,
        is_featured=s.is_featured,
        link=s.link,
        title=title,
        description=pick_opt(s, "description", lang) or "",
        cta=pick_opt(s, "cta", lang),
        lang_resolved=resolved,
    )


def content_out(c: ContentItem, lang: str) -> ContentItemOut:
    return ContentItemOut(
        id=c.id,
        section=c.section,
        slug=c.slug,
        order=c.order,
        title=pick_opt(c, "title", lang),
        subtitle=pick_opt(c, "subtitle", lang),
        text=pick_opt(c, "text", lang),
        extra=resolve_i18n(c.extra or {}, lang),
    )


def article_list_item(a: Article, lang: str) -> ArticleListItem:
    title, resolved = pick(a, "title", lang)
    return ArticleListItem(
        id=a.id,
        slug=a.slug,
        title=title,
        excerpt=pick_opt(a, "excerpt", lang) or "",
        category=pick_opt(a, "category", lang),
        read_minutes=a.read_minutes,
        cover_image=a.cover_image,
        published_at=a.published_at,
        lang_resolved=resolved,
    )


def testimonial_out(t: Testimonial, lang: str) -> TestimonialOut:
    text, resolved = pick(t, "text", lang)
    return TestimonialOut(
        id=t.id,
        # author_name — исходная русская колонка, переводы лежат в author_name_<lang>.
        author_name=getattr(t, f"author_name_{lang}", None) or t.author_name,
        author_role=pick_opt(t, "author_role", lang),
        initials=getattr(t, f"initials_{lang}", None) or t.initials,
        text=text or "",
        order=t.order,
        lang_resolved=resolved,
    )


def book_out(b: Book, lang: str) -> BookOut:
    title, resolved = pick(b, "title", lang)
    suffix = PurePosixPath(b.file_path or "").suffix
    return BookOut(
        id=b.id,
        slug=b.slug,
        order=b.order,
        title=title or "",
        author=pick_opt(b, "author", lang),
        description=pick_opt(b, "description", lang),
        category=pick_opt(b, "category", lang),
        cover_image=b.cover_image,
        file_path=b.file_path,
        file_size=b.file_size,
        file_format=suffix.lstrip(".").upper() or None,
        pages=b.pages,
        year=b.year,
        published_at=b.published_at,
        lang_resolved=resolved,
    )


def podcast_out(p: Podcast, lang: str) -> PodcastOut:
    title, resolved = pick(p, "title", lang)
    return PodcastOut(
        id=p.id,
        slug=p.slug,
        order=p.order,
        episode=p.episode,
        title=title or "",
        speaker=pick_opt(p, "speaker", lang),
        description=pick_opt(p, "description", lang),
        cover_image=p.cover_image,
        audio_path=p.audio_path,
        audio_size=p.audio_size,
        duration_seconds=p.duration_seconds,
        published_at=p.published_at,
        lang_resolved=resolved,
    )
