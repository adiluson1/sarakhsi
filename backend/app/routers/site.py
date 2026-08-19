from collections import defaultdict

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.deps import DEFAULT_LANG, resolve_lang
from app.models import Article, Book, ContentItem, Podcast, Service, SiteSetting, Testimonial
from app.schemas import ContentItemOut, SitePayload
from app.serializers import (
    article_list_item,
    book_out,
    content_out,
    podcast_out,
    service_out,
    testimonial_out,
)

router = APIRouter(prefix="/api", tags=["site"])


def _settings_map(db: Session, lang: str) -> dict[str, str]:
    rows = db.scalars(select(SiteSetting)).all()
    out: dict[str, str] = {}
    for r in rows:
        value = getattr(r, f"value_{lang}", None) or getattr(r, f"value_{DEFAULT_LANG}", None)
        out[r.key] = value or ""
    return out


@router.get("/settings", response_model=dict[str, str])
def get_settings(lang: str = Depends(resolve_lang), db: Session = Depends(get_db)):
    """Плоская карта key -> значение на текущем языке."""
    return _settings_map(db, lang)


@router.get("/content", response_model=list[ContentItemOut])
def get_content(
    section: str | None = Query(default=None),
    lang: str = Depends(resolve_lang),
    db: Session = Depends(get_db),
):
    stmt = select(ContentItem).where(ContentItem.is_active)
    if section:
        stmt = stmt.where(ContentItem.section == section)
    rows = db.scalars(stmt.order_by(ContentItem.section, ContentItem.order, ContentItem.id)).all()
    return [content_out(c, lang) for c in rows]


@router.get("/site", response_model=SitePayload)
def get_site(
    posts_limit: int = Query(default=3, ge=0, le=12),
    books_limit: int = Query(default=3, ge=0, le=12),
    podcasts_limit: int = Query(default=3, ge=0, le=12),
    lang: str = Depends(resolve_lang),
    db: Session = Depends(get_db),
):
    """Весь контент главной страницы одним запросом — чтобы SSR делал один поход в БД."""
    content_rows = db.scalars(
        select(ContentItem)
        .where(ContentItem.is_active)
        .order_by(ContentItem.section, ContentItem.order, ContentItem.id)
    ).all()
    grouped: dict[str, list[ContentItemOut]] = defaultdict(list)
    for c in content_rows:
        grouped[c.section].append(content_out(c, lang))

    services = db.scalars(
        select(Service).where(Service.is_active).order_by(Service.order, Service.id)
    ).all()
    testimonials = db.scalars(
        select(Testimonial).where(Testimonial.is_active).order_by(Testimonial.order, Testimonial.id)
    ).all()
    articles = db.scalars(
        select(Article)
        .where(Article.is_published)
        .order_by(Article.published_at.desc().nulls_last(), Article.id.desc())
        .limit(posts_limit)
    ).all()

    books = db.scalars(
        select(Book)
        .where(Book.is_published)
        .order_by(Book.order, Book.published_at.desc().nulls_last(), Book.id.desc())
        .limit(books_limit)
    ).all()
    podcasts = db.scalars(
        select(Podcast)
        .where(Podcast.is_published)
        .order_by(Podcast.order, Podcast.published_at.desc().nulls_last(), Podcast.id.desc())
        .limit(podcasts_limit)
    ).all()

    return SitePayload(
        settings=_settings_map(db, lang),
        content=dict(grouped),
        services=[service_out(s, lang) for s in services],
        testimonials=[testimonial_out(t, lang) for t in testimonials],
        articles=[article_list_item(a, lang) for a in articles],
        books=[book_out(b, lang) for b in books],
        podcasts=[podcast_out(p, lang) for p in podcasts],
        lang=lang,
    )
