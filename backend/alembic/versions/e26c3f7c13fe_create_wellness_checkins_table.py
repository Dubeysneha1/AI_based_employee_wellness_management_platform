"""Create wellness checkins table

Revision ID: e26c3f7c13fe
Revises: 1d74c9d71053
Create Date: 2026-10-30 20:43:23.244981

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e26c3f7c13fe'
down_revision: Union[str, Sequence[str], None] = '1d74c9d71053'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
