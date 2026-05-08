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
        self._id = id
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
