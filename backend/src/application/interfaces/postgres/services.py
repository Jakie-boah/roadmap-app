from abc import ABC, abstractmethod

from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.values import Id, OrderIdx


class BaseOrderService(ABC):
    @abstractmethod
    async def _bulk_update_order(self, *, session: AsyncSession,  orders: list[tuple[Id, OrderIdx]]):
        ...


class OrderService(ABC):
    @abstractmethod
    async def bulk_update_order(self, *, orders: list[tuple[Id, OrderIdx]]) -> None:
        ...


class SectionOrderService(OrderService, ABC):
    ...


class GroupOrderService(OrderService, ABC):
    ...
