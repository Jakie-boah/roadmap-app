import pytest
import pytest_asyncio

from src.application.use_cases.create_section import CreateSectionUseCase
from src.domain.entities.section import Section


@pytest_asyncio.fixture
async def use_case(container):
    return await container.get(CreateSectionUseCase)


@pytest.mark.asyncio
async def test_create_section(use_case, section_dto, uow):
    section: Section = await use_case(section_dto)
    await uow._session.close()

    section: Section = await uow.section.get(id=section.id)
    assert section
