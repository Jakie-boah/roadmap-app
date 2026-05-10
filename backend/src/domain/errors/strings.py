from src.domain.errors.base import ValidationError

from dataclasses import dataclass


@dataclass
class IconValidationError(ValidationError):
    pass


@dataclass
class TitleValidationError(ValidationError):
    pass


@dataclass
class TextValidationError(ValidationError):
    pass
