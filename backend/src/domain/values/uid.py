from dataclasses import dataclass
from uuid import UUID, uuid4

from src.domain.errors import IdValidationError
from src.domain.values.base import BaseValueObject


@dataclass(frozen=True, slots=True)
class Id(BaseValueObject):
    value: UUID

    def validate(self):
        if not isinstance(self.value, UUID):
            raise IdValidationError(field="id", message="Value must be UUID")

    @classmethod
    def default(cls) -> "Id":
        return Id(uuid4())
