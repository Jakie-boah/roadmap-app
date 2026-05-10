from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True, slots=True)
class SectionDTO:
    icon: str
    title: str
    order_idx: int
    id: UUID | None = None
