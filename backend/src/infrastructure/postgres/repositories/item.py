from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.postgres.repository import Repository
from src.domain.entities.item import Item
from src.domain.mapper import map_item_to_domain
from src.domain.values import Id
from src.infrastructure.postgres.exceptions import NotFoundError
from src.infrastructure.postgres.tables import BadgeDB, item_table


class ItemPostgresRepository(Repository[Item]):
    def __init__(self, session: AsyncSession):
        self._session = session

    async def save(self, item: Item) -> None:
        values = {
            "id": item.id.value,
            "text": item.text.value,
            "group_id": item.group_id.value,
            "order_idx": item.order_idx.value,
            "badge": BadgeDB(item.badge.value),
            "is_checked": item.is_checked.value,
        }
        stmt = (
            pg_insert(item_table)
            .values(values)
            .on_conflict_do_update(
                index_elements=["id"],
                set_=values,
            )
        )
        await self._session.execute(stmt)

    async def get(self, id: Id) -> Item:
        stmt = select(item_table).where(item_table.c.id == id.value)
        row = await self._session.execute(stmt)

        item = row.mappings().first()

        if not item:
            raise NotFoundError

        return map_item_to_domain(item)

