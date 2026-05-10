from dataclasses import dataclass

from src.domain.values.base import BaseValueObject
from src.domain.errors import IdValidationError, OrderIdxValidationError

MIN_FLOOR = 0
FIRST_IDX = 1


@dataclass(frozen=True, slots=True)
class Id(BaseValueObject):
    value: int

    def validate(self):
        if not isinstance(self.value, int):
            raise IdValidationError(field="id", message="Value must be an integer")

        if not self.value > MIN_FLOOR:
            raise IdValidationError(field="id", message=f"Value must be greater than {MIN_FLOOR}")


@dataclass(frozen=True, slots=True)
class OrderIdx(BaseValueObject):
    value: int

    def validate(self):
        if not isinstance(self.value, int):
            raise OrderIdxValidationError(field="order_idx", message="Value must be an integer")

        if self.value < FIRST_IDX:
            raise OrderIdxValidationError(field="order_idx", message=f"Value can't be lesser than {FIRST_IDX}")

    @classmethod
    def first(cls):
        return cls(value=FIRST_IDX)
