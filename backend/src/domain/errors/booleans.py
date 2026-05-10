from src.domain.errors.base import ValidationError

from dataclasses import dataclass


@dataclass
class IsCheckedValidationError(ValidationError):
    pass
