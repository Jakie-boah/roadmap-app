import uuid

from src.domain.entities.item import Item
from src.domain.values import Badge, Id, IsChecked, OrderIdx, Text


def test_item_optional():
    item = Item(
        group_id=Id(uuid.uuid4()),
        text=Text("text"),
        badge=Badge.MUST_KNOW,
        order_idx=OrderIdx(1),
        is_checked=IsChecked(True),
    )
    assert item
    assert item.id is not None
    assert item.text
    assert item.group_id
    assert item.badge
    assert item.order_idx
    assert item.is_checked


def test_item():
    assert Item(
        id=Id(uuid.uuid4()),
        group_id=Id(uuid.uuid4()),
        text=Text("text"),
        badge=Badge.MUST_KNOW,
        order_idx=OrderIdx(1),
        is_checked=IsChecked(True),
    )
