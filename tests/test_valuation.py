"""Tests for prime-adic valuations."""

import pytest

from number_theory import p_adic_valuation


@pytest.mark.parametrize(
    ("n", "p", "expected"),
    [
        (1, 2, 0),
        (2, 2, 1),
        (8, 2, 3),
        (24, 2, 3),
        (72, 2, 3),
        (72, 3, 2),
        (125, 5, 3),
        (1000, 5, 3),
        (1000, 2, 3),
        (997, 997, 1),
        (-8, 2, 3),
        (-72, 3, 2),
        (2**20, 2, 20),
        (3**12 * 7**4, 7, 4),
    ],
)
def test_p_adic_valuation_values(n: int, p: int, expected: int) -> None:
    assert p_adic_valuation(n, p) == expected


@pytest.mark.parametrize("n", [0])
def test_p_adic_valuation_rejects_zero(n: int) -> None:
    with pytest.raises(ValueError, match="non-zero"):
        p_adic_valuation(n, 2)


@pytest.mark.parametrize("p", [-3, 0, 1, 4, 9, 15])
def test_p_adic_valuation_rejects_non_primes(p: int) -> None:
    with pytest.raises(ValueError, match="prime"):
        p_adic_valuation(12, p)


@pytest.mark.parametrize("n", [True, False, 1.5, "12", None])
def test_p_adic_valuation_rejects_invalid_n(n: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        p_adic_valuation(n, 2)


@pytest.mark.parametrize("p", [True, False, 2.5, "2", None])
def test_p_adic_valuation_rejects_invalid_p(p: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        p_adic_valuation(12, p)


def test_p_adic_valuation_is_additive_for_products() -> None:
    for a in range(1, 50):
        for b in range(1, 50):
            for p in (2, 3, 5, 7):
                assert p_adic_valuation(a * b, p) == (
                    p_adic_valuation(a, p) + p_adic_valuation(b, p)
                )


def test_p_adic_valuation_is_invariant_under_sign() -> None:
    for n in range(1, 100):
        for p in (2, 3, 5, 7):
            assert p_adic_valuation(-n, p) == p_adic_valuation(n, p)


def test_p_adic_valuation_matches_prime_factorisation() -> None:
    from number_theory import prime_factorisation

    for n in range(1, 500):
        factors = prime_factorisation(n)
        for p in (2, 3, 5, 7, 11):
            assert p_adic_valuation(n, p) == factors.get(p, 0)
