from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.postgres.services import SectionOrderService
from src.domain.values import Id, OrderIdx
from src.infrastructure.postgres.services._order import _ImplBaseOrderService
from src.infrastructure.postgres.tables import section_table


class ImplSectionOrderService(_ImplBaseOrderService, SectionOrderService):
    table = section_table

    def __init__(self, session: AsyncSession):
        self.session = session

    async def bulk_update_order(self, *, orders: list[tuple[Id, OrderIdx]]) -> None:
        await super()._bulk_update_order(
            session=self.session,
            orders=orders
        )
