import random

from src.application.interfaces.postgres.services import SectionOrderService
from copy import deepcopy
import pytest
import pytest_asyncio
from src.domain.values import Id, OrderIdx
from src.domain.entities.section import Section
import uuid

from src.infrastructure.postgres.tables import section_table
from sqlalchemy import select


@pytest_asyncio.fixture
async def section_order_service(container):
    return await container.get(SectionOrderService)


@pytest_asyncio.fixture
async def insert_couple_sections(section, uow) -> list[Section]:
    done = []

    for order in range(1, 6):
        section = deepcopy(section)

        section._id = Id(uuid.uuid4())
        section._order_idx = OrderIdx(order)

        await uow.section.save(section)

        done.append(section)

    await uow.commit()
    return done


@pytest.mark.asyncio
async def test_section_order(insert_couple_sections, section_order_service, uow, logger):
    sections = insert_couple_sections

    order = [section.order_idx.value for section in sections]
    random.shuffle(order)

    new_orders = []

    for order, section in zip(order, sections):
        new_orders.append((section.id, OrderIdx(order),))

    logger.info(new_orders)

    logger.info(uow._session)
    await section_order_service.bulk_update_order(orders=new_orders)
    await uow._session.commit()

    rows = await uow._session.execute(select(section_table))
    selected = rows.mappings().all()

    logger.info(selected)

    for section in selected:
        new_order = list(filter(lambda x: x[0].value == section.id, new_orders)).pop()
        assert new_order[1].value == section.order_idx
