import math

import pytest

from number_theory.arithmetic.gcd import (
    extended_gcd,
    gcd_euclidean,
    gcd_recursive,
)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (252, 105, 21),
        (17, 13, 1),
        (48, 18, 6),
        (-252, 105, 21),
        (252, -105, 21),
        (-252, -105, 21),
        (42, 0, 42),
        (0, 42, 42),
        (0, 0, 0),
        (1, 1, 1),
    ],
)
def test_gcd_euclidean(a, b, expected):
    assert gcd_euclidean(a, b) == expected
    assert gcd_euclidean(a, b) == math.gcd(a, b)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (252, 105, 21),
        (17, 13, 1),
        (-252, 105, 21),
        (252, -105, 21),
        (-252, -105, 21),
        (42, 0, 42),
        (0, 42, 42),
        (0, 0, 0),
    ],
)
def test_gcd_recursive(a, b, expected):
    assert gcd_recursive(a, b) == expected
    assert gcd_recursive(a, b) == math.gcd(a, b)


@pytest.mark.parametrize(
    ("a", "b"),
    [
        (252, 105),
        (17, 13),
        (48, 18),
        (-252, 105),
        (252, -105),
        (-252, -105),
        (42, 0),
        (0, 42),
        (0, 0),
    ],
)
def test_extended_gcd_bezout_identity(a, b):
    g, x, y = extended_gcd(a, b)

    assert g == math.gcd(a, b)
    assert a * x + b * y == g


@pytest.mark.parametrize(
    "function",
    [
        gcd_euclidean,
        gcd_recursive,
    ],
)
@pytest.mark.parametrize(
    ("a", "b"),
    [
        (10**100, 10**50),
        (10**200 + 1, 10**100 + 1),
    ],
)
def test_gcd_large_integers(function, a, b):
    assert function(a, b) == math.gcd(a, b)


@pytest.mark.parametrize(
    "function",
    [
        gcd_euclidean,
        gcd_recursive,
        extended_gcd,
    ],
)
@pytest.mark.parametrize(
    ("a", "b"),
    [
        (3.14, 2),
        (2, 3.14),
        ("42", 2),
        (2, "42"),
        (None, 2),
        (2, None),
        (True, 2),
        (2, False),
    ],
)
def test_invalid_input_types(function, a, b):
    with pytest.raises(TypeError):
        function(a, b)


def test_extended_gcd_zero_zero():
    assert extended_gcd(0, 0) == (0, 0, 0)
