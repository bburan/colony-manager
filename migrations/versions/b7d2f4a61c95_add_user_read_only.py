"""Add User.read_only

View-only accounts (e.g. veterinarians reviewing records). Existing
accounts keep full edit access.

Revision ID: b7d2f4a61c95
Revises: a3c8e5f17d42
Create Date: 2026-12-01

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = 'b7d2f4a61c95'
down_revision: Union[str, Sequence[str], None] = 'a3c8e5f17d42'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('user', sa.Column(
        'read_only', sa.Boolean(), server_default=sa.false(), nullable=False,
    ))


def downgrade() -> None:
    op.drop_column('user', 'read_only')
