import random

import pytest
import pytest_asyncio

from src.application.use_cases.change_section_order import ChangeSectionOrderUseCase
from src.application.dto.section import SectionOrderDTO, ChangeSectionsOrderDTO

from sqlalchemy import select

from src.infrastructure.postgres.tables import section_table


@pytest_asyncio.fixture
async def use_case(container):
    return await container.get(ChangeSectionOrderUseCase)


@pytest.mark.asyncio
async def test_change_section_order(use_case, logger, session, insert_couple_sections):
    sections = insert_couple_sections

    order = [section.order_idx.value for section in sections]
    random.shuffle(order)

    new_order = []

    for order, section in zip(order, sections):
        new_order.append(SectionOrderDTO(section_id=section.id.value, order_idx=order))

    await use_case(ChangeSectionsOrderDTO(new_order=new_order))

    rows = await session.execute(select(section_table))
    selected = rows.mappings().all()

    logger.info(selected)

    for section in selected:
        new_order_ = list(filter(lambda x: x.section_id == section.id, new_order)).pop()
        assert new_order_.order_idx == section.order_idx
