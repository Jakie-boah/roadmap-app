from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.postgres.services import GroupOrderService
from src.domain.values import Id, OrderIdx
from src.infrastructure.postgres.services._order import _ImplBaseOrderService
from src.infrastructure.postgres.tables import group_table


class ImplGroupOrderService(_ImplBaseOrderService, GroupOrderService):
    table = group_table

    def __init__(self, session: AsyncSession):
        self.session = session

    async def bulk_update_order(self, *, orders: list[tuple[Id, OrderIdx]]) -> None:
        await super()._bulk_update_order(
            session=self.session,
            orders=orders
        )
