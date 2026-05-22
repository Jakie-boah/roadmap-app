import structlog

from src.application.dto.group import GroupDTO
from src.application.interfaces.postgres.uow import UnitOfWork
from src.domain.entities.group import Group
from src.domain.mapper import map_from_dto_to_group


class CreateGroupUseCase:
    def __init__(
            self,
            logger: structlog.BoundLogger,
            uow: UnitOfWork,
    ):
        self.logger = logger
        self.uow = uow

    async def __call__(self, payload: GroupDTO) -> Group:
        group: Group = map_from_dto_to_group(payload)

        await self.uow.group.save(group)
        await self.uow.commit()

        return group

