import structlog

from src.application.interfaces.postgres.services import SectionOrderService
from src.application.interfaces.postgres.uow import UnitOfWork
from src.domain.values import Id, OrderIdx
from src.application.dto.section import ChangeSectionsOrderDTO
from src.domain.mapper import map_section_order_payload


class ChangeSectionOrderUseCase:
    def __init__(self, logger: structlog.BoundLogger, uow: UnitOfWork, section_service: SectionOrderService) -> None:
        self.uow = uow
        self.logger = logger
        self.section_service = section_service

    async def __call__(self, payload: ChangeSectionsOrderDTO):
        orders: list[tuple[Id, OrderIdx]] = map_section_order_payload(payload.new_order)

        await self.section_service.bulk_update_order(orders=orders)
        await self.uow.commit()
