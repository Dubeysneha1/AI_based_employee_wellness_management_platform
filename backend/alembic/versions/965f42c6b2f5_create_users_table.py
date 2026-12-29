"""Create users table

Revision ID: 965f42c6b2f5
Revises: 18724a69d881
Create Date: 2026-10-30 19:06:19.860828

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '965f42c6b2f5'
down_revision: Union[str, Sequence[str], None] = '18724a69d881'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
