"""Преобразование ORM-объектов в публичные схемы с разрешением языка."""

from app.deps import pick, pick_opt, resolve_i18n
from app.models import Article, ContentItem, Service, Testimonial
from app.schemas import ArticleListItem, ContentItemOut, ServiceOut, TestimonialOut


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
