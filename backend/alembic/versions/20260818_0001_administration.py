"""create administration domain

Revision ID: 20260818_0001
Revises:
Create Date: 2026-08-18 15:30:00
"""
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

revision = "20260818_0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    status = postgresql.ENUM("draft", "active", "paused", "archived", name="automation_status")
    status.create(op.get_bind(), checkfirst=True)
    op.create_table(
        "departments",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("name", sa.String(length=120), nullable=False),
        sa.Column("slug", sa.String(length=80), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("slug", name="uq_departments_slug"),
    )
    op.create_table(
        "automations",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("department_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("owner", sa.String(length=120), nullable=False),
        sa.Column(
            "status",
            postgresql.ENUM(name="automation_status", create_type=False),
            nullable=False,
        ),
        sa.Column("technology", sa.String(length=80), nullable=True),
        sa.Column("repository_url", sa.String(length=500), nullable=True),
        sa.Column("configuration", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint("char_length(name) >= 3", name="ck_automations_name_length"),
        sa.ForeignKeyConstraint(["department_id"], ["departments.id"], ondelete="RESTRICT"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_automations_department_id", "automations", ["department_id"])
    op.create_index("ix_automations_status", "automations", ["status"])


def downgrade() -> None:
    op.drop_index("ix_automations_status", table_name="automations")
    op.drop_index("ix_automations_department_id", table_name="automations")
    op.drop_table("automations")
    op.drop_table("departments")
    postgresql.ENUM(name="automation_status").drop(op.get_bind(), checkfirst=True)
