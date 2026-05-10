import uuid

import pytest
import pytest_asyncio

from src.domain.values import Id
from src.infrastructure.postgres.exceptions import NotFoundError
from src.infrastructure.postgres.repositories import SectionPostgresRepository


@pytest_asyncio.fixture
async def repo(session):
    return SectionPostgresRepository(session)


@pytest.mark.asyncio
async def test_save(repo, section):
    await repo.save(section)
    await repo._session.commit()


@pytest.mark.asyncio
async def test_save_and_get(repo, section, logger):
    await repo.save(section)

    result = await repo.get(section.id)
    logger.info(result)

    assert result.icon.value == section.icon.value
    assert result.title.value == section.title.value
    assert result.order_idx.value == section.order_idx.value


@pytest.mark.asyncio
async def test_get_error(repo):
    with pytest.raises(NotFoundError):
        await repo.get(Id(uuid.uuid4()))
