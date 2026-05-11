import structlog

from src.application.interfaces.postgres.uow import UnitOfWork
from src.domain.entities.section import Section
from src.domain.mapper import map_from_dto_to_section
from src.application.dto.section import SectionDTO


class CreateSectionUseCase:
    def __init__(
        self,
        logger: structlog.BoundLogger,
        uow: UnitOfWork,
    ):
        self.logger = logger
        self.uow = uow

    async def __call__(self, payload: SectionDTO) -> Section:
        section: Section = map_from_dto_to_section(payload)

        await self.uow.section.save(section)
        await self.uow.commit()

        return section
