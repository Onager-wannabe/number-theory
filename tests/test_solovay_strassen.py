"""Tests for the Solovay-Strassen primality test."""

from unittest.mock import patch

import pytest

from number_theory.arithmetic.primality import (
    is_probable_prime_solovay_strassen,
)


@pytest.mark.parametrize(
    "n",
    [2, 3, 5, 7, 11, 13, 17, 19, 97, 101, 997, 1009],
)
def test_solovay_strassen_accepts_primes(n: int) -> None:
    assert is_probable_prime_solovay_strassen(n) is True


@pytest.mark.parametrize(
    "n",
    [
        -10,
        -1,
        0,
        1,
        4,
        6,
        8,
        9,
        10,
        15,
        25,
        49,
        91,
        100,
        999,
    ],
)
def test_solovay_strassen_rejects_non_primes(n: int) -> None:
    assert is_probable_prime_solovay_strassen(n) is False


@pytest.mark.parametrize(
    "n",
    [561, 1105, 1729, 2465, 2821, 6601, 41041, 825265],
)
def test_solovay_strassen_rejects_carmichael_numbers(n: int) -> None:
    assert is_probable_prime_solovay_strassen(n, rounds=20) is False


@pytest.mark.parametrize("n", [True, False, 3.5, "7", None])
def test_solovay_strassen_rejects_non_integer_arguments(n: object) -> None:
    with pytest.raises(TypeError, match="n must be an integer"):
        is_probable_prime_solovay_strassen(n)


@pytest.mark.parametrize("rounds", [True, False, 1.5, "10", None])
def test_solovay_strassen_rejects_invalid_round_types(
    rounds: object,
) -> None:
    with pytest.raises(TypeError, match="rounds must be an integer"):
        is_probable_prime_solovay_strassen(101, rounds)


@pytest.mark.parametrize("rounds", [0, -1])
def test_solovay_strassen_rejects_non_positive_rounds(rounds: int) -> None:
    with pytest.raises(ValueError, match="rounds must be a positive integer"):
        is_probable_prime_solovay_strassen(101, rounds)


def test_solovay_strassen_accepts_custom_round_count() -> None:
    assert is_probable_prime_solovay_strassen(1009, rounds=1) is True
    assert is_probable_prime_solovay_strassen(1009, rounds=64) is True


def test_solovay_strassen_rejects_composite_with_euler_witness() -> None:
    # 1763 = 41 * 43; base 2 is an Euler witness.
    with patch(
        "number_theory.arithmetic.primality.secrets.randbelow",
        return_value=0,
    ):
        assert is_probable_prime_solovay_strassen(1763, rounds=1) is False


def test_solovay_strassen_rejects_composite_when_base_shares_factor() -> None:
    # 1763 = 41 * 43; selecting base 41 reveals a non-trivial factor.
    with patch(
        "number_theory.arithmetic.primality.secrets.randbelow",
        return_value=39,
    ):
        assert is_probable_prime_solovay_strassen(1763, rounds=1) is False


def test_solovay_strassen_uses_requested_number_of_rounds() -> None:
    with patch(
        "number_theory.arithmetic.primality.secrets.randbelow",
        return_value=1,
    ) as random_base:
        assert is_probable_prime_solovay_strassen(101, rounds=7) is True

    assert random_base.call_count == 7
