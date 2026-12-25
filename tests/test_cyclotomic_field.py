"""Tests for exact arithmetic in cyclotomic fields."""

from fractions import Fraction

import pytest

from number_theory import (
    cyclotomic_field_add,
    cyclotomic_field_degree,
    cyclotomic_field_multiply,
    cyclotomic_field_reduce,
)


@pytest.mark.parametrize(
    ("n", "expected"),
    [(1, 1), (2, 1), (3, 2), (4, 2), (5, 4), (6, 2), (8, 4), (12, 4)],
)
def test_cyclotomic_field_degree(n: int, expected: int) -> None:
    assert cyclotomic_field_degree(n) == expected


@pytest.mark.parametrize("n", [0, -1])
def test_cyclotomic_field_degree_rejects_non_positive_indices(n: int) -> None:
    with pytest.raises(ValueError):
        cyclotomic_field_degree(n)


@pytest.mark.parametrize("n", [True, 1.5, "5"])
def test_cyclotomic_field_degree_rejects_non_integer_indices(n: object) -> None:
    with pytest.raises(TypeError):
        cyclotomic_field_degree(n)  # type: ignore[arg-type]


def test_reduction_preserves_polynomials_below_field_degree() -> None:
    polynomial = (1, Fraction(1, 2), 3, Fraction(-2, 3))
    assert cyclotomic_field_reduce(5, polynomial) == tuple(
        Fraction(value) for value in polynomial
    )


def test_reduction_uses_cyclotomic_relation() -> None:
    # Phi_5(x) = 1 + x + x^2 + x^3 + x^4.
    assert cyclotomic_field_reduce(5, (1, 1, 1, 1, 1)) == (Fraction(0),)


def test_reduction_of_x_to_the_n_is_one() -> None:
    for n in range(1, 16):
        polynomial = (0,) * n + (1,)
        assert cyclotomic_field_reduce(n, polynomial) == (Fraction(1),)


def test_reduction_accepts_zero_polynomial() -> None:
    assert cyclotomic_field_reduce(5, ()) == (Fraction(0),)
    assert cyclotomic_field_reduce(5, (0, 0, 0)) == (Fraction(0),)


@pytest.mark.parametrize("coefficients", [(1.5,), (True,), ("1",), [1, 2]])
def test_reduction_rejects_invalid_coefficients(coefficients: object) -> None:
    with pytest.raises(TypeError):
        cyclotomic_field_reduce(5, coefficients)  # type: ignore[arg-type]


def test_reduction_rejects_invalid_index() -> None:
    with pytest.raises(ValueError):
        cyclotomic_field_reduce(0, (1,))


def test_addition_and_multiplication_in_fifth_cyclotomic_field() -> None:
    one = (1,)
    zeta = (0, 1)
    assert cyclotomic_field_add(5, one, zeta) == (
        Fraction(1),
        Fraction(1),
    )
    assert cyclotomic_field_multiply(5, zeta, zeta) == (
        Fraction(0),
        Fraction(0),
        Fraction(1),
    )


def test_fifth_root_of_unity_has_order_five() -> None:
    zeta = (0, 1)
    power = (1,)
    for _ in range(5):
        power = cyclotomic_field_multiply(5, power, zeta)
    assert power == (Fraction(1),)


def test_multiplication_respects_cyclotomic_relation() -> None:
    # In Q(zeta_5), zeta_5^4 = -(1 + zeta_5 + zeta_5^2 + zeta_5^3).
    zeta = (0, 1)
    power = (1,)
    for _ in range(4):
        power = cyclotomic_field_multiply(5, power, zeta)
    expected = (Fraction(-1),) * 4
    assert power == expected


def test_addition_is_associative() -> None:
    a = (1, 2)
    b = (Fraction(1, 2), 0, 1)
    c = (3, Fraction(-1, 3))
    left = cyclotomic_field_add(7, cyclotomic_field_add(7, a, b), c)
    right = cyclotomic_field_add(7, a, cyclotomic_field_add(7, b, c))
    assert left == right


def test_multiplication_is_associative() -> None:
    a = (1, 2)
    b = (Fraction(1, 2), 0, 1)
    c = (3, Fraction(-1, 3))
    left = cyclotomic_field_multiply(7, cyclotomic_field_multiply(7, a, b), c)
    right = cyclotomic_field_multiply(7, a, cyclotomic_field_multiply(7, b, c))
    assert left == right


def test_multiplication_is_distributive() -> None:
    a = (1, 2)
    b = (Fraction(1, 2), 0, 1)
    c = (3, Fraction(-1, 3))
    left = cyclotomic_field_multiply(7, a, cyclotomic_field_add(7, b, c))
    right = cyclotomic_field_add(
        7,
        cyclotomic_field_multiply(7, a, b),
        cyclotomic_field_multiply(7, a, c),
    )
    assert left == right


def test_zero_and_one_are_multiplicative_identity_elements() -> None:
    zero = (0,)
    one = (1,)
    alpha = (Fraction(2, 3), 1, Fraction(-4, 5))
    assert cyclotomic_field_add(5, alpha, zero) == tuple(
        Fraction(value) for value in alpha
    )
    assert cyclotomic_field_multiply(5, alpha, one) == tuple(
        Fraction(value) for value in alpha
    )
    assert cyclotomic_field_multiply(5, alpha, zero) == (Fraction(0),)


def test_addition_is_commutative() -> None:
    alpha = (1, Fraction(2, 3), -4)
    beta = (Fraction(-1, 2), 3, 2)
    assert cyclotomic_field_add(7, alpha, beta) == cyclotomic_field_add(7, beta, alpha)


def test_multiplication_is_commutative() -> None:
    alpha = (1, Fraction(2, 3), -4)
    beta = (Fraction(-1, 2), 3, 2)
    assert cyclotomic_field_multiply(7, alpha, beta) == (
        cyclotomic_field_multiply(7, beta, alpha)
    )


def test_first_cyclotomic_field_is_rational_field() -> None:
    assert cyclotomic_field_degree(1) == 1
    assert cyclotomic_field_reduce(1, (0, 1)) == (Fraction(1),)
    assert cyclotomic_field_add(1, (Fraction(1, 2),), (Fraction(1, 3),)) == (
        Fraction(5, 6),
    )
    assert cyclotomic_field_multiply(1, (2, 3), (4, 5)) == (Fraction(45),)
