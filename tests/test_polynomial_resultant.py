from fractions import Fraction

import pytest
from sympy import Poly, Rational, symbols
from sympy.polys.polytools import resultant as sympy_resultant

from number_theory.arithmetic.polynomial_invariants import polynomial_resultant

x = symbols("x")


def _sympy_polynomial(coefficients):
    return Poly(
        sum(
            Rational(value.numerator, value.denominator) * x**degree
            if isinstance(value, Fraction)
            else Rational(value) * x**degree
            for degree, value in enumerate(coefficients)
        ),
        x,
    )


@pytest.mark.parametrize(
    ("f", "g", "expected"),
    [
        ((1, 1), (2, 1), Fraction(1)),
        ((-1, 1), (-2, 1), Fraction(-1)),
        ((1, 0, 1), (1, 1), Fraction(2)),
        ((1, 0, 1), (1, 0, 1), Fraction(0)),
        ((1, 1), (1, 1), Fraction(0)),
        ((2,), (3, 1), Fraction(2)),
        ((2, 1), (3,), Fraction(3)),
        ((Fraction(1, 2), Fraction(1, 3)), (Fraction(2, 5), 1), Fraction(-11, 30)),
        ((0,), (1, 1), Fraction(0)),
        ((1, 1), (0,), Fraction(0)),
    ],
)
def test_polynomial_resultant(f, g, expected):
    assert polynomial_resultant(f, g) == expected


@pytest.mark.parametrize(
    ("f", "g"),
    [
        ((1, 2, 3), (4, 5)),
        ((Fraction(1, 2), 0, 1), (Fraction(2, 3), -1, 2)),
        ((-3, 0, 1), (2, -1, 0, 1)),
        ((1, 0, 0, 1), (2, 3, 0, 1)),
    ],
)
def test_polynomial_resultant_matches_sympy(f, g):
    expected = sympy_resultant(
        _sympy_polynomial(f),
        _sympy_polynomial(g),
    )
    assert polynomial_resultant(f, g) == Fraction(int(expected.p), int(expected.q))


def test_polynomial_resultant_is_symmetric_up_to_degree_sign():
    f = (1, 2, 1)
    g = (3, 1, 1, 1)

    assert polynomial_resultant(f, g) == polynomial_resultant(g, f)


@pytest.mark.parametrize(
    ("f", "g"),
    [
        ([1, 2], (1, 1)),
        ((1.5, 2), (1, 1)),
        ((True, 2), (1, 1)),
        ((1, 2), [1, 1]),
    ],
)
def test_polynomial_resultant_rejects_invalid_coefficients(f, g):
    with pytest.raises(TypeError):
        polynomial_resultant(f, g)


def test_polynomial_resultant_accepts_empty_tuple_as_zero():
    assert polynomial_resultant((), (1, 1)) == Fraction(0)
    assert polynomial_resultant((1, 1), ()) == Fraction(0)


def test_polynomial_resultant_changes_sign_for_odd_degree_product():
    f = (2, 1)
    g = (1, 0, 0, 1)

    assert polynomial_resultant(f, g) == -polynomial_resultant(g, f)


def test_polynomial_resultant_of_two_constants():
    assert polynomial_resultant((2,), (3,)) == Fraction(1)


def test_polynomial_resultant_ignores_trailing_zero_coefficients():
    assert polynomial_resultant((1, 1, 0), (2, 1, 0)) == polynomial_resultant(
        (1, 1), (2, 1)
    )
