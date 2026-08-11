from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db import get_db
from app.deps import pick_opt, resolve_lang
from app.models import Article
from app.schemas import ArticleOut, ArticlePage
from app.serializers import article_list_item

router = APIRouter(prefix="/api/articles", tags=["articles"])


@router.get("", response_model=ArticlePage)
def list_articles(
    lang: str = Depends(resolve_lang),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=9, ge=1, le=50),
    db: Session = Depends(get_db),
):
    base = select(Article).where(Article.is_published)
    total = db.scalar(select(func.count()).select_from(base.subquery())) or 0
    rows = db.scalars(
        base.order_by(Article.published_at.desc().nulls_last(), Article.id.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
    ).all()
    return ArticlePage(
        items=[article_list_item(a, lang) for a in rows],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get("/{slug}", response_model=ArticleOut)
def get_article(slug: str, lang: str = Depends(resolve_lang), db: Session = Depends(get_db)):
    a = db.scalar(select(Article).where(Article.slug == slug, Article.is_published))
    if a is None:
        raise HTTPException(status_code=404, detail="Article not found")
    item = article_list_item(a, lang)
    return ArticleOut(**item.model_dump(), body=pick_opt(a, "body", lang) or "")
