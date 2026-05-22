from sqlalchemy import bindparam, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.postgres.services import SectionOrderService
from src.domain.values import Id, OrderIdx
from src.infrastructure.postgres.tables import section_table


class ImplSectionOrderService(SectionOrderService):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def bulk_update_order(self, *, orders: list[tuple[Id, OrderIdx]]) -> None:
        await self.session.execute(
            update(section_table)
            .where(section_table.c.id == bindparam("b_id")),
            [
                {
                    "b_id": order[0].value,
                    "order_idx": order[1].value,
                }
                for order in orders
            ]
        )
