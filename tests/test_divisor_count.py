"""Tests for the divisor-counting function."""

import pytest

from number_theory.arithmetic.divisor_count import tau


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, 1),
        (2, 2),
        (3, 2),
        (4, 3),
        (6, 4),
        (8, 4),
        (9, 3),
        (10, 4),
        (12, 6),
        (16, 5),
        (28, 6),
        (30, 8),
        (36, 9),
        (60, 12),
        (100, 9),
        (210, 16),
        (360, 24),
        (997, 2),
    ],
)
def test_tau_values(n: int, expected: int) -> None:
    assert tau(n) == expected


@pytest.mark.parametrize("n", [0, -1, -10])
def test_tau_rejects_non_positive_integers(n: int) -> None:
    with pytest.raises(ValueError, match="positive integer"):
        tau(n)


@pytest.mark.parametrize("n", [True, False, 1.5, "12", None])
def test_tau_rejects_non_integers(n: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        tau(n)


@pytest.mark.parametrize("n", range(1, 101))
def test_tau_is_at_least_one_and_at_most_n(n: int) -> None:
    assert 1 <= tau(n) <= n


@pytest.mark.parametrize("n", range(1, 101))
def test_tau_counts_divisors_directly(n: int) -> None:
    expected = sum(1 for divisor in range(1, n + 1) if n % divisor == 0)
    assert tau(n) == expected


@pytest.mark.parametrize(
    ("prime", "exponent"),
    [(2, 1), (2, 5), (3, 4), (5, 3), (7, 2)],
)
def test_tau_prime_powers(prime: int, exponent: int) -> None:
    assert tau(prime**exponent) == exponent + 1


@pytest.mark.parametrize(
    ("a", "b"),
    [(2, 3), (4, 9), (5, 8), (7, 12), (9, 25)],
)
def test_tau_multiplicative_for_coprime_pairs(a: int, b: int) -> None:
    assert tau(a * b) == tau(a) * tau(b)
