"""persist extracted PDF text for durable document study

Revision ID: 0004_document_content
Revises: 0003_user_preferences
"""
from alembic import op
import sqlalchemy as sa

revision = "0004_document_content"
down_revision = "0003_user_preferences"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("documents", sa.Column("extracted_text", sa.Text(), nullable=True))


def downgrade():
    op.drop_column("documents", "extracted_text")
