import pytest

from src.application.dto.group import GroupDTO
from src.application.dto.section import SectionDTO


@pytest.fixture
def section_dto():
    return SectionDTO(
        title="title",
        icon="r",
        order_idx=1,
    )
