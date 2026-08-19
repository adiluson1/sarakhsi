from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.deps import resolve_lang
from app.models import Podcast
from app.schemas import PodcastOut
from app.serializers import podcast_out

router = APIRouter(prefix="/api/podcasts", tags=["library"])


@router.get("", response_model=list[PodcastOut])
def list_podcasts(lang: str = Depends(resolve_lang), db: Session = Depends(get_db)):
    rows = db.scalars(
        select(Podcast)
        .where(Podcast.is_published)
        .order_by(
            Podcast.order,
            Podcast.published_at.desc().nulls_last(),
            Podcast.id.desc(),
        )
    ).all()
    return [podcast_out(p, lang) for p in rows]


@router.get("/{slug}", response_model=PodcastOut)
def get_podcast(slug: str, lang: str = Depends(resolve_lang), db: Session = Depends(get_db)):
    p = db.scalar(select(Podcast).where(Podcast.slug == slug, Podcast.is_published))
    if p is None:
        raise HTTPException(status_code=404, detail="Podcast not found")
    return podcast_out(p, lang)
