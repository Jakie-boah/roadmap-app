import enum

from sqlalchemy import BigInteger, Boolean, Column, Enum, ForeignKey, Integer, MetaData, String, Table


metadata = MetaData()

section_table = Table(
    "sections",
    metadata,
    Column("id", BigInteger, primary_key=True, autoincrement=True),
    Column("title", String(50), nullable=False),
    Column("icon", String(32), nullable=False),
    Column("order_idx", Integer, nullable=False),
)

group_table = Table(
    "groups",
    metadata,
    Column("id", BigInteger, primary_key=True, autoincrement=True),
    Column("title", String(50), nullable=False),
    Column(
        "section_id",
        BigInteger,
        ForeignKey("sections.id", ondelete="CASCADE"), nullable=False
    ),
    Column("order_idx", Integer, nullable=False),
)


class BadgeDB(enum.Enum):
    DEEP_DIVE = "Deep Dive"
    NICE_2_HAVE = "Nice to Have"
    MUST_KNOW = "Must Know"


item_table = Table(
    "items",
    metadata,
    Column("id", BigInteger, primary_key=True, autoincrement=True),
    Column(
        "group_id",
        BigInteger,
        ForeignKey("groups.id", ondelete="CASCADE"),
        nullable=False
    ),
    Column("text", String(255), nullable=False),
    Column("badge", Enum(BadgeDB), nullable=False),
    Column("order_idx", Integer, nullable=False),
    Column("is_checked", Boolean, default=False, nullable=False),
)
