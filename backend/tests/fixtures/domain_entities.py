import pytest
import pytest_asyncio
import uuid
from copy import deepcopy

from src.domain.entities.section import Section
from src.domain.entities.group import Group
from src.domain.entities.item import Item
from src.domain.values import Icon, OrderIdx, Title, Text, Badge, IsChecked, Id


@pytest.fixture
def section():
    return Section(icon=Icon("⚡"), title=Title("some title"), order_idx=OrderIdx(1))


@pytest.fixture
def group(section):
    return Group(
        section_id=section.id,
        title=Title("some group title"),
        order_idx=OrderIdx(1),
    )


@pytest.fixture
def item(group):
    return Item(
        group_id=group.id,
        text=Text("some item text"),
        badge=Badge.MUST_KNOW,
        order_idx=OrderIdx(1),
        is_checked=IsChecked(True),
    )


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


@pytest_asyncio.fixture
async def insert_couple_groups(section, group, uow) -> list[Group]:
    done = []

    await uow.section.save(section)

    for order in range(1, 6):
        group = deepcopy(group)

        group._id = Id(uuid.uuid4())
        group._order_idx = OrderIdx(order)

        await uow.group.save(group)

        done.append(group)

    await uow.commit()
    return done
