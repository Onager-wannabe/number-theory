"""Exact arithmetic in cyclotomic fields."""

from __future__ import annotations

from fractions import Fraction

from number_theory.arithmetic.cyclotomic import cyclotomic_polynomial
from number_theory.arithmetic.totient import euler_totient


def _validate_index(n: int) -> None:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")
    if n < 1:
        raise ValueError("n must be a positive integer.")


def _normalise(coefficients: list[Fraction]) -> tuple[Fraction, ...]:
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()
    return tuple(coefficients) if coefficients else (Fraction(0),)


def _validate_coefficients(
    coefficients: tuple[int | Fraction, ...],
) -> list[Fraction]:
    if not isinstance(coefficients, tuple):
        raise TypeError("coefficients must be a tuple.")
    result = []
    for coefficient in coefficients:
        if isinstance(coefficient, bool) or not isinstance(
            coefficient, (int, Fraction)
        ):
            raise TypeError("coefficients must be integers or Fractions.")
        result.append(Fraction(coefficient))
    return result


def cyclotomic_field_degree(n: int) -> int:
    """Return the degree [Q(zeta_n):Q] = phi(n)."""
    _validate_index(n)
    return euler_totient(n)


def _reduce_coefficients(
    remainder: list[Fraction],
    modulus: tuple[int, ...],
) -> tuple[Fraction, ...]:
    degree = len(modulus) - 1

    if not remainder:
        return (Fraction(0),)

    while len(remainder) > degree:
        leading = remainder[-1]
        shift = len(remainder) - len(modulus)
        for index, coefficient in enumerate(modulus):
            remainder[shift + index] -= leading * coefficient
        remainder.pop()

    return _normalise(remainder)


def cyclotomic_field_reduce(
    n: int,
    coefficients: tuple[int | Fraction, ...],
) -> tuple[Fraction, ...]:
    """Reduce a polynomial modulo the nth cyclotomic polynomial.

    Coefficients are ordered by increasing powers. The result is a
    canonical tuple of Fractions of length at most phi(n).
    """
    _validate_index(n)
    modulus = cyclotomic_polynomial(n)
    return _reduce_coefficients(_validate_coefficients(coefficients), modulus)


def cyclotomic_field_add(
    n: int,
    alpha: tuple[int | Fraction, ...],
    beta: tuple[int | Fraction, ...],
) -> tuple[Fraction, ...]:
    """Add two elements of the nth cyclotomic field."""
    _validate_index(n)
    modulus = cyclotomic_polynomial(n)
    a = _reduce_coefficients(_validate_coefficients(alpha), modulus)
    b = _reduce_coefficients(_validate_coefficients(beta), modulus)
    length = max(len(a), len(b))
    result = [
        (a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0))
        for i in range(length)
    ]
    return _normalise(result)


def cyclotomic_field_multiply(
    n: int,
    alpha: tuple[int | Fraction, ...],
    beta: tuple[int | Fraction, ...],
) -> tuple[Fraction, ...]:
    """Multiply two elements of the nth cyclotomic field."""
    _validate_index(n)
    modulus = cyclotomic_polynomial(n)
    a = _reduce_coefficients(_validate_coefficients(alpha), modulus)
    b = _reduce_coefficients(_validate_coefficients(beta), modulus)
    product = [Fraction(0)] * (len(a) + len(b) - 1)

    for i, left in enumerate(a):
        for j, right in enumerate(b):
            product[i + j] += left * right

    return _reduce_coefficients(product, modulus)
