from src.domain.values import Title, Icon, OrderIdx, Id

import pytest

from dataclasses import dataclass


@dataclass(slots=True)
class Case:
    will_pass: bool
    value: str | int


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
