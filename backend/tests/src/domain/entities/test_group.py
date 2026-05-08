from src.domain.entities.group import Group
from src.domain.values import Id, Title, OrderIdx


def test_group_optional():
    group = Group(
        section_id=Id(1),
        title=Title("title"),
        order_idx=OrderIdx(1),
    )
    assert group
    assert group.id is None
    assert group.section_id
    assert group.title
    assert group.order_idx


def test_group():
    group = Group(
        id=Id(1),
        section_id=Id(1),
        title=Title("title"),
        order_idx=OrderIdx(1),
    )
    assert group
