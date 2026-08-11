"""kyrgyz language: *_ky columns across all translatable tables

Revision ID: 0003
Revises: 0002
Create Date: 2026-08-09

"""
import sqlalchemy as sa
from alembic import op

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None

#: (таблица, колонка, тип) — повторяет типы соответствующих колонок *_ar.
COLUMNS = [
    ("site_settings", "value_ky", sa.Text()),
    ("content_items", "title_ky", sa.Text()),
    ("content_items", "subtitle_ky", sa.Text()),
    ("content_items", "text_ky", sa.Text()),
    ("services", "title_ky", sa.String(length=300)),
    ("services", "description_ky", sa.Text()),
    ("services", "cta_ky", sa.String(length=200)),
    ("articles", "title_ky", sa.String(length=300)),
    ("articles", "excerpt_ky", sa.Text()),
    ("articles", "body_ky", sa.Text()),
    ("articles", "category_ky", sa.String(length=100)),
    ("testimonials", "author_role_ky", sa.String(length=300)),
    ("testimonials", "text_ky", sa.Text()),
]


def upgrade() -> None:
    for table, column, type_ in COLUMNS:
        op.add_column(table, sa.Column(column, type_, nullable=True))


def downgrade() -> None:
    for table, column, _ in reversed(COLUMNS):
        op.drop_column(table, column)
