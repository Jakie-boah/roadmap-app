import pytest

from src.domain.entities.section import Section
from src.domain.entities.group import Group
from src.domain.entities.item import Item
from src.domain.values import Icon, OrderIdx, Title, Text, Badge, IsChecked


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
