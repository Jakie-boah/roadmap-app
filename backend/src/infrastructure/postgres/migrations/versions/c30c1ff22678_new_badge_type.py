"""new badge type

Revision ID: c30c1ff22678
Revises: 5f3d233695cb
Create Date: 2026-05-14 10:55:28.452452

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c30c1ff22678'
down_revision: Union[str, Sequence[str], None] = '5f3d233695cb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("ALTER TYPE badgedb RENAME TO badgedb_old")
    op.execute("CREATE TYPE badgedb AS ENUM ('Deep Dive', 'Nice to Have', 'Must Know')")
    op.execute("ALTER TABLE items ALTER COLUMN badge TYPE badgedb USING badge::text::badgedb")
    op.execute("DROP TYPE badgedb_old")


def downgrade() -> None:
    op.execute("ALTER TYPE badgedb RENAME TO badgedb_old")
    op.execute("CREATE TYPE badgedb AS ENUM ('DEEP_DIVE', 'NICE_2_HAVE', 'MUST_KNOW')")
    op.execute("ALTER TABLE items ALTER COLUMN badge TYPE badgedb USING badge::text::badgedb")
    op.execute("DROP TYPE badgedb_old")