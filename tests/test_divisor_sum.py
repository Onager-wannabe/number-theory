"""Tests for the sum-of-divisors function."""

import pytest

from number_theory.arithmetic.divisor_sum import sigma


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, 1),
        (2, 3),
        (3, 4),
        (4, 7),
        (6, 12),
        (8, 15),
        (9, 13),
        (10, 18),
        (12, 28),
        (16, 31),
        (28, 56),
        (30, 72),
        (36, 91),
        (60, 168),
        (100, 217),
        (210, 576),
        (997, 998),
    ],
)
def test_sigma_values(n: int, expected: int) -> None:
    assert sigma(n) == expected


@pytest.mark.parametrize("n", [0, -1, -10])
def test_sigma_rejects_non_positive_integers(n: int) -> None:
    with pytest.raises(ValueError, match="positive integer"):
        sigma(n)


@pytest.mark.parametrize("n", [True, False, 1.5, "12", None])
def test_sigma_rejects_non_integer_inputs(n: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        sigma(n)


def test_sigma_is_at_least_n() -> None:
    for n in range(1, 101):
        assert sigma(n) >= n


def test_sigma_is_multiplicative_for_coprime_pairs() -> None:
    pairs = [(3, 4), (5, 7), (8, 9), (11, 12)]

    for a, b in pairs:
        assert sigma(a * b) == sigma(a) * sigma(b)


def test_sigma_of_prime_powers() -> None:
    for prime, exponent in [(2, 5), (3, 4), (5, 3), (7, 2)]:
        expected = sum(prime**power for power in range(exponent + 1))
        assert sigma(prime**exponent) == expected


def test_sigma_is_odd_exactly_for_squares_and_twice_squares() -> None:
    for n in range(1, 101):
        is_square = int(n**0.5) ** 2 == n
        is_twice_square = n % 2 == 0 and int((n // 2) ** 0.5) ** 2 == n // 2
        assert (sigma(n) % 2 == 1) == (is_square or is_twice_square)
