"""translatable testimonial author names

Revision ID: 0004
Revises: 0003
Create Date: 2026-08-09

Колонка author_name остаётся исходной (русской) и служит ключом сидера,
переводы лежат рядом; сериализатор берёт язык с fallback на неё.
"""
import sqlalchemy as sa
from alembic import op

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None

COLUMNS = ["author_name_en", "author_name_ar", "author_name_ky"]


def upgrade() -> None:
    for column in COLUMNS:
        op.add_column("testimonials", sa.Column(column, sa.String(length=200), nullable=True))


def downgrade() -> None:
    for column in reversed(COLUMNS):
        op.drop_column("testimonials", column)
