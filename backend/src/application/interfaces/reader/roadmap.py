from typing import Protocol, TypedDict


class RoadMapItem(TypedDict):
    id: str
    text: str
    group_id: str
    badge: str
    is_checked: bool
    order_idx: int


class RoadMapGroup(TypedDict):
    id: str
    section_id: str
    title: str
    order_idx: int
    items: list[RoadMapItem]


class RoadMapSection(TypedDict):
    id: str
    icon: str
    title: str
    order_idx: int

    groups: list[RoadMapGroup]


class RoadMapReader(Protocol):
    async def get(self) -> list[RoadMapSection]:
        pass
