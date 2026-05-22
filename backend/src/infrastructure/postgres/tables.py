import enum
import uuid

from sqlalchemy import UUID, Boolean, Column, Enum, ForeignKey, Integer, MetaData, String, Table


metadata = MetaData()

section_table = Table(
    "sections",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, default=uuid.uuid4),
    Column("title", String(50), nullable=False),
    Column("icon", String(32), nullable=False),
    Column("order_idx", Integer, nullable=False),
)

group_table = Table(
    "groups",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, default=uuid.uuid4),
    Column("title", String(50), nullable=False),
    Column("section_id", UUID(as_uuid=True), ForeignKey("sections.id", ondelete="CASCADE"), nullable=False),
    Column("order_idx", Integer, nullable=False),
)


class BadgeDB(enum.Enum):
    DEEP_DIVE = "Deep Dive"
    NICE_2_HAVE = "Nice to Have"
    MUST_KNOW = "Must Know"


item_table = Table(
    "items",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, default=uuid.uuid4),
    Column("group_id", UUID, ForeignKey("groups.id", ondelete="CASCADE"), nullable=False),
    Column("text", String(255), nullable=False),
    # Column("badge", Enum(BadgeDB), nullable=False),
    Column("badge", Enum(BadgeDB, values_callable=lambda x: [e.value for e in x]), nullable=False),
    Column("order_idx", Integer, nullable=False),
    Column("is_checked", Boolean, default=False, nullable=False),
)
