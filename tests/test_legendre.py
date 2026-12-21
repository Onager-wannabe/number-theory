"""Tests for the Legendre symbol."""

import pytest

from number_theory import legendre_symbol


@pytest.mark.parametrize(
    ("a", "p", "expected"),
    [
        (0, 3, 0),
        (3, 3, 0),
        (1, 3, 1),
        (2, 3, -1),
        (1, 5, 1),
        (2, 5, -1),
        (4, 5, 1),
        (2, 7, 1),
        (3, 7, -1),
        (6, 7, -1),
        (2, 11, -1),
        (3, 11, 1),
        (5, 11, 1),
        (10, 11, -1),
        (-1, 3, -1),
        (-1, 5, 1),
        (-1, 7, -1),
        (-1, 11, -1),
    ],
)
def test_legendre_symbol_known_values(a: int, p: int, expected: int) -> None:
    assert legendre_symbol(a, p) == expected


@pytest.mark.parametrize("a", [1.5, "2", None, True, False])
def test_legendre_symbol_rejects_invalid_numerator(a: object) -> None:
    with pytest.raises(TypeError, match="a must be an integer"):
        legendre_symbol(a, 7)


@pytest.mark.parametrize("p", [1.5, "7", None, True, False])
def test_legendre_symbol_rejects_invalid_denominator_type(p: object) -> None:
    with pytest.raises(TypeError, match="p must be an integer"):
        legendre_symbol(2, p)


@pytest.mark.parametrize("p", [-7, -3, 0, 1, 2, 4, 9, 15, 21])
def test_legendre_symbol_rejects_non_odd_primes(p: int) -> None:
    with pytest.raises(ValueError, match="p must be an odd prime"):
        legendre_symbol(2, p)


def test_legendre_symbol_is_periodic_in_numerator() -> None:
    for p in (3, 5, 7, 11, 13, 17, 19):
        for a in range(-2 * p, 2 * p + 1):
            assert legendre_symbol(a, p) == legendre_symbol(a + p, p)


def test_legendre_symbol_is_multiplicative() -> None:
    for p in (3, 5, 7, 11, 13, 17, 19):
        for a in range(-p, p + 1):
            for b in range(-p, p + 1):
                assert legendre_symbol(a * b, p) == (
                    legendre_symbol(a, p) * legendre_symbol(b, p)
                )


def test_legendre_symbol_agrees_with_eulers_criterion() -> None:
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        for a in range(-p, p + 1):
            residue = pow(a, (p - 1) // 2, p)

            expected = 0 if residue == 0 else 1 if residue == 1 else -1

            assert legendre_symbol(a, p) == expected


def test_legendre_symbol_result_is_always_minus_one_zero_or_one() -> None:
    for p in (3, 5, 7, 11, 13, 17, 19):
        for a in range(-2 * p, 2 * p + 1):
            assert legendre_symbol(a, p) in (-1, 0, 1)
