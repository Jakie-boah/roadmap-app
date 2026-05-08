from src.domain.entities.section import Section
from src.domain.values import Id, OrderIdx, Icon, Title


def test_section_optional():
    section = Section(
        icon=Icon("⚡"),
        title=Title("some title"),
        order_idx=OrderIdx(1)
    )
    assert section
    assert section.id is None
    assert section.icon
    assert section.title
    assert section.order_idx


def test_section():
    assert Section(
        id=Id(1),
        icon=Icon("⚡"),
        title=Title("some title"),
        order_idx=OrderIdx(1)
    )
