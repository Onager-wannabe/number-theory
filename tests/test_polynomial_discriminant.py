"""Tests for exact polynomial discriminants."""

from fractions import Fraction

import pytest

from number_theory import polynomial_discriminant


@pytest.mark.parametrize(
    ("coefficients", "expected"),
    [
        ((-1, 1), Fraction(1)),
        ((-1, 0, 1), Fraction(4)),
        ((1, 0, 1), Fraction(-4)),
        ((1, -3, 3, -1), Fraction(0)),
        ((1, 0, -2, 1), Fraction(5)),
        ((Fraction(1, 3), Fraction(2, 5), 1), Fraction(-88, 75)),
    ],
)
def test_polynomial_discriminant_known_values(coefficients, expected):
    assert polynomial_discriminant(coefficients) == expected


def test_zero_polynomial_discriminant_is_zero():
    assert polynomial_discriminant(()) == 0
    assert polynomial_discriminant((0, 0, 0)) == 0


def test_nonzero_constant_discriminant_is_one():
    assert polynomial_discriminant((5,)) == 1
    assert polynomial_discriminant((Fraction(-7, 3), 0, 0)) == 1


def test_trailing_zero_coefficients_are_ignored():
    assert polynomial_discriminant((-1, 0, 1, 0, 0)) == 4


def test_discriminant_scaling_property():
    polynomial = (2, -3, 1, 1)
    scale = Fraction(3, 5)
    degree = 3

    assert polynomial_discriminant(
        tuple(scale * coefficient for coefficient in polynomial)
    ) == scale ** (2 * degree - 2) * polynomial_discriminant(polynomial)


@pytest.mark.parametrize(
    "coefficients",
    [
        [1, 2, 3],
        (True, 1),
        (1, 2.5),
        ("1", 2),
    ],
)
def test_invalid_coefficients_are_rejected(coefficients):
    with pytest.raises(TypeError):
        polynomial_discriminant(coefficients)
