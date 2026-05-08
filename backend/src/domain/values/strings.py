from dataclasses import dataclass

from src.domain.values.base import BaseValueObject


ICON_LEN = 5
TITLE_LEN = 50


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
