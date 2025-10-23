"""user table

Revision ID: 1643d320e093
Revises: d8db4dad8c6d
Create Date: 2025-10-23 10:18:30.938770

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1643d320e093'
down_revision: Union[str, Sequence[str], None] = 'd8db4dad8c6d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
