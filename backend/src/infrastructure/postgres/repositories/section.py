from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.postgres.repository import Repository
from src.domain.entities.section import Section
from src.domain.mapper import map_section_to_domain
from src.domain.values.numbers import Id
from src.infrastructure.postgres.exceptions import NotFoundError
from src.infrastructure.postgres.tables import section_table


class SectionPostgresRepository(Repository[Section]):
    def __init__(self, session: AsyncSession):
        self._session = session

    async def save(self, section: Section) -> None:
        values = {
            "title": section.title.value,
            "icon": section.icon.value,
            "order_idx": section.order_idx.value,
        }

        if section.id is None:
            stmt = pg_insert(section_table).values(**values)

        else:
            stmt = (
                pg_insert(section_table)
                .values(id=section.id.value, **values)
                .on_conflict_do_update(
                    index_elements=["id"],
                    set_=values,
                )
            )

        await self._session.execute(stmt)

    async def get(self, id: Id) -> Section:
        stmt = (
            select(section_table).where(section_table.c.id == id.value)
        )
        row = await self._session.execute(stmt)

        section = row.mappings().first()

        if not section:
            raise NotFoundError

        return map_section_to_domain(section)
