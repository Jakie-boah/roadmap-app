from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.postgres.uow import UnitOfWork
from src.infrastructure.postgres.repositories import SectionPostgresRepository, GroupPostgresRepository


class ImplUnitOfWork(UnitOfWork):
    def __init__(self, session: AsyncSession):
        self._session = session
        self.section = SectionPostgresRepository(session)
        self.group = GroupPostgresRepository(session)

    async def commit(self) -> None:
        try:
            await self._session.commit()

        except SQLAlchemyError:
            await self.rollback()
            raise

    async def rollback(self) -> None:
        await self._session.rollback()
