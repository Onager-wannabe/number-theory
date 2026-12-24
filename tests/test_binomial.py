"""Tests for binomial coefficient valuations."""

from math import comb

import pytest

from number_theory import binomial_valuation, p_adic_valuation


@pytest.mark.parametrize(
    ("n", "k", "p", "expected"),
    [
        (0, 0, 2, 0),
        (1, 0, 2, 0),
        (1, 1, 2, 0),
        (4, 2, 2, 1),
        (5, 2, 2, 1),
        (5, 2, 5, 1),
        (6, 3, 2, 2),
        (10, 5, 2, 2),
        (10, 5, 5, 0),
        (16, 8, 2, 1),
        (25, 5, 5, 1),
        (100, 50, 2, 3),
    ],
)
def test_binomial_valuation_values(n: int, k: int, p: int, expected: int) -> None:
    assert binomial_valuation(n, k, p) == expected


@pytest.mark.parametrize("n", [-1, -5])
def test_binomial_valuation_rejects_negative_n(n: int) -> None:
    with pytest.raises(ValueError, match="non-negative"):
        binomial_valuation(n, 0, 2)


@pytest.mark.parametrize(
    ("n", "k"),
    [(5, -1), (5, 6), (0, 1)],
)
def test_binomial_valuation_rejects_invalid_k(n: int, k: int) -> None:
    with pytest.raises(ValueError, match=r"0 <= k <= n"):
        binomial_valuation(n, k, 2)


@pytest.mark.parametrize("value", [True, False, 1.5, "5", None])
def test_binomial_valuation_rejects_invalid_n(value: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        binomial_valuation(value, 0, 2)


@pytest.mark.parametrize("value", [True, False, 1.5, "1", None])
def test_binomial_valuation_rejects_invalid_k_type(value: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        binomial_valuation(5, value, 2)


@pytest.mark.parametrize("p", [True, False, 2.5, "2", None])
def test_binomial_valuation_rejects_invalid_p_type(p: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        binomial_valuation(5, 2, p)


@pytest.mark.parametrize("p", [-3, 0, 1, 4, 9, 15])
def test_binomial_valuation_rejects_non_primes(p: int) -> None:
    with pytest.raises(ValueError, match="prime"):
        binomial_valuation(5, 2, p)


def test_binomial_valuation_matches_direct_factorisation() -> None:
    for n in range(101):
        for k in range(n + 1):
            for p in (2, 3, 5, 7, 11):
                assert binomial_valuation(n, k, p) == p_adic_valuation(comb(n, k), p)


def test_binomial_valuation_is_symmetric() -> None:
    for n in range(101):
        for k in range(n + 1):
            for p in (2, 3, 5, 7):
                assert binomial_valuation(n, k, p) == binomial_valuation(n, n - k, p)
