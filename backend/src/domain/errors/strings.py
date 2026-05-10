from dataclasses import dataclass

from src.domain.errors.base import ValidationError


@dataclass
class IconValidationError(ValidationError):
    pass


@dataclass
class TitleValidationError(ValidationError):
    pass


@dataclass
class TextValidationError(ValidationError):
    pass
