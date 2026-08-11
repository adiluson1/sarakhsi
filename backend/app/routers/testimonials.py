from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.deps import resolve_lang
from app.models import Testimonial
from app.schemas import TestimonialOut
from app.serializers import testimonial_out

router = APIRouter(prefix="/api/testimonials", tags=["testimonials"])


@router.get("", response_model=list[TestimonialOut])
def list_testimonials(lang: str = Depends(resolve_lang), db: Session = Depends(get_db)):
    rows = db.scalars(
        select(Testimonial)
        .where(Testimonial.is_active)
        .order_by(Testimonial.order, Testimonial.id)
    ).all()
    return [testimonial_out(t, lang) for t in rows]
