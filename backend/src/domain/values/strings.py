from dataclasses import dataclass

from src.domain.values.base import BaseValueObject


ICON_LEN = 5
TITLE_LEN = 50
TEXT_LEN = 255


@dataclass(slots=True, frozen=True)
class Icon(BaseValueObject):
    value: str

    def validate(self):
        if not self.value.strip():
            raise ValueError("Cannot be empty")

        if len(self.value) > ICON_LEN:
            raise ValueError(f"Icon len can be no longer than {ICON_LEN} characters")


@dataclass(slots=True, frozen=True)
class Title(BaseValueObject):
    value: str

    def validate(self):
        if not self.value.strip():
            raise ValueError("Cannot be empty")

        if len(self.value) > TITLE_LEN:
            raise ValueError(f"Title len can be no longer than {TITLE_LEN} characters")


@dataclass(slots=True, frozen=True)
class Text(BaseValueObject):
    value: str

    def validate(self):
        if not self.value.strip():
            raise ValueError("Cannot be empty")

        if len(self.value) > TEXT_LEN:
            raise ValueError(f"Text len can be no longer than {TEXT_LEN} characters")
