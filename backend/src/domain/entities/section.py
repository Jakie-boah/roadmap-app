from src.application.dto.section import SectionDTO
from src.domain.values import Icon, Id, OrderIdx, Title


class Section:
    def __init__(
            self, *,
            icon: Icon,
            title: Title,
            order_idx: OrderIdx,
            id: Id = None
    ):
        self._id = id
        self._icon = icon
        self._title = title
        self._order_idx = order_idx

    @property
    def id(self) -> Id | None:
        return self._id

    @property
    def icon(self) -> Icon:
        return self._icon

    @property
    def title(self) -> Title:
        return self._title

    @property
    def order_idx(self) -> OrderIdx:
        return self._order_idx

    def to_dto(self) -> SectionDTO:
        return SectionDTO(
            id=self._id.value if self._id else None,
            title=self._title.value,
            icon=self._icon.value,
            order_idx=self._order_idx.value
        )

    def __repr__(self) -> str:
        return (
            f"Section("
            f"id={self._id.value if self._id else None}, "
            f"title={self._title.value!r}, "
            f"icon={self._icon.value!r}, "
            f"order_idx={self._order_idx.value}"
            f")"
        )
