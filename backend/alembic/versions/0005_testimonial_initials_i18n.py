"""translatable testimonial monograms

Revision ID: 0005
Revises: 0004
Create Date: 2026-08-09

Монограмма в аватаре собирается из имени автора, поэтому на каждом языке своя.
"""
import sqlalchemy as sa
from alembic import op

revision = "0005"
down_revision = "0004"
branch_labels = None
depends_on = None

COLUMNS = ["initials_en", "initials_ar", "initials_ky"]


def upgrade() -> None:
    for column in COLUMNS:
        op.add_column("testimonials", sa.Column(column, sa.String(length=8), nullable=True))


def downgrade() -> None:
    for column in reversed(COLUMNS):
        op.drop_column("testimonials", column)
