"""Tests for the Jacobi symbol."""

from math import gcd

import pytest

from number_theory.arithmetic.jacobi import jacobi_symbol


@pytest.mark.parametrize(
    ("a", "n", "expected"),
    [
        (0, 1, 1),
        (0, 3, 0),
        (1, 3, 1),
        (2, 3, -1),
        (3, 5, -1),
        (2, 5, -1),
        (4, 5, 1),
        (5, 7, -1),
        (2, 7, 1),
        (3, 7, -1),
        (4, 7, 1),
        (6, 7, -1),
        (2, 9, 1),
        (2, 15, 1),
        (3, 15, 0),
        (7, 15, -1),
        (8, 15, 1),
        (11, 15, -1),
        (14, 15, -1),
        (2, 21, -1),
        (5, 21, 1),
        (8, 21, -1),
        (10, 21, -1),
        (11, 21, -1),
        (13, 21, -1),
        (17, 21, 1),
        (19, 21, -1),
        (20, 21, 1),
        (3, 35, 1),
        (11, 35, 1),
        (12, 35, 1),
        (13, 35, 1),
        (17, 35, 1),
        (19, 35, -1),
        (23, 35, -1),
        (24, 35, -1),
        (29, 35, 1),
        (34, 35, -1),
        (2, 45, -1),
        (7, 45, -1),
        (11, 45, 1),
        (13, 45, -1),
        (17, 45, -1),
        (19, 45, 1),
        (22, 45, -1),
        (23, 45, -1),
        (26, 45, 1),
        (44, 45, 1),
    ],
)
def test_jacobi_symbol_values(a: int, n: int, expected: int) -> None:
    assert jacobi_symbol(a, n) == expected


@pytest.mark.parametrize("n", [0, -1, -3, 2, 4, 6, 10, 100])
def test_jacobi_symbol_rejects_invalid_denominator(n: int) -> None:
    with pytest.raises(ValueError, match="positive odd integer"):
        jacobi_symbol(1, n)


@pytest.mark.parametrize(
    ("a", "n"),
    [
        (True, 3),
        (False, 5),
        (1.5, 3),
        ("2", 5),
        (1, True),
        (1, False),
        (1, 3.5),
        (1, "5"),
        (None, 3),
        (1, None),
    ],
)
def test_jacobi_symbol_rejects_non_integers(a: object, n: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        jacobi_symbol(a, n)


@pytest.mark.parametrize("n", range(1, 102, 2))
@pytest.mark.parametrize("a", range(-10, 21))
def test_jacobi_symbol_is_invariant_under_reduction(a: int, n: int) -> None:
    assert jacobi_symbol(a, n) == jacobi_symbol(a % n, n)


@pytest.mark.parametrize("n", range(1, 102, 2))
@pytest.mark.parametrize("a", range(0, 21))
@pytest.mark.parametrize("b", range(0, 11))
def test_jacobi_symbol_multiplicativity(a: int, b: int, n: int) -> None:
    assert jacobi_symbol(a * b, n) == (jacobi_symbol(a, n) * jacobi_symbol(b, n))


@pytest.mark.parametrize("n", range(1, 102, 2))
@pytest.mark.parametrize("a", range(1, 21))
def test_jacobi_symbol_zero_when_not_coprime(a: int, n: int) -> None:
    if gcd(a, n) > 1:
        assert jacobi_symbol(a, n) == 0


@pytest.mark.parametrize("n", [3, 5, 7, 11, 13, 17, 19, 23, 29, 31])
@pytest.mark.parametrize("a", range(0, 31))
def test_jacobi_symbol_matches_legendre_symbol_for_primes(a: int, n: int) -> None:
    expected = 0 if a % n == 0 else (1 if pow(a, (n - 1) // 2, n) == 1 else -1)
    assert jacobi_symbol(a, n) == expected


@pytest.mark.parametrize("n", [3, 5, 7, 9, 11, 15, 21, 25, 35, 45, 105])
def test_jacobi_symbol_values_are_restricted(n: int) -> None:
    for a in range(-n, 2 * n):
        assert jacobi_symbol(a, n) in (-1, 0, 1)
