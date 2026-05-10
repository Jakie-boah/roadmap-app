import pytest
from src.domain.entities.section import Section
from src.domain.values import Id, OrderIdx, Icon, Title


@pytest.fixture
def section():
    return Section(
        icon=Icon("⚡"),
        title=Title("some title"),
        order_idx=OrderIdx(1)
    )
