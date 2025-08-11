"""init

Revision ID: 8f95daa612a2
Revises:
Create Date: 2025-08-10 23:17:15.555346

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "8f95daa612a2"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "example",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("example")
