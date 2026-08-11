"""editable site content: settings, content items, extra fields

Revision ID: 0002
Revises: 0001
Create Date: 2026-08-09

"""
import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "site_settings",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("key", sa.String(length=120), nullable=False),
        sa.Column("group", sa.String(length=60), nullable=False, server_default="general"),
        sa.Column("order", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("kind", sa.String(length=20), nullable=False, server_default="text"),
        sa.Column("note", sa.String(length=300), nullable=True),
        sa.Column("value_ru", sa.Text(), nullable=True),
        sa.Column("value_en", sa.Text(), nullable=True),
        sa.Column("value_ar", sa.Text(), nullable=True),
    )
    op.create_index("ix_site_settings_key", "site_settings", ["key"], unique=True)
    op.create_index("ix_site_settings_group", "site_settings", ["group"])

    op.create_table(
        "content_items",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("section", sa.String(length=60), nullable=False),
        sa.Column("slug", sa.String(length=120), nullable=False),
        sa.Column("order", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("title_ru", sa.Text(), nullable=True),
        sa.Column("title_en", sa.Text(), nullable=True),
        sa.Column("title_ar", sa.Text(), nullable=True),
        sa.Column("subtitle_ru", sa.Text(), nullable=True),
        sa.Column("subtitle_en", sa.Text(), nullable=True),
        sa.Column("subtitle_ar", sa.Text(), nullable=True),
        sa.Column("text_ru", sa.Text(), nullable=True),
        sa.Column("text_en", sa.Text(), nullable=True),
        sa.Column("text_ar", sa.Text(), nullable=True),
        sa.Column(
            "extra",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'{}'::jsonb"),
        ),
    )
    op.create_index("ix_content_items_section", "content_items", ["section"])
    op.create_index("ix_content_items_slug", "content_items", ["slug"])

    op.add_column(
        "services",
        sa.Column("is_featured", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.add_column("services", sa.Column("link", sa.String(length=200), nullable=True))
    op.add_column("services", sa.Column("cta_ru", sa.String(length=200), nullable=True))
    op.add_column("services", sa.Column("cta_en", sa.String(length=200), nullable=True))
    op.add_column("services", sa.Column("cta_ar", sa.String(length=200), nullable=True))

    op.add_column("articles", sa.Column("category_ru", sa.String(length=100), nullable=True))
    op.add_column("articles", sa.Column("category_en", sa.String(length=100), nullable=True))
    op.add_column("articles", sa.Column("category_ar", sa.String(length=100), nullable=True))
    op.add_column("articles", sa.Column("read_minutes", sa.Integer(), nullable=True))

    op.add_column("testimonials", sa.Column("initials", sa.String(length=8), nullable=True))

    op.add_column(
        "contact_submissions", sa.Column("topic", sa.String(length=200), nullable=True)
    )
    op.alter_column("contact_submissions", "message", existing_type=sa.Text(), nullable=True)


def downgrade() -> None:
    op.alter_column("contact_submissions", "message", existing_type=sa.Text(), nullable=False)
    op.drop_column("contact_submissions", "topic")
    op.drop_column("testimonials", "initials")
    op.drop_column("articles", "read_minutes")
    op.drop_column("articles", "category_ar")
    op.drop_column("articles", "category_en")
    op.drop_column("articles", "category_ru")
    op.drop_column("services", "cta_ar")
    op.drop_column("services", "cta_en")
    op.drop_column("services", "cta_ru")
    op.drop_column("services", "link")
    op.drop_column("services", "is_featured")
    op.drop_index("ix_content_items_slug", table_name="content_items")
    op.drop_index("ix_content_items_section", table_name="content_items")
    op.drop_table("content_items")
    op.drop_index("ix_site_settings_group", table_name="site_settings")
    op.drop_index("ix_site_settings_key", table_name="site_settings")
    op.drop_table("site_settings")
