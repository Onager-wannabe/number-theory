"""Tests for the Möbius function."""

import pytest

from number_theory.arithmetic.mobius import mobius


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, 1),
        (2, -1),
        (3, -1),
        (5, -1),
        (6, 1),
        (10, 1),
        (12, 0),
        (30, -1),
        (60, 0),
        (210, 1),
        (997, -1),
        (360, 0),
    ],
)
def test_mobius_values(n: int, expected: int) -> None:
    assert mobius(n) == expected


@pytest.mark.parametrize("n", [0, -1, -10])
def test_mobius_rejects_non_positive_integers(n: int) -> None:
    with pytest.raises(ValueError, match="positive integer"):
        mobius(n)


@pytest.mark.parametrize("n", [True, False, 1.5, "12", None])
def test_mobius_rejects_non_integer_inputs(n: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        mobius(n)


def test_mobius_values_are_in_expected_range() -> None:
    for n in range(1, 101):
        assert mobius(n) in {-1, 0, 1}


def test_mobius_is_multiplicative_for_coprime_pairs() -> None:
    pairs = [(3, 4), (5, 7), (8, 9), (11, 12)]

    for a, b in pairs:
        assert mobius(a * b) == mobius(a) * mobius(b)


def test_mobius_divisor_sum_identity() -> None:
    for n in range(1, 101):
        divisor_sum = sum(mobius(d) for d in range(1, n + 1) if n % d == 0)
        assert divisor_sum == (1 if n == 1 else 0)
