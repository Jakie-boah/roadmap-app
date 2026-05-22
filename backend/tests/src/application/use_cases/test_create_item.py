import pytest
import pytest_asyncio

from src.application.dto.group import GroupDTO
from src.application.dto.item import ItemDTO
from src.application.use_cases.create_group import CreateGroupUseCase
from src.application.use_cases.create_section import CreateSectionUseCase
from src.application.use_cases.create_item import CreateItemUseCase
from src.domain.entities.group import Group
from src.domain.entities.section import Section
from src.domain.entities.item import Item
from src.domain.values import Badge


@pytest_asyncio.fixture
async def section_use_case(container, section_dto) -> Section:
    use_case = await container.get(CreateSectionUseCase)
    return await use_case(section_dto)


@pytest_asyncio.fixture
async def group_use_case(container, section_use_case):
    section = section_use_case
    dto = GroupDTO(
        title="fake title",
        order_idx=1,
        section_id=section.id.value
    )
    use_case = await container.get(CreateGroupUseCase)
    return await use_case(dto)


@pytest_asyncio.fixture
async def use_case(container):
    return await container.get(CreateItemUseCase)


@pytest.mark.asyncio
async def test_create_item(group_use_case, uow, use_case, logger):
    group: Group = group_use_case
    dto = ItemDTO(
        group_id=group.id.value,
        text="text",
        is_checked=False,
        badge=Badge.MUST_KNOW,
        order_idx=1,
    )
    item: Item = await use_case(dto)
    await uow._session.close()

    logger.info(item)
    item: Item = await uow.item.get(id=item.id)
    assert item
