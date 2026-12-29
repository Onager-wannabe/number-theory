"""Tests for exact polynomial arithmetic over the rationals."""

from fractions import Fraction

import pytest

from number_theory.arithmetic.polynomial_arithmetic import (
    _polynomial_extended_gcd,
)


@pytest.mark.parametrize(
    ("a", "b", "expected_gcd"),
    [
        ([0], [0], [0]),
        ([1, 0, 1], [1, 1], [1]),
        ([1, 2, 1], [1, 1], [1, 1]),
        ([2, 4], [4, 8], [Fraction(1, 2), 1]),
        ([3], [2], [1]),
        ([0], [1, 2], [Fraction(1, 2), 1]),
        ([1, 2], [0], [Fraction(1, 2), 1]),
    ],
)
def test_polynomial_extended_gcd_bezout_identity(a, b, expected_gcd):
    a = [Fraction(coefficient) for coefficient in a]
    b = [Fraction(coefficient) for coefficient in b]
    expected_gcd = [Fraction(coefficient) for coefficient in expected_gcd]

    gcd_poly, s, t = _polynomial_extended_gcd(a, b)

    def multiply(first, second):
        result = [Fraction(0)] * (len(first) + len(second) - 1)
        for i, x in enumerate(first):
            for j, y in enumerate(second):
                result[i + j] += x * y
        while len(result) > 1 and result[-1] == 0:
            result.pop()
        return result

    def add(first, second):
        result = [
            (first[i] if i < len(first) else Fraction(0))
            + (second[i] if i < len(second) else Fraction(0))
            for i in range(max(len(first), len(second)))
        ]
        while len(result) > 1 and result[-1] == 0:
            result.pop()
        return result

    assert gcd_poly == expected_gcd
    assert add(multiply(s, a), multiply(t, b)) == gcd_poly

    if gcd_poly != [Fraction(0)]:
        assert gcd_poly[-1] == 1
