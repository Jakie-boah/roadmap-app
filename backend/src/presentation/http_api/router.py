from dishka import FromDishka
from dishka.integrations.fastapi import inject
from fastapi import APIRouter

from src.application.dto.group import GroupDTO
from src.application.dto.item import ItemDTO
from src.application.dto.section import ChangeSectionsOrderDTO, SectionDTO
from src.application.interfaces.reader.roadmap import RoadMapReader, RoadMapSection
from src.application.use_cases.change_section_order import ChangeSectionOrderUseCase
from src.application.use_cases.create_group import CreateGroupUseCase
from src.application.use_cases.create_item import CreateItemUseCase
from src.application.use_cases.create_section import CreateSectionUseCase


router = APIRouter(prefix="/roadmap")


@router.get("/")
@inject
async def get_roadmap(reader: FromDishka[RoadMapReader]) -> list[RoadMapSection]:
    return await reader.get()


@router.post("/section")
@inject
async def create_section(payload: SectionDTO, use_case: FromDishka[CreateSectionUseCase]) -> SectionDTO:
    section = await use_case(payload)

    return SectionDTO(
        id=section.id.value,
        title=section.title.value,
        icon=section.icon.value,
        order_idx=section.order_idx.value,
    )


@router.post("/group")
@inject
async def create_group(payload: GroupDTO, use_case: FromDishka[CreateGroupUseCase]) -> GroupDTO:
    group = await use_case(payload)
    return GroupDTO(
        id=group.id.value,
        title=group.title.value,
        section_id=group.section_id.value,
        order_idx=group.order_idx.value,
    )


@router.post("/item")
@inject
async def create_item(payload: ItemDTO, use_case: FromDishka[CreateItemUseCase]) -> ItemDTO:
    item = await use_case(payload)
    return ItemDTO(
        id=item.id.value,
        order_idx=item.order_idx.value,
        text=item.text.value,
        is_checked=item.is_checked.value,
        group_id=item.group_id.value,
        badge=item.badge,
    )


@router.patch("/section/order")
@inject
async def change_section_order(
        payload: ChangeSectionsOrderDTO,
        use_case: FromDishka[ChangeSectionOrderUseCase]
):
    await use_case(payload)
    return payload
