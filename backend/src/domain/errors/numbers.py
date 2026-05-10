from src.domain.errors.base import ValidationError

from dataclasses import dataclass


@dataclass
class IdValidationError(ValidationError):
    pass


@dataclass
class OrderIdxValidationError(ValidationError):
    pass
