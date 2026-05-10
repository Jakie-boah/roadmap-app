from dataclasses import dataclass

from src.domain.values.base import BaseValueObject

from src.domain.errors import IconValidationError, TitleValidationError, TextValidationError

ICON_LEN = 5
TITLE_LEN = 50
TEXT_LEN = 255


@dataclass(slots=True, frozen=True)
class Icon(BaseValueObject):
    value: str

    def validate(self):
        if not self.value.strip():
            raise IconValidationError(
                field="icon",
                message="Cannot be empty"
            )

        if len(self.value) > ICON_LEN:
            raise IconValidationError(field="icon", message=f"Icon len can be no longer than {ICON_LEN} characters")


@dataclass(slots=True, frozen=True)
class Title(BaseValueObject):
    value: str

    def validate(self):
        if not self.value.strip():
            raise TitleValidationError(field="title", message="Cannot be empty")

        if len(self.value) > TITLE_LEN:
            raise TitleValidationError(field="title", message=f"Title len can be no longer than {TITLE_LEN} characters")


@dataclass(slots=True, frozen=True)
class Text(BaseValueObject):
    value: str

    def validate(self):
        if not self.value.strip():
            raise TextValidationError(field="text", message="Cannot be empty")

        if len(self.value) > TEXT_LEN:
            raise TextValidationError(field="text", message=f"Text len can be no longer than {TEXT_LEN} characters")
