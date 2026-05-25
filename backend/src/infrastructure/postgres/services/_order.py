from sqlalchemy import bindparam, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.schema import Table

from src.application.interfaces.postgres.services import BaseOrderService
from src.domain.values import Id, OrderIdx


class _ImplBaseOrderService(BaseOrderService):
    table: Table

    async def _bulk_update_order(
            self,
            *,
            session: AsyncSession,
            orders: list[tuple[Id, OrderIdx]]
    ):
        await session.execute(
            update(self.table)
            .where(self.table.c.id == bindparam("b_id")),
            [
                {
                    "b_id": order[0].value,
                    "order_idx": order[1].value,
                }
                for order in orders
            ]
        )
