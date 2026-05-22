import uuid
from src.domain.values import Id, OrderIdx
import pytest
import pytest_asyncio
from src.application.interfaces.reader.roadmap import RoadMapReader, RoadMapSection
from src.domain.entities.group import Group
from src.domain.entities.item import Item
from src.domain.entities.section import Section
from copy import deepcopy


@pytest_asyncio.fixture
async def reader(container):
    return await container.get(RoadMapReader)


@pytest_asyncio.fixture
async def insert_section_group_item(uow, section, group, item) -> tuple[Section, Group, Item]:
    await uow.section.save(section)
    await uow.group.save(group)
    await uow.item.save(item)

    await uow.commit()

    return section, group, item


@pytest_asyncio.fixture
async def insert_only_section(uow, section) -> Section:
    await uow.section.save(section)
    await uow.commit()
    return section


@pytest_asyncio.fixture
async def insert_section_and_group(uow, section, group) -> tuple[Section, Group]:
    await uow.section.save(section)
    await uow.group.save(group)

    await uow.commit()

    return section, group


@pytest.mark.asyncio
async def test_get_full_roadmap(insert_section_group_item, reader, logger):
    section, group, item = insert_section_group_item

    results: list[RoadMapSection] = await reader.get()
    assert len(results) == 1

    [result] = results

    assert_section(result, section)

    assert result["groups"]

    [road_map_group] = result["groups"]

    assert_group(road_map_group, group)

    assert road_map_group["items"]

    [road_map_item] = road_map_group["items"]

    assert_item(road_map_item, item)


@pytest.mark.asyncio
async def test_get_only_section(insert_only_section, reader, logger):
    section = insert_only_section

    results: list[RoadMapSection] = await reader.get()

    [result] = results
    assert_section(result, section)

    assert result["groups"] == []


@pytest.mark.asyncio
async def test_get_section_and_group(insert_section_and_group, reader, logger):
    section, group = insert_section_and_group

    results: list[RoadMapSection] = await reader.get()

    [result] = results

    assert_section(result, section)

    assert result["groups"]

    [road_map_group] = result["groups"]

    assert_group(road_map_group, group)

    assert road_map_group["items"] == []


@pytest_asyncio.fixture
async def insert_couple_sections(section, uow) -> list[Section]:
    done = []

    for order in range(1, 4):
        section = deepcopy(section)

        section._id = Id(uuid.uuid4())
        section._order_idx = OrderIdx(order)

        await uow.section.save(section)

        done.append(section)

    await uow.commit()

    return done


@pytest.mark.asyncio
async def test_read_list_only_sections(insert_couple_sections, reader, logger):
    sections = insert_couple_sections
    results: list[RoadMapSection] = await reader.get()

    assert len(results) == len(sections)

    for result, section in zip(results, sections):
        assert_section(result, section)


@pytest_asyncio.fixture
async def insert_couple_sections_and_couple_groups(insert_couple_sections, uow, group) -> tuple[
    list[Section], list[Group]
]:
    sections = insert_couple_sections
    done = []

    for section in sections:

        for order_idx in range(1, 4):
            group = deepcopy(group)

            group._section_id = section.id
            group._id = Id(uuid.uuid4())
            group._order_idx = OrderIdx(order_idx)

            await uow.group.save(group)
            done.append(group)

    await uow.commit()

    return sections, done


@pytest_asyncio.fixture
async def insert_couple_sections_and_couple_groups_and_couple_items(insert_couple_sections_and_couple_groups, uow,
                                                                    item) -> tuple[
    list[Section], list[Group], list[Item]
]:
    sections, groups = insert_couple_sections_and_couple_groups
    done = []

    for group in groups:
        for order_idx in range(1, 8):
            item = deepcopy(item)

            item._id = Id(uuid.uuid4())
            item._order_idx = OrderIdx(order_idx)
            item._group_id = group.id

            await uow.item.save(item)

            done.append(item)

    await uow.commit()

    return sections, groups, done


@pytest.mark.asyncio
async def test_read_list_section_and_groups(insert_couple_sections_and_couple_groups, reader, logger):
    sections, groups = insert_couple_sections_and_couple_groups
    results: list[RoadMapSection] = await reader.get()

    assert len(results) == len(sections)
    for roadmap_section, section in zip(results, sections):
        assert_section(roadmap_section, section)

        for roadmap_group, group in zip(
                roadmap_section["groups"],
                list(filter(lambda x: x.section_id.value == roadmap_section['id'], groups))
        ):
            assert_group(roadmap_group, group)


@pytest.mark.asyncio
async def test_read_list_section_and_groups_and_items(
        insert_couple_sections_and_couple_groups_and_couple_items,
        reader,
        logger
):
    sections, groups, items = insert_couple_sections_and_couple_groups_and_couple_items
    results: list[RoadMapSection] = await reader.get()

    assert len(results) == len(sections)

    for roadmap_section, section in zip(results, sections):
        assert_section(roadmap_section, section)

        for roadmap_group, group in zip(
                roadmap_section["groups"],
                list(filter(lambda x: x.section_id.value == roadmap_section['id'], groups))
        ):
            assert_group(roadmap_group, group)
            for roadmap_item, item in zip(
                    roadmap_group["items"],
                    list(filter(lambda x: x.group_id.value == roadmap_group['id'], items))
            ):
                assert_item(roadmap_item, item)


def assert_section(result, expected: Section):
    assert result["id"] == str(expected.id.value)
    assert result["icon"] == expected.icon.value
    assert result["title"] == expected.title.value
    assert result["order_idx"] == expected.order_idx.value


def assert_group(result, expected: Group):
    assert result["id"] == str(expected.id.value)
    assert result["section_id"] == str(expected.section_id.value)
    assert result["title"] == expected.title.value
    assert result["order_idx"] == expected.order_idx.value


def assert_item(result, expected: Item):
    assert result["id"] == str(expected.id.value)
    assert result["text"] == expected.text.value
    assert result["group_id"] == str(expected.group_id.value)
    assert result["badge"] == expected.badge.value
    assert result["is_checked"] == expected.is_checked.value
    assert result["order_idx"] == expected.order_idx.value
