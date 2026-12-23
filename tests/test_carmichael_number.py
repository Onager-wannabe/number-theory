"""Tests for Carmichael number detection."""

import pytest

from number_theory.arithmetic.carmichael_number import is_carmichael_number


@pytest.mark.parametrize(
    "n",
    [561, 1105, 1729, 2465, 2821, 6601],
)
def test_known_carmichael_numbers(n: int) -> None:
    assert is_carmichael_number(n)


@pytest.mark.parametrize(
    "n",
    [
        -100,
        -1,
        0,
        1,
        2,
        3,
        5,
        7,
        15,
        21,
        25,
        341,
        4,
        8,
        9,
        16,
        27,
        100,
    ],
)
def test_non_carmichael_numbers(n: int) -> None:
    assert not is_carmichael_number(n)


@pytest.mark.parametrize("n", [True, False, 1.5, "561", None])
def test_carmichael_number_rejects_non_integers(n: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        is_carmichael_number(n)
