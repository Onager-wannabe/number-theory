"""Tests for Carmichael's lambda function."""

from math import gcd

import pytest

from number_theory.arithmetic.carmichael import carmichael_lambda
from number_theory.arithmetic.totient import euler_totient


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 2),
        (5, 4),
        (6, 2),
        (7, 6),
        (8, 2),
        (9, 6),
        (10, 4),
        (12, 2),
        (15, 4),
        (16, 4),
        (20, 4),
        (24, 2),
        (25, 20),
        (27, 18),
        (32, 8),
        (36, 6),
        (40, 4),
        (60, 4),
        (72, 6),
        (100, 20),
        (120, 4),
        (360, 12),
        (997, 996),
    ],
)
def test_carmichael_lambda_values(n: int, expected: int) -> None:
    assert carmichael_lambda(n) == expected


@pytest.mark.parametrize("n", [0, -1, -10])
def test_carmichael_lambda_rejects_non_positive_integers(n: int) -> None:
    with pytest.raises(ValueError, match="positive integer"):
        carmichael_lambda(n)


@pytest.mark.parametrize("n", [True, False, 1.5, "12", None])
def test_carmichael_lambda_rejects_non_integers(n: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        carmichael_lambda(n)


@pytest.mark.parametrize("n", range(1, 101))
def test_carmichael_lambda_divides_euler_totient(n: int) -> None:
    assert euler_totient(n) % carmichael_lambda(n) == 0


@pytest.mark.parametrize("n", range(2, 101))
def test_carmichael_lambda_exponent_property(n: int) -> None:
    exponent = carmichael_lambda(n)

    for a in range(1, n):
        if gcd(a, n) == 1:
            assert pow(a, exponent, n) == 1


@pytest.mark.parametrize("n", [2, 4, 8, 16, 32, 64, 128, 256])
def test_carmichael_lambda_powers_of_two(n: int) -> None:
    if n == 2:
        expected = 1
    elif n == 4:
        expected = 2
    else:
        expected = n // 4

    assert carmichael_lambda(n) == expected
