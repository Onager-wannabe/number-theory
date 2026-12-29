"""Tests for exact integer polynomial pseudo-division."""

from fractions import Fraction

import pytest

from number_theory.arithmetic.polynomial_arithmetic import (
    _polynomial_pseudo_remainder,
)


def _trim(values: list[Fraction]) -> list[Fraction]:
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return values or [Fraction(0)]


def _rational_remainder(
    dividend: list[int],
    divisor: list[int],
) -> list[Fraction]:
    remainder = [Fraction(value) for value in dividend]
    denominator = [Fraction(value) for value in divisor]
    remainder = _trim(remainder)
    denominator = _trim(denominator)

    while remainder != [Fraction(0)] and len(remainder) >= len(denominator):
        shift = len(remainder) - len(denominator)
        factor = remainder[-1] / denominator[-1]

        for index, coefficient in enumerate(denominator):
            remainder[shift + index] -= factor * coefficient

        remainder = _trim(remainder)

    return remainder


@pytest.mark.parametrize(
    ("dividend", "divisor", "expected"),
    [
        ([1, 2, 1], [1, 1], [0]),
        ([1, 0, 1], [1, 1], [2]),
        ([2, 3, 1], [1, 1], [0]),
        ([1, 2, 3, 4], [1, 1], [-2]),
        ([1, 0, 0, 0, 1], [1, 0, 1], [2]),
        ([1, 2, 3], [-1, 1], [6]),
        ([1, 2], [0, 0, 1], [1, 2]),
        ([0], [1, 2], [0]),
    ],
)
def test_pseudo_remainder_examples(dividend, divisor, expected):
    assert _polynomial_pseudo_remainder(dividend, divisor) == expected


@pytest.mark.parametrize(
    ("dividend", "divisor"),
    [
        ([1, 2, 3], [1, 1]),
        ([1, 0, 0, 0, 1], [1, 0, 1]),
        ([2, -3, 1, 4, -2], [-2, 1, 3]),
        ([1, 2, 3, 4, 5, 6], [3, -2, 1]),
        ([1, 2], [0, 0, 1]),
        ([0], [1, -2, 3]),
    ],
)
def test_pseudo_remainder_matches_rational_remainder_identity(
    dividend,
    divisor,
):
    actual = _polynomial_pseudo_remainder(dividend, divisor)
    rational_remainder = _rational_remainder(dividend, divisor)

    trimmed_dividend = dividend.copy()
    trimmed_divisor = divisor.copy()
    while len(trimmed_dividend) > 1 and trimmed_dividend[-1] == 0:
        trimmed_dividend.pop()
    while len(trimmed_divisor) > 1 and trimmed_divisor[-1] == 0:
        trimmed_divisor.pop()

    degree_difference = len(trimmed_dividend) - len(trimmed_divisor)
    if degree_difference < 0:
        expected = [Fraction(value) for value in trimmed_dividend]
    else:
        scale = Fraction(trimmed_divisor[-1]) ** (degree_difference + 1)
        expected = [scale * value for value in rational_remainder]

    assert actual == [int(value) for value in expected]


def test_pseudo_remainder_rejects_zero_divisor():
    with pytest.raises(ZeroDivisionError, match="Polynomial division by zero"):
        _polynomial_pseudo_remainder([1, 2, 3], [0])


def test_pseudo_remainder_trims_trailing_zero_coefficients():
    assert _polynomial_pseudo_remainder([1, 2, 3, 0, 0], [1, 1, 0]) == [2]
