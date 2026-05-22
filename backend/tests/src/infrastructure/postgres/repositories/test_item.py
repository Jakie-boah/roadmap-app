import uuid

import pytest
import pytest_asyncio

from src.domain.values import Id
from src.infrastructure.postgres.exceptions import NotFoundError
from src.infrastructure.postgres.repositories import ItemPostgresRepository, GroupPostgresRepository, \
    SectionPostgresRepository


@pytest_asyncio.fixture
async def repo(session):
    return ItemPostgresRepository(session)


@pytest_asyncio.fixture
async def insert_section(session, section):
    await SectionPostgresRepository(session).save(section)


@pytest_asyncio.fixture
async def insert_group(insert_section, session, group):
    await GroupPostgresRepository(session).save(group)


@pytest.mark.asyncio
async def test_save(logger, insert_group, repo, item):
    logger.info(item)
    await repo.save(item)
    await repo._session.commit()


@pytest.mark.asyncio
async def test_save_and_get(insert_group, repo, item, logger):
    await repo.save(item)

    result = await repo.get(item.id)
    logger.info(result)

    assert result.group_id.value == item.group_id.value
    assert result.text.value == item.text.value
    assert result.order_idx.value == item.order_idx.value
    assert result.is_checked.value == item.is_checked.value
    assert result.badge.value == item.badge.value


@pytest.mark.asyncio
async def test_get_error(repo):
    with pytest.raises(NotFoundError):
        await repo.get(Id(uuid.uuid4()))
