from fastapi import APIRouter, BackgroundTasks, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.db import get_db
from app.mailer import submission_notification
from app.models import ContactSubmission, SiteSetting
from app.schemas import ContactIn

router = APIRouter(prefix="/api/contact", tags=["contact"])


def _recipient(db: Session) -> str:
    """Адрес для уведомлений: MAIL_TO, иначе редактируемая настройка contact.email."""
    if settings.mail_to:
        return settings.mail_to
    row = db.scalar(select(SiteSetting).where(SiteSetting.key == "contact.email"))
    return (row.value_ru or "") if row else ""


@router.post("", status_code=201)
def submit_contact(
    payload: ContactIn, background: BackgroundTasks, db: Session = Depends(get_db)
):
    row = ContactSubmission(
        name=payload.name,
        phone=payload.phone,
        email=payload.email,
        topic=payload.topic,
        message=payload.message,
    )
    db.add(row)
    db.commit()

    # Заявка сохранена — уведомление уходит фоном, чтобы недоступный SMTP
    # не превратился в ошибку формы у посетителя.
    to = _recipient(db)
    if to:
        background.add_task(
            submission_notification,
            to=to, name=row.name, phone=row.phone, email=row.email,
            topic=row.topic, message=row.message, item_id=row.id,
        )

    return {"status": "ok", "id": row.id}
