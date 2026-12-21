"""Tests for Euler's totient function."""

import pytest

from number_theory import euler_totient


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, 1),
        (2, 1),
        (3, 2),
        (5, 4),
        (7, 6),
        (10, 4),
        (12, 4),
        (36, 12),
        (100, 40),
        (360, 96),
        (997, 996),
        (1024, 512),
    ],
)
def test_euler_totient(n: int, expected: int) -> None:
    assert euler_totient(n) == expected


@pytest.mark.parametrize("n", [0, -1, -10])
def test_euler_totient_rejects_non_positive_integers(n: int) -> None:
    with pytest.raises(ValueError, match="positive integer"):
        euler_totient(n)


@pytest.mark.parametrize("n", [True, False, 1.5, "12", None])
def test_euler_totient_rejects_non_integers(n: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        euler_totient(n)


def test_euler_totient_is_at_most_n() -> None:
    for n in range(1, 101):
        assert 1 <= euler_totient(n) <= n


def test_euler_totient_of_prime_is_prime_minus_one() -> None:
    for n in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]:
        assert euler_totient(n) == n - 1


def test_euler_totient_of_prime_powers() -> None:
    for prime, exponent in [(2, 5), (3, 4), (5, 3), (7, 2)]:
        n = prime**exponent
        expected = n - prime ** (exponent - 1)
        assert euler_totient(n) == expected


def test_euler_totient_is_multiplicative_for_coprime_inputs() -> None:
    for a, b in [(3, 4), (5, 7), (8, 9), (11, 12)]:
        assert euler_totient(a * b) == euler_totient(a) * euler_totient(b)
