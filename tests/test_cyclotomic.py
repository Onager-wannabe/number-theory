"""Tests for cyclotomic polynomials."""

import pytest

from number_theory import cyclotomic_polynomial


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, (-1, 1)),
        (2, (1, 1)),
        (3, (1, 1, 1)),
        (4, (1, 0, 1)),
        (5, (1, 1, 1, 1, 1)),
        (6, (1, -1, 1)),
        (8, (1, 0, 0, 0, 1)),
        (10, (1, -1, 1, -1, 1)),
        (12, (1, 0, -1, 0, 1)),
    ],
)
def test_cyclotomic_polynomial_known_values(n, expected):
    assert cyclotomic_polynomial(n) == expected


@pytest.mark.parametrize("n", [0, -1, -5])
def test_cyclotomic_polynomial_rejects_non_positive_indices(n):
    with pytest.raises(ValueError):
        cyclotomic_polynomial(n)


@pytest.mark.parametrize("n", [True, False, 2.5, "5", None])
def test_cyclotomic_polynomial_rejects_non_integer_indices(n):
    with pytest.raises(TypeError):
        cyclotomic_polynomial(n)


def test_cyclotomic_polynomial_is_monic():
    for n in range(1, 31):
        assert cyclotomic_polynomial(n)[-1] == 1


def test_cyclotomic_polynomial_has_integer_coefficients():
    for n in range(1, 31):
        assert all(isinstance(value, int) for value in cyclotomic_polynomial(n))


def test_cyclotomic_polynomial_degree_is_euler_totient():
    from number_theory import euler_totient

    for n in range(1, 31):
        assert len(cyclotomic_polynomial(n)) - 1 == euler_totient(n)


def _multiply_polynomials(
    left: tuple[int, ...], right: tuple[int, ...]
) -> tuple[int, ...]:
    """Multiply polynomials represented by ascending-power coefficients."""
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] += a * b
    return tuple(product)


@pytest.mark.parametrize("n", range(1, 41))
def test_cyclotomic_polynomial_divisor_product_identity(n: int) -> None:
    """Verify x^n - 1 = product of Phi_d(x) over all divisors d of n."""
    product = (1,)
    for divisor in range(1, n + 1):
        if n % divisor == 0:
            product = _multiply_polynomials(product, cyclotomic_polynomial(divisor))
    assert product == tuple([-1] + [0] * (n - 1) + [1])
