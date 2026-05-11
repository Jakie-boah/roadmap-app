from dishka import FromDishka
from dishka.integrations.fastapi import inject
from fastapi import APIRouter

from src.application.dto.group import GroupDTO
from src.application.dto.section import SectionDTO
from src.application.use_cases.create_group import CreateGroupUseCase
from src.application.use_cases.create_section import CreateSectionUseCase

router = APIRouter(prefix="/roadmap")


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
