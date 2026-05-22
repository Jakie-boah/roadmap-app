from typing import Protocol

from src.application.interfaces.postgres.repository import Repository
from src.domain.entities.group import Group
from src.domain.entities.item import Item
from src.domain.entities.section import Section


class UnitOfWork(Protocol):
    section: Repository[Section]
    group: Repository[Group]
    item: Repository[Item]

    async def commit(self): ...

    async def rollback(self): ...
