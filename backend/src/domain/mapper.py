from sqlalchemy import RowMapping

from src.application.dto.section import SectionDTO
from src.domain.entities.section import Section
from src.domain.values import Icon, Id, OrderIdx, Title


def map_section_to_domain(row: RowMapping) -> Section:
    return Section(
        id=Id(row.id),
        icon=Icon(row.icon),
        title=Title(row.title),
        order_idx=OrderIdx(row.order_idx),
    )


def map_from_dto_to_section(payload: SectionDTO) -> Section:
    return Section(
            id=Id(payload.id) if payload.id else None,
            icon=Icon(payload.icon),
            title=Title(payload.title),
            order_idx=OrderIdx(payload.order_idx)
            )
