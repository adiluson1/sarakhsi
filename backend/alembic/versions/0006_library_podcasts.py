"""library: books and podcasts

Revision ID: 0006
Revises: 0005
Create Date: 2026-08-19

"""
import sqlalchemy as sa
from alembic import op

revision = "0006"
down_revision = "0005"
branch_labels = None
depends_on = None

#: Языковые колонки одного поля: ru обязателен, остальные дозаполняются.
LANGS = ("ru", "en", "ar", "ky")


def _i18n(field: str, length: int | None, required_ru: bool = False) -> list[sa.Column]:
    kind = sa.String(length=length) if length else sa.Text()
    return [
        sa.Column(f"{field}_{lang}", kind, nullable=not (required_ru and lang == "ru"))
        for lang in LANGS
    ]


def upgrade() -> None:
    op.create_table(
        "books",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("slug", sa.String(length=200), nullable=False),
        sa.Column("order", sa.Integer(), nullable=False, server_default="0"),
        *_i18n("title", 300, required_ru=True),
        *_i18n("author", 300),
        *_i18n("description", None),
        *_i18n("category", 100),
        sa.Column("cover_image", sa.String(length=500), nullable=True),
        sa.Column("file_path", sa.String(length=500), nullable=True),
        sa.Column("file_size", sa.BigInteger(), nullable=True),
        sa.Column("pages", sa.Integer(), nullable=True),
        sa.Column("year", sa.Integer(), nullable=True),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_published", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_index("ix_books_slug", "books", ["slug"], unique=True)

    op.create_table(
        "podcasts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("slug", sa.String(length=200), nullable=False),
        sa.Column("order", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("episode", sa.Integer(), nullable=True),
        *_i18n("title", 300, required_ru=True),
        *_i18n("speaker", 300),
        *_i18n("description", None),
        sa.Column("cover_image", sa.String(length=500), nullable=True),
        sa.Column("audio_path", sa.String(length=500), nullable=True),
        sa.Column("audio_size", sa.BigInteger(), nullable=True),
        sa.Column("duration_seconds", sa.Integer(), nullable=True),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_published", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_index("ix_podcasts_slug", "podcasts", ["slug"], unique=True)


def downgrade() -> None:
    op.drop_index("ix_podcasts_slug", table_name="podcasts")
    op.drop_table("podcasts")
    op.drop_index("ix_books_slug", table_name="books")
    op.drop_table("books")
