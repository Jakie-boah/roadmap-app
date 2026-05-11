import pytest
import pytest_asyncio

from src.application.dto.group import GroupDTO
from src.application.use_cases.create_group import CreateGroupUseCase
from src.application.use_cases.create_section import CreateSectionUseCase
from src.domain.entities.group import Group
from src.domain.entities.section import Section


@pytest_asyncio.fixture
async def section_use_case(container, section_dto) -> Section:
    use_case = await container.get(CreateSectionUseCase)
    return await use_case(section_dto)


@pytest_asyncio.fixture
async def use_case(container):
    return await container.get(CreateGroupUseCase)


@pytest.fixture()
def group_dto():
    def __inner(section: Section) -> GroupDTO:
        return GroupDTO(
            title="fake title",
            order_idx=1,
            section_id=section.id.value
        )

    return __inner


@pytest.mark.asyncio
async def test_create_group(section_use_case, group_dto, use_case, uow, logger):
    group_dto = group_dto(section_use_case)
    group: Group = await use_case(group_dto)
    await uow._session.close()
    logger.info(group)
    group: Group = await uow.group.get(id=group.id)
    assert group
