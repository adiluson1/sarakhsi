import logging
from pathlib import Path

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.config import settings
from app.db import get_db
from app.media import MEDIA_URL
from app.routers import (
    admin,
    articles,
    books,
    contact,
    podcasts,
    services,
    site,
    testimonials,
)

# Без этого сообщения приложения (например, «письмо не отправлено») тонут:
# uvicorn настраивает только свои логгеры, корневой остаётся без обработчика.
logging.basicConfig(level=logging.INFO, format="%(levelname)-8s %(name)s: %(message)s")

app = FastAPI(
    title="Sarakhsi Advisory API",
    description=(
        "API сайта «Сарахси Эдвайзори». Весь контент страницы редактируется "
        "через /api/admin (заголовок X-Admin-Token)."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(site.router)
app.include_router(services.router)
app.include_router(articles.router)
app.include_router(books.router)
app.include_router(podcasts.router)
app.include_router(testimonials.router)
app.include_router(contact.router)
app.include_router(admin.router)


# Книги и аудио. На проде их перехватывает nginx (быстрее и с докачкой),
# сюда запрос доходит только в разработке — но отдавать умеем и здесь.
_media_root = Path(settings.media_root)
_media_root.mkdir(parents=True, exist_ok=True)
app.mount(MEDIA_URL, StaticFiles(directory=_media_root), name="media")


@app.get("/api/health", tags=["health"])
def health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        db_status = "ok"
    except Exception:
        db_status = "error"
    return {"status": "ok", "db": db_status}
