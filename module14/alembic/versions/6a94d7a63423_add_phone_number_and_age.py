"""add phone_number and age

Revision ID: 6a94d7a63423
Revises: 1c6f13210075
Create Date: 2026-08-13 23:53:44.570633

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6a94d7a63423'
down_revision: Union[str, Sequence[str], None] = '1c6f13210075'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
   op.add_column('user_table',sa.Column('phone_number',sa.String(20),nullable=True))
   op.add_column('user_table',sa.Column('age',sa.String(100),nullable=True))
       


def downgrade() -> None:
    op.drop_column('user_table','phone_number')
