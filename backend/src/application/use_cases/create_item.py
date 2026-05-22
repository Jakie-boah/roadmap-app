import structlog

from src.application.dto.item import ItemDTO
from src.application.interfaces.postgres.uow import UnitOfWork
from src.domain.entities.item import Item
from src.domain.mapper import map_from_dto_to_item


class CreateItemUseCase:
    def __init__(
            self,
            logger: structlog.BoundLogger,
            uow: UnitOfWork,
    ):
        self.logger = logger
        self.uow = uow

    async def __call__(self, payload: ItemDTO) -> Item:
        item: Item = map_from_dto_to_item(payload)

        await self.uow.item.save(item)
        await self.uow.commit()

        return item
