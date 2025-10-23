"""all content column

Revision ID: d8db4dad8c6d
Revises: a8a04bc2fc0a
Create Date: 2025-10-23 10:13:08.030710

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd8db4dad8c6d'
down_revision: Union[str, Sequence[str], None] = 'a8a04bc2fc0a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column('content',sa.String,nullable=False))
    """Upgrade schema."""
    pass


def downgrade() -> None:
    op.drop_column('posts','content')
    """Downgrade schema."""
    pass
