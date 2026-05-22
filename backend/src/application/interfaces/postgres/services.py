from abc import ABC, abstractmethod
from src.domain.values import Id, OrderIdx


class OrderService(ABC):
    @abstractmethod
    async def bulk_update_order(self, *, orders: list[tuple[Id, OrderIdx]]) -> None:
        ...


class SectionOrderService(OrderService, ABC):
    ...


class GroupOrderService(OrderService, ABC):
    ...
