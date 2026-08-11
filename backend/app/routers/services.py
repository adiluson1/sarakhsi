from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.deps import resolve_lang
from app.models import Service
from app.schemas import ServiceOut
from app.serializers import service_out

router = APIRouter(prefix="/api/services", tags=["services"])


@router.get("", response_model=list[ServiceOut])
def list_services(lang: str = Depends(resolve_lang), db: Session = Depends(get_db)):
    rows = db.scalars(
        select(Service).where(Service.is_active).order_by(Service.order, Service.id)
    ).all()
    return [service_out(s, lang) for s in rows]
