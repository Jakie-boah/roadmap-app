from abc import ABC, abstractmethod
from typing import TypeVar

from src.domain.values import Id


D = TypeVar("D")


class Repository[D](ABC):

    @abstractmethod
    async def save(self, domain: D): ...

    @abstractmethod
    async def get(self, id: Id) -> D: ...
