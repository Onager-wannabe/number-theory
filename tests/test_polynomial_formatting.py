"""Tests for exact polynomial formatting."""

from fractions import Fraction

import pytest

from number_theory import format_polynomial


@pytest.mark.parametrize(
    ("coefficients", "expected"),
    [
        ((-2, 0, 1), "x^2 - 2"),
        ((0, -1, 0, 1), "x^3 - x"),
        ((Fraction(1, 2), Fraction(-3, 2), 1), "x^2 - 3/2*x + 1/2"),
        ((0, 1), "x"),
        ((0, -1), "-x"),
        ((5,), "5"),
        ((0, 0, 0), "0"),
        ((), "0"),
    ],
)
def test_format_polynomial(coefficients, expected):
    assert format_polynomial(coefficients) == expected


def test_format_polynomial_supports_custom_variable():
    assert format_polynomial((1, 0, -1), variable="t") == "-t^2 + 1"


def test_format_polynomial_is_exported_from_arithmetic():
    from number_theory.arithmetic import format_polynomial as arithmetic_format

    assert arithmetic_format((-2, 0, 1)) == "x^2 - 2"


@pytest.mark.parametrize("coefficients", [[1, 2], [1.5], (True,)])
def test_format_polynomial_rejects_invalid_coefficients(coefficients):
    with pytest.raises(TypeError):
        format_polynomial(coefficients)


def test_format_polynomial_rejects_invalid_variable():
    with pytest.raises(ValueError):
        format_polynomial((1, 1), variable="")
    with pytest.raises(ValueError):
        format_polynomial((1, 1), variable="x y")
    with pytest.raises(TypeError):
        format_polynomial((1, 1), variable=1)
