"""Tests for prime factorisation."""

import pytest

from number_theory.arithmetic.factorisation import prime_factorisation


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, {}),
        (2, {2: 1}),
        (3, {3: 1}),
        (4, {2: 2}),
        (12, {2: 2, 3: 1}),
        (360, {2: 3, 3: 2, 5: 1}),
        (997, {997: 1}),
        (2**10, {2: 10}),
        (3**5 * 7**2, {3: 5, 7: 2}),
    ],
)
def test_prime_factorisation(n: int, expected: dict[int, int]) -> None:
    assert prime_factorisation(n) == expected


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (-1, {}),
        (-2, {2: 1}),
        (-360, {2: 3, 3: 2, 5: 1}),
    ],
)
def test_negative_integers(n: int, expected: dict[int, int]) -> None:
    assert prime_factorisation(n) == expected


@pytest.mark.parametrize("n", [0])
def test_zero_raises_value_error(n: int) -> None:
    with pytest.raises(ValueError, match="zero has no prime factorisation"):
        prime_factorisation(n)


@pytest.mark.parametrize("n", [True, False, 1.5, "12", None])
def test_invalid_input_raises_type_error(n: object) -> None:
    with pytest.raises(TypeError, match="n must be an integer"):
        prime_factorisation(n)


@pytest.mark.parametrize("n", [2, 12, 360, 997, 3**5 * 7**2, -360])
def test_factorisation_reconstructs_integer(n: int) -> None:
    factors = prime_factorisation(n)
    product = 1

    for prime, exponent in factors.items():
        product *= prime**exponent

    assert product == abs(n)


@pytest.mark.parametrize("n", [2, 12, 360, 997, 3**5 * 7**2])
def test_all_factors_are_prime(n: int) -> None:
    from number_theory.arithmetic.primality import is_prime

    factors = prime_factorisation(n)

    assert all(is_prime(prime) for prime in factors)
