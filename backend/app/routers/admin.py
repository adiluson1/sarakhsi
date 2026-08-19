from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import media
from app.db import get_db
from app.deps import require_admin_token
from app.models import (
    Article,
    Book,
    ContactSubmission,
    ContentItem,
    Podcast,
    Service,
    SiteSetting,
    Testimonial,
)
from app.schemas import (
    ArticleAdminIn,
    ArticleAdminOut,
    BookAdminIn,
    BookAdminOut,
    ContactSubmissionOut,
    ContentItemAdminIn,
    ContentItemAdminOut,
    PodcastAdminIn,
    PodcastAdminOut,
    ServiceAdminIn,
    ServiceAdminOut,
    SiteSettingAdminIn,
    SiteSettingAdminOut,
    SiteSettingPatch,
    TestimonialAdminIn,
    TestimonialAdminOut,
    UploadOut,
)

router = APIRouter(
    prefix="/api/admin", tags=["admin"], dependencies=[Depends(require_admin_token)]
)


def _get_or_404(db: Session, model, item_id: int):
    obj = db.get(model, item_id)
    if obj is None:
        raise HTTPException(status_code=404, detail=f"{model.__name__} not found")
    return obj


def _apply(obj, payload) -> None:
    for key, value in payload.model_dump().items():
        setattr(obj, key, value)


# --- Site settings (тексты интерфейса, контакты, SEO) ---

@router.get("/settings", response_model=list[SiteSettingAdminOut])
def admin_list_settings(
    group: str | None = Query(default=None), db: Session = Depends(get_db)
):
    stmt = select(SiteSetting)
    if group:
        stmt = stmt.where(SiteSetting.group == group)
    return db.scalars(stmt.order_by(SiteSetting.group, SiteSetting.order, SiteSetting.key)).all()


@router.post("/settings", response_model=SiteSettingAdminOut, status_code=201)
def admin_create_setting(payload: SiteSettingAdminIn, db: Session = Depends(get_db)):
    if db.scalar(select(SiteSetting).where(SiteSetting.key == payload.key)):
        raise HTTPException(status_code=409, detail="Key already exists")
    obj = SiteSetting(**payload.model_dump())
    db.add(obj)
    db.commit()
    return obj


@router.put("/settings/{item_id}", response_model=SiteSettingAdminOut)
def admin_update_setting(
    item_id: int, payload: SiteSettingAdminIn, db: Session = Depends(get_db)
):
    obj = _get_or_404(db, SiteSetting, item_id)
    _apply(obj, payload)
    db.commit()
    return obj


@router.patch("/settings/by-key/{key}", response_model=SiteSettingAdminOut)
def admin_patch_setting_by_key(
    key: str, payload: SiteSettingPatch, db: Session = Depends(get_db)
):
    """Быстрое редактирование значения по ключу — основной путь для админки."""
    obj = db.scalar(select(SiteSetting).where(SiteSetting.key == key))
    if obj is None:
        raise HTTPException(status_code=404, detail="Setting not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    return obj


@router.delete("/settings/{item_id}", status_code=204)
def admin_delete_setting(item_id: int, db: Session = Depends(get_db)):
    db.delete(_get_or_404(db, SiteSetting, item_id))
    db.commit()


# --- Content items (списочные блоки страницы) ---

@router.get("/content", response_model=list[ContentItemAdminOut])
def admin_list_content(
    section: str | None = Query(default=None), db: Session = Depends(get_db)
):
    stmt = select(ContentItem)
    if section:
        stmt = stmt.where(ContentItem.section == section)
    return db.scalars(
        stmt.order_by(ContentItem.section, ContentItem.order, ContentItem.id)
    ).all()


@router.get("/content/sections", response_model=list[str])
def admin_content_sections(db: Session = Depends(get_db)):
    return sorted({s for s in db.scalars(select(ContentItem.section)).all()})


@router.post("/content", response_model=ContentItemAdminOut, status_code=201)
def admin_create_content(payload: ContentItemAdminIn, db: Session = Depends(get_db)):
    obj = ContentItem(**payload.model_dump())
    db.add(obj)
    db.commit()
    return obj


@router.put("/content/{item_id}", response_model=ContentItemAdminOut)
def admin_update_content(
    item_id: int, payload: ContentItemAdminIn, db: Session = Depends(get_db)
):
    obj = _get_or_404(db, ContentItem, item_id)
    _apply(obj, payload)
    db.commit()
    return obj


@router.delete("/content/{item_id}", status_code=204)
def admin_delete_content(item_id: int, db: Session = Depends(get_db)):
    db.delete(_get_or_404(db, ContentItem, item_id))
    db.commit()


# --- Articles ---

@router.get("/articles", response_model=list[ArticleAdminOut])
def admin_list_articles(db: Session = Depends(get_db)):
    return db.scalars(select(Article).order_by(Article.id.desc())).all()


@router.post("/articles", response_model=ArticleAdminOut, status_code=201)
def admin_create_article(payload: ArticleAdminIn, db: Session = Depends(get_db)):
    obj = Article(**payload.model_dump())
    db.add(obj)
    db.commit()
    return obj


@router.put("/articles/{item_id}", response_model=ArticleAdminOut)
def admin_update_article(item_id: int, payload: ArticleAdminIn, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Article, item_id)
    _apply(obj, payload)
    db.commit()
    return obj


@router.delete("/articles/{item_id}", status_code=204)
def admin_delete_article(item_id: int, db: Session = Depends(get_db)):
    db.delete(_get_or_404(db, Article, item_id))
    db.commit()


# --- Services ---

@router.get("/services", response_model=list[ServiceAdminOut])
def admin_list_services(db: Session = Depends(get_db)):
    return db.scalars(select(Service).order_by(Service.order, Service.id)).all()


@router.post("/services", response_model=ServiceAdminOut, status_code=201)
def admin_create_service(payload: ServiceAdminIn, db: Session = Depends(get_db)):
    obj = Service(**payload.model_dump())
    db.add(obj)
    db.commit()
    return obj


@router.put("/services/{item_id}", response_model=ServiceAdminOut)
def admin_update_service(item_id: int, payload: ServiceAdminIn, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Service, item_id)
    _apply(obj, payload)
    db.commit()
    return obj


@router.delete("/services/{item_id}", status_code=204)
def admin_delete_service(item_id: int, db: Session = Depends(get_db)):
    db.delete(_get_or_404(db, Service, item_id))
    db.commit()


# --- Testimonials ---

@router.get("/testimonials", response_model=list[TestimonialAdminOut])
def admin_list_testimonials(db: Session = Depends(get_db)):
    return db.scalars(select(Testimonial).order_by(Testimonial.order, Testimonial.id)).all()


@router.post("/testimonials", response_model=TestimonialAdminOut, status_code=201)
def admin_create_testimonial(payload: TestimonialAdminIn, db: Session = Depends(get_db)):
    obj = Testimonial(**payload.model_dump())
    db.add(obj)
    db.commit()
    return obj


@router.put("/testimonials/{item_id}", response_model=TestimonialAdminOut)
def admin_update_testimonial(
    item_id: int, payload: TestimonialAdminIn, db: Session = Depends(get_db)
):
    obj = _get_or_404(db, Testimonial, item_id)
    _apply(obj, payload)
    db.commit()
    return obj


@router.delete("/testimonials/{item_id}", status_code=204)
def admin_delete_testimonial(item_id: int, db: Session = Depends(get_db)):
    db.delete(_get_or_404(db, Testimonial, item_id))
    db.commit()


# --- Books (библиотека) ---

@router.get("/books", response_model=list[BookAdminOut])
def admin_list_books(db: Session = Depends(get_db)):
    return db.scalars(select(Book).order_by(Book.order, Book.id.desc())).all()


@router.post("/books", response_model=BookAdminOut, status_code=201)
def admin_create_book(payload: BookAdminIn, db: Session = Depends(get_db)):
    obj = Book(**payload.model_dump())
    db.add(obj)
    db.commit()
    return obj


@router.put("/books/{item_id}", response_model=BookAdminOut)
def admin_update_book(item_id: int, payload: BookAdminIn, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Book, item_id)
    # Файл заменили — старый на диске больше не нужен.
    old = obj.file_path
    _apply(obj, payload)
    if old and old != obj.file_path:
        media.remove(old)
    db.commit()
    return obj


@router.delete("/books/{item_id}", status_code=204)
def admin_delete_book(item_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Book, item_id)
    if obj.file_path:
        media.remove(obj.file_path)
    db.delete(obj)
    db.commit()


# --- Podcasts ---

@router.get("/podcasts", response_model=list[PodcastAdminOut])
def admin_list_podcasts(db: Session = Depends(get_db)):
    return db.scalars(select(Podcast).order_by(Podcast.order, Podcast.id.desc())).all()


@router.post("/podcasts", response_model=PodcastAdminOut, status_code=201)
def admin_create_podcast(payload: PodcastAdminIn, db: Session = Depends(get_db)):
    obj = Podcast(**payload.model_dump())
    db.add(obj)
    db.commit()
    return obj


@router.put("/podcasts/{item_id}", response_model=PodcastAdminOut)
def admin_update_podcast(item_id: int, payload: PodcastAdminIn, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Podcast, item_id)
    old = obj.audio_path
    _apply(obj, payload)
    if old and old != obj.audio_path:
        media.remove(old)
    db.commit()
    return obj


@router.delete("/podcasts/{item_id}", status_code=204)
def admin_delete_podcast(item_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Podcast, item_id)
    if obj.audio_path:
        media.remove(obj.audio_path)
    db.delete(obj)
    db.commit()


# --- Файловое хранилище ---

@router.post("/media", response_model=UploadOut, status_code=201)
def admin_upload(
    kind: str = Query(description="book | podcast | cover"),
    file: UploadFile = File(),
):
    """Кладёт файл в хранилище и возвращает путь — его админка пишет в запись."""
    path, size = media.save(kind, file.filename or "", file.file)
    return UploadOut(path=path, size=size, name=file.filename or "")


@router.delete("/media", status_code=204)
def admin_delete_media(path: str = Query(description="Публичный путь: /media/…")):
    media.remove(path)


# --- Contact submissions ---

@router.get("/contact-submissions", response_model=list[ContactSubmissionOut])
def admin_list_submissions(db: Session = Depends(get_db)):
    return db.scalars(
        select(ContactSubmission).order_by(ContactSubmission.created_at.desc())
    ).all()


@router.patch("/contact-submissions/{item_id}/processed", response_model=ContactSubmissionOut)
def admin_mark_processed(item_id: int, value: bool = True, db: Session = Depends(get_db)):
    obj = _get_or_404(db, ContactSubmission, item_id)
    obj.is_processed = value
    db.commit()
    return obj
