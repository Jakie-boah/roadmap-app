from sqlalchemy import RowMapping

from src.application.dto.group import GroupDTO
from src.application.dto.item import ItemDTO
from src.application.dto.section import SectionDTO, SectionOrderDTO
from src.domain.entities.group import Group
from src.domain.entities.item import Item
from src.domain.entities.section import Section
from src.domain.values import Badge, Icon, Id, IsChecked, OrderIdx, Text, Title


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
        order_idx=OrderIdx(payload.order_idx),
    )


def map_from_dto_to_group(payload: GroupDTO) -> Group:
    return Group(
        id=Id(payload.id) if payload.id else None,
        title=Title(payload.title),
        order_idx=OrderIdx(payload.order_idx),
        section_id=Id(payload.section_id),
    )


def map_from_dto_to_item(payload: ItemDTO) -> Item:
    return Item(
        id=Id(payload.id) if payload.id else None,
        text=Text(payload.text),
        is_checked=IsChecked(payload.is_checked),
        group_id=Id(payload.group_id),
        order_idx=OrderIdx(payload.order_idx),
        badge=payload.badge,
    )


def map_item_to_domain(row: RowMapping) -> Item:
    return Item(
        id=Id(row.id),
        text=Text(row.text),
        order_idx=OrderIdx(row.order_idx),
        is_checked=IsChecked(row.is_checked),
        group_id=Id(row.group_id),
        badge=Badge(row.badge.value),
    )


def map_group_to_domain(row: RowMapping) -> Group:
    return Group(
        id=Id(row.id),
        title=Title(row.title),
        order_idx=OrderIdx(row.order_idx),
        section_id=Id(row.section_id),
    )


def map_section_order_payload(payload: list[SectionOrderDTO]) -> list[tuple[Id, OrderIdx]]:
    return [
        (Id(section.section_id), OrderIdx(section.order_idx))
        for section in payload
    ]
