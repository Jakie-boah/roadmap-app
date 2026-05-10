from typing import Protocol

from src.application.interfaces.postgres.repository import Repository
from src.domain.entities.section import Section


class UnitOfWork(Protocol):
    section: Repository[Section]

    async def commit(self): ...

    async def rollback(self): ...
