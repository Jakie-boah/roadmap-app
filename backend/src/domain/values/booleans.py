from dataclasses import dataclass

from src.domain.errors import IsCheckedValidationError
from src.domain.values.base import BaseValueObject


@dataclass(frozen=True, slots=True)
class IsChecked(BaseValueObject):
    value: bool

    def validate(self):
        if not isinstance(self.value, bool):
            raise IsCheckedValidationError(field="is_checked", message="value must be a boolean")
