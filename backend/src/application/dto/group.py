from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True, slots=True)
class GroupDTO:
    title: str
    order_idx: int
    section_id: UUID
    id: UUID | None = None
