from src.domain.values import Badge, Id, IsChecked, OrderIdx, Text


class Item:
    def __init__(
        self,
        *,
        group_id: Id,
        text: Text,
        badge: Badge,
        order_idx: OrderIdx,
        is_checked: IsChecked,
        id: Id = None,
    ):
        self._id = id or Id.default()
        self._group_id = group_id
        self._text = text
        self._badge = badge
        self._order_idx = order_idx
        self._is_checked = is_checked

    @property
    def id(self) -> Id:
        return self._id

    @property
    def group_id(self) -> Id:
        return self._group_id

    @property
    def text(self) -> Text:
        return self._text

    @property
    def badge(self) -> Badge:
        return self._badge

    @property
    def order_idx(self) -> OrderIdx:
        return self._order_idx

    @property
    def is_checked(self) -> IsChecked:
        return self._is_checked


    def __repr__(self) -> str:
        return (
            f"Group("
            f"id={self._id.value}, "
            f"text={self._text.value}, "
            f"group_id={self.group_id.value}, "
            f"badge={self.badge.value}, "
            f"is_checked={self.is_checked.value}, "
            f"order_idx={self._order_idx.value}"
            f")"
        )
