"""store LeetCode submission ids as BIGINT

LeetCode submission ids have passed 2^31, so saving a verification failed
with "integer out of range".

Revision ID: ff44ee55ff66
Revises: ff33dd44ee55
"""

from alembic import op
import sqlalchemy as sa


revision = "ff44ee55ff66"
down_revision = "ff33dd44ee55"
branch_labels = None
depends_on = None


def upgrade() -> None:
    if op.get_bind().dialect.name != "postgresql":
        return  # SQLite integers are already 64-bit
    op.alter_column(
        "leetcode_account_verifications",
        "verified_submission_id",
        type_=sa.BigInteger(),
        existing_type=sa.Integer(),
        existing_nullable=True,
    )


def downgrade() -> None:
    if op.get_bind().dialect.name != "postgresql":
        return
    op.alter_column(
        "leetcode_account_verifications",
        "verified_submission_id",
        type_=sa.Integer(),
        existing_type=sa.BigInteger(),
        existing_nullable=True,
    )
