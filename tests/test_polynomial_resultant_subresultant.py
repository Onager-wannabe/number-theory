"""Tests for the subresultant polynomial resultant implementation."""

import random
from fractions import Fraction

import pytest
from sympy import Poly, symbols

from number_theory.arithmetic.polynomial_invariants import (
    _polynomial_resultant_determinant,
    _polynomial_resultant_subresultant,
    polynomial_resultant,
)

x = symbols("x")


def _sympy_resultant(first, second):
    f = Poly(
        sum(value * x**i for i, value in enumerate(first)),
        x,
        domain="QQ",
    )
    g = Poly(
        sum(value * x**i for i, value in enumerate(second)),
        x,
        domain="QQ",
    )
    return Fraction(f.resultant(g))


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ((1, 2), (3, 4)),
        ((3, 2, 1), (1, -1, 1)),
        ((-1, 0, 0, 1), (-1, 0, 1)),
        ((Fraction(1, 2), Fraction(1, 3)), (Fraction(2, 5), 1)),
        ((Fraction(-2, 3), 0, Fraction(5, 7)), (Fraction(3, 4), 2)),
        ((5,), (1, 2, 3)),
        ((1, 2, 3), (7,)),
        ((5,), (3,)),
        ((1, 2, 1), (1, 2, 1)),
        ((0,), (1, 2)),
        ((1, 2), (0,)),
        ((0,), (0,)),
    ],
)
def test_subresultant_resultant_matches_sympy_and_public_api(first, second):
    actual = _polynomial_resultant_subresultant(first, second)
    assert actual == _sympy_resultant(first, second)
    assert actual == polynomial_resultant(first, second)


def test_subresultant_resultant_random_integer_and_rational_inputs():
    rng = random.Random(20261227)

    for _ in range(250):
        degree_f = rng.randint(1, 7)
        degree_g = rng.randint(1, 7)

        first = [
            Fraction(rng.randint(-8, 8), rng.randint(1, 7)) for _ in range(degree_f)
        ]
        second = [
            Fraction(rng.randint(-8, 8), rng.randint(1, 7)) for _ in range(degree_g)
        ]
        first.append(Fraction(rng.choice([-5, -3, -2, -1, 1, 2, 3, 5])))
        second.append(Fraction(rng.choice([-5, -3, -2, -1, 1, 2, 3, 5])))

        if rng.randrange(5) == 0:
            common = [rng.randint(-3, 3), rng.choice([-2, -1, 1, 2])]
            first_product = [Fraction(0)] * (len(first) + 1)
            second_product = [Fraction(0)] * (len(second) + 1)
            for i, a in enumerate(first):
                for j, b in enumerate(common):
                    first_product[i + j] += a * b
            for i, a in enumerate(second):
                for j, b in enumerate(common):
                    second_product[i + j] += a * b
            first, second = first_product, second_product

        actual = _polynomial_resultant_subresultant(tuple(first), tuple(second))
        expected = _polynomial_resultant_determinant(tuple(first), tuple(second))
        assert actual == expected


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ((2, -3), (1, 0, 0, -2), Fraction(-11)),
        ((1, Fraction(-3, 2)), (Fraction(1, 3), Fraction(2, 5), 1), Fraction(47, 20)),
        ((1, 0, 0, -2), (2, -3), Fraction(11)),
        ((1, 0, 1), (2, 1, 2, 1), Fraction(0)),
    ],
)
def test_subresultant_resultant_independent_sign_and_factor_cases(
    first, second, expected
):
    assert _polynomial_resultant_subresultant(first, second) == expected
    assert polynomial_resultant(first, second) == expected


def test_subresultant_resultant_negative_leading_coefficients():
    first = (Fraction(2, 3), Fraction(-5, 2), Fraction(-3, 4))
    second = (Fraction(-1, 5), Fraction(7, 3), Fraction(-2, 7))

    actual = _polynomial_resultant_subresultant(first, second)

    assert actual == polynomial_resultant(first, second)


def test_subresultant_resultant_common_quadratic_factor():
    first = (1, 0, 1)
    second = (2, 1, 2, 1)

    assert _polynomial_resultant_subresultant(first, second) == 0
    assert polynomial_resultant(first, second) == 0
