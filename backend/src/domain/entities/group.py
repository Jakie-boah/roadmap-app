from src.domain.values import Id, OrderIdx, Title


class Group:
    def __init__(
            self,
            *,
            section_id: Id,
            title: Title,
            order_idx: OrderIdx,
            id: Id = None,
    ):
        self._id = id or Id.default()
        self._section_id = section_id
        self._title = title
        self._order_idx = order_idx

    @property
    def id(self) -> Id:
        return self._id

    @property
    def section_id(self) -> Id:
        return self._section_id

    @property
    def title(self) -> Title:
        return self._title

    @property
    def order_idx(self) -> OrderIdx:
        return self._order_idx

    def __repr__(self) -> str:
        return (
            f"Group("
            f"id={self._id.value}, "
            f"title={self._title.value!r}, "
            f"section_id={self.section_id.value}, "
            f"order_idx={self._order_idx.value}"
            f")"
        )
