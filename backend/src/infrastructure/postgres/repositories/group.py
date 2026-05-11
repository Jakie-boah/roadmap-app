from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.postgres.repository import Repository
from src.domain.entities.group import Group
from src.domain.mapper import map_group_to_domain
from src.domain.values import Id
from src.infrastructure.postgres.exceptions import NotFoundError
from src.infrastructure.postgres.tables import group_table


class GroupPostgresRepository(Repository[Group]):
    def __init__(self, session: AsyncSession):
        self._session = session

    async def save(self, group: Group) -> None:
        values = {
            "id": group.id.value,
            "title": group.title.value,
            "section_id": group.section_id.value,
            "order_idx": group.order_idx.value,
        }
        stmt = (
            pg_insert(group_table)
            .values(values)
            .on_conflict_do_update(
                index_elements=["id"],
                set_=values,
            )
        )
        await self._session.execute(stmt)

    async def get(self, id: Id) -> Group:
        stmt = select(group_table).where(group_table.c.id == id.value)
        row = await self._session.execute(stmt)

        group = row.mappings().first()

        if not group:
            raise NotFoundError

        return map_group_to_domain(group)
