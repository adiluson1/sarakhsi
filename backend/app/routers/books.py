from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.deps import resolve_lang
from app.models import Book
from app.schemas import BookOut
from app.serializers import book_out

router = APIRouter(prefix="/api/books", tags=["library"])


@router.get("", response_model=list[BookOut])
def list_books(lang: str = Depends(resolve_lang), db: Session = Depends(get_db)):
    rows = db.scalars(
        select(Book)
        .where(Book.is_published)
        .order_by(Book.order, Book.published_at.desc().nulls_last(), Book.id.desc())
    ).all()
    return [book_out(b, lang) for b in rows]


@router.get("/{slug}", response_model=BookOut)
def get_book(slug: str, lang: str = Depends(resolve_lang), db: Session = Depends(get_db)):
    b = db.scalar(select(Book).where(Book.slug == slug, Book.is_published))
    if b is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book_out(b, lang)
