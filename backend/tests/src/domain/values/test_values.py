from src.domain.values import Title, Icon, OrderIdx, Id, Text, IsChecked

import pytest

from dataclasses import dataclass


@dataclass(slots=True)
class Case:
    will_pass: bool
    value: str | int | bool


@pytest.mark.parametrize(
    "case",
    (
            Case(
                will_pass=True,
                value="some easy title"
            ),
            Case(
                will_pass=False,
                value=""
            ),
            Case(
                will_pass=False,
                value="test" * 100
            ),

    )
)
def test_title(case):
    if case.will_pass:
        assert Title(case.value)
    else:
        with pytest.raises(ValueError):
            Title(case.value)


@pytest.mark.parametrize(
    "case",
    (
            Case(
                will_pass=False,
                value=""
            ),
            Case(
                will_pass=False,
                value="test" * 10,
            ),
            Case(
                will_pass=True,
                value="🐍",
            ),
            Case(
                will_pass=True,
                value="icon",
            ),

    )
)
def test_icon(case):
    if case.will_pass:
        assert Icon(case.value)
    else:
        with pytest.raises(ValueError):
            Icon(case.value)


@pytest.mark.parametrize(

    "case",
    (
            Case(
                will_pass=False,
                value=""
            ),
            Case(
                will_pass=False,
                value=0
            ),
            Case(
                will_pass=True,
                value=1
            ),

    )
)
def test_order_idx(case):
    if case.will_pass:
        assert OrderIdx(case.value)
    else:
        with pytest.raises(ValueError):
            OrderIdx(case.value)


def test_order_idx_classmethod():
    assert OrderIdx.first()


@pytest.mark.parametrize(
    "case",
    (
            Case(
                will_pass=False,
                value=""
            ),
            Case(
                will_pass=False,
                value=0
            ),
            Case(
                will_pass=True,
                value=1
            ),

    )
)
def test_pk(case):
    if case.will_pass:
        assert Id(case.value)
    else:
        with pytest.raises(ValueError):
            Id(case.value)


@pytest.mark.parametrize(
    "case",
    (
            Case(
                will_pass=False,
                value=""
            ),
            Case(
                will_pass=True,
                value="text"
            ),
            Case(
                will_pass=False,
                value="text" * 255
            ),

    )
)
def test_text(case):
    if case.will_pass:
        assert Text(case.value)
    else:
        with pytest.raises(ValueError):
            Text(case.value)


@pytest.mark.parametrize(
    "case",
    (
            Case(will_pass=False, value="some easy title"),
            Case(will_pass=True, value=True),
    )
)
def test_is_checked(case):
    if case.will_pass:
        assert IsChecked(case.value)
    else:
        with pytest.raises(ValueError):
            IsChecked(case.value)


