import uuid

from src.domain.entities.group import Group
from src.domain.values import Id, OrderIdx, Title


def test_group_optional():
    group = Group(
        section_id=Id(uuid.uuid4()),
        title=Title("title"),
        order_idx=OrderIdx(1),
    )
    assert group
    assert group.id is not None
    assert group.section_id
    assert group.title
    assert group.order_idx


def test_group():
    group = Group(
        id=Id(uuid.uuid4()),
        section_id=Id(uuid.uuid4()),
        title=Title("title"),
        order_idx=OrderIdx(1),
    )
    assert group
