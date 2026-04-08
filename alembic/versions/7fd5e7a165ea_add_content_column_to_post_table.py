"""add content column to post table

Revision ID: 7fd5e7a165ea
Revises: 15b517a46fd8
Create Date: 2026-04-08 09:44:52.659199

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7fd5e7a165ea'
down_revision: Union[str, Sequence[str], None] = '15b517a46fd8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content')
    pass
