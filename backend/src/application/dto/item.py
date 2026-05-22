from dataclasses import dataclass
from uuid import UUID

from src.domain.values.enums import Badge


@dataclass(frozen=True, slots=True)
class ItemDTO:
    group_id: UUID
    text: str
    badge: Badge
    order_idx: int
    is_checked: bool
    id: UUID | None = None
