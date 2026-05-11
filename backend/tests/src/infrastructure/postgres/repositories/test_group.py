import uuid

import pytest
import pytest_asyncio

from src.domain.values import Id
from src.infrastructure.postgres.exceptions import NotFoundError
from src.infrastructure.postgres.repositories import GroupPostgresRepository, SectionPostgresRepository


@pytest_asyncio.fixture
async def repo(session):
    return GroupPostgresRepository(session)


@pytest_asyncio.fixture
async def insert_section(session, section):
    await SectionPostgresRepository(session).save(section)


@pytest.mark.asyncio
async def test_save(insert_section, repo, group):
    await repo.save(group)
    await repo._session.commit()


@pytest.mark.asyncio
async def test_save_and_get(insert_section, repo, group, logger):
    await repo.save(group)

    result = await repo.get(group.id)
    logger.info(result)

    assert result.section_id.value == group.section_id.value
    assert result.title.value == group.title.value
    assert result.order_idx.value == group.order_idx.value


@pytest.mark.asyncio
async def test_get_error(insert_section, repo):
    with pytest.raises(NotFoundError):
        await repo.get(Id(uuid.uuid4()))
