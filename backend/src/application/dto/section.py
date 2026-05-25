from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True, slots=True)
class SectionDTO:
    icon: str
    title: str
    order_idx: int
    id: UUID | None = None


@dataclass(frozen=True, slots=True)
class SectionOrderDTO:
    section_id: UUID
    order_idx: int


@dataclass(frozen=True, slots=True)
class ChangeSectionsOrderDTO:
    new_order: list[SectionOrderDTO]
