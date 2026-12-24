"""Tests for factorial-related number-theoretic functions."""

from math import factorial

import pytest

from number_theory import factorial_valuation, p_adic_valuation


@pytest.mark.parametrize(
    ("n", "p", "expected"),
    [
        (0, 2, 0),
        (1, 2, 0),
        (2, 2, 1),
        (3, 2, 1),
        (4, 2, 3),
        (5, 2, 3),
        (5, 5, 1),
        (10, 2, 8),
        (10, 3, 4),
        (10, 5, 2),
        (25, 5, 6),
        (100, 2, 97),
        (100, 5, 24),
    ],
)
def test_factorial_valuation_values(n: int, p: int, expected: int) -> None:
    assert factorial_valuation(n, p) == expected


@pytest.mark.parametrize("n", [-1, -5])
def test_factorial_valuation_rejects_negative_n(n: int) -> None:
    with pytest.raises(ValueError, match="non-negative"):
        factorial_valuation(n, 2)


@pytest.mark.parametrize("n", [True, False, 1.5, "10", None])
def test_factorial_valuation_rejects_invalid_n(n: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        factorial_valuation(n, 2)


@pytest.mark.parametrize("p", [True, False, 2.5, "2", None])
def test_factorial_valuation_rejects_invalid_p(p: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        factorial_valuation(10, p)


@pytest.mark.parametrize("p", [-3, 0, 1, 4, 9, 15])
def test_factorial_valuation_rejects_non_primes(p: int) -> None:
    with pytest.raises(ValueError, match="prime"):
        factorial_valuation(10, p)


def test_factorial_valuation_matches_direct_factorisation() -> None:
    for n in range(101):
        for p in (2, 3, 5, 7, 11):
            assert factorial_valuation(n, p) == p_adic_valuation(factorial(n), p)


def test_factorial_valuation_matches_legendre_sum() -> None:
    for n in range(101):
        for p in (2, 3, 5, 7, 11):
            total = 0
            power = p
            while power <= n:
                total += n // power
                power *= p
            assert factorial_valuation(n, p) == total
