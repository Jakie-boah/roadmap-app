from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SectionDTO:
    icon: str
    title: str
    order_idx: int
    id: int | None = None
