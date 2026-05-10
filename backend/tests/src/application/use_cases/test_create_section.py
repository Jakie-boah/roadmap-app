from src.application.use_cases.create_section import CreateSectionUseCase
from src.domain.entities.section import Section
from src.domain.values.numbers import Id
import pytest
import pytest_asyncio


@pytest_asyncio.fixture
async def use_case(container):
    return await container.get(CreateSectionUseCase)


@pytest.mark.asyncio
async def test_create_section(use_case, section_dto, uow):
    await use_case(section_dto)
    await uow._session.close()

    section: Section = await uow.section.get(id=Id(1))
    assert section
