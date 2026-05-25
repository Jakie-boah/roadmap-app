import random

from src.application.interfaces.postgres.services import GroupOrderService
from copy import deepcopy
import pytest
import pytest_asyncio
from src.domain.values import Id, OrderIdx
from src.domain.entities.section import Section
import uuid

from src.infrastructure.postgres.tables import  group_table
from sqlalchemy import select


@pytest_asyncio.fixture
async def group_order_service(container):
    return await container.get(GroupOrderService)


@pytest.mark.asyncio
async def test_group_order(insert_couple_groups, group_order_service, session, logger):
    groups = insert_couple_groups

    order = [group.order_idx.value for group in groups]
    random.shuffle(order)

    new_orders = []

    for order, group in zip(order, groups):
        new_orders.append((group.id, OrderIdx(order)))

    await group_order_service.bulk_update_order(orders=new_orders)
    await session.commit()

    rows = await session.execute(select(group_table))
    selected = rows.mappings().all()

    for group in selected:
        new_order = list(filter(lambda x: x[0].value == group.id, new_orders)).pop()
        assert new_order[1].value == group.order_idx
