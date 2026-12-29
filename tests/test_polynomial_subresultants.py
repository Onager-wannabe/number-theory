"""Tests for integer polynomial subresultant PRS."""

import pytest
from sympy import Poly, symbols

from number_theory.arithmetic.polynomial_arithmetic import (
    _polynomial_subresultants,
)

x = symbols("x")


def _sympy_sequences(first, second):
    f = Poly(sum(value * x**i for i, value in enumerate(first)), x, domain="ZZ")
    g = Poly(sum(value * x**i for i, value in enumerate(second)), x, domain="ZZ")
    return f, g


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ([3, 2, 1], [1, -1, 1]),
        ([-1, -1, 0, 0, 0, -1], [2, 0, -1, -1]),
        ([-1, 0, 0, 1], [-1, 0, 1]),
        ([1, 2], [1, 1]),
        ([1, 2, 3, 4, 5], [2, -1, 3]),
    ],
)
def test_subresultants_match_sympy(first, second):
    f, g = _sympy_sequences(first, second)
    expected_r, expected_s = __import__(
        "sympy.polys.euclidtools",
        fromlist=["dup_inner_subresultants"],
    ).dup_inner_subresultants(f.rep.to_list(), g.rep.to_list(), f.domain)

    actual_r, actual_s = _polynomial_subresultants(first, second)

    expected_r = [
        [int(coefficient) for coefficient in reversed(polynomial)]
        for polynomial in expected_r
    ]
    expected_s = [int(value) for value in expected_s]

    assert actual_r == expected_r
    assert actual_s == expected_s


def test_subresultants_handle_reversed_degree_order():
    first = [1, 2]
    second = [3, 2, 1]

    actual_r, actual_s = _polynomial_subresultants(first, second)
    expected_f, expected_g = _sympy_sequences(first, second)
    expected_r, expected_s = __import__(
        "sympy.polys.euclidtools",
        fromlist=["dup_inner_subresultants"],
    ).dup_inner_subresultants(
        expected_f.rep.to_list(),
        expected_g.rep.to_list(),
        expected_f.domain,
    )

    assert actual_r == [
        [int(coefficient) for coefficient in reversed(polynomial)]
        for polynomial in expected_r
    ]
    assert actual_s == [int(value) for value in expected_s]


def test_subresultants_handle_zero_polynomials():
    assert _polynomial_subresultants([0], [0]) == ([], [])
    assert _polynomial_subresultants([0], [1, 2]) == ([[1, 2]], [1])
    assert _polynomial_subresultants([1, 2], [0]) == ([[1, 2]], [1])


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ([5], [3]),
        ([7, -2], [4]),
        ([1, 2, 1], [1, 2, 1]),
        ([2, 3, 1], [4, 5, 1]),
        ([1, 0, 1], [1, 1]),
        ([2, -3, 1], [1, -2, 1]),
    ],
)
def test_subresultant_edge_cases_match_sympy(first, second):
    f, g = _sympy_sequences(first, second)
    expected_r, expected_s = __import__(
        "sympy.polys.euclidtools",
        fromlist=["dup_inner_subresultants"],
    ).dup_inner_subresultants(
        f.rep.to_list(),
        g.rep.to_list(),
        f.domain,
    )

    actual_r, actual_s = _polynomial_subresultants(first, second)

    expected_r = [
        [int(coefficient) for coefficient in reversed(polynomial)]
        for polynomial in expected_r
    ]
    expected_s = [int(value) for value in expected_s]

    assert actual_r == expected_r
    assert actual_s == expected_s
