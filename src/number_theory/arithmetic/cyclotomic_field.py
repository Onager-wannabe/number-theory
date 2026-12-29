"""Exact arithmetic in cyclotomic fields."""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from number_theory.arithmetic.cyclotomic import cyclotomic_polynomial
from number_theory.arithmetic.polynomial_arithmetic import (
    _polynomial_extended_gcd,
)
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


def _multiply_reduced(
    a: tuple[Fraction, ...],
    b: tuple[Fraction, ...],
    modulus: tuple[int, ...],
) -> tuple[Fraction, ...]:
    """Multiply reduced field elements modulo the cyclotomic polynomial."""
    product = [Fraction(0)] * (len(a) + len(b) - 1)

    for i, left in enumerate(a):
        for j, right in enumerate(b):
            product[i + j] += left * right

    return _reduce_coefficients(product, modulus)


def cyclotomic_field_inverse(
    n: int,
    alpha: tuple[int | Fraction, ...],
) -> tuple[Fraction, ...]:
    """Return the multiplicative inverse of a nonzero cyclotomic element."""
    _validate_index(n)
    modulus = cyclotomic_polynomial(n)
    coefficients = _reduce_coefficients(_validate_coefficients(alpha), modulus)

    if coefficients == (Fraction(0),):
        raise ValueError("The zero element has no multiplicative inverse.")

    gcd_polynomial, inverse, _ = _polynomial_extended_gcd(
        list(coefficients),
        [Fraction(coefficient) for coefficient in modulus],
    )

    if len(gcd_polynomial) != 1:
        raise ArithmeticError("The element is not invertible in this quotient.")

    inverse = [coefficient / gcd_polynomial[0] for coefficient in inverse]
    return _reduce_coefficients(inverse, modulus)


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
    return _multiply_reduced(a, b, modulus)


def _cyclotomic_field_power(
    exponent: int,
    modulus: tuple[int, ...],
) -> tuple[Fraction, ...]:
    """Return x**exponent modulo the nth cyclotomic polynomial."""
    result = (Fraction(1),)
    base = _reduce_coefficients([Fraction(0), Fraction(1)], modulus)

    while exponent:
        if exponent & 1:
            result = _multiply_reduced(result, base, modulus)

        exponent >>= 1
        if exponent:
            base = _multiply_reduced(base, base, modulus)

    return result


def cyclotomic_field_conjugates(
    n: int,
    alpha: tuple[int | Fraction, ...],
) -> tuple[tuple[Fraction, ...], ...]:
    """Return all Galois conjugates of an element of Q(zeta_n).

    Conjugates are ordered by the integers a with 1 <= a <= n
    and gcd(a, n) == 1. Repeated conjugates are retained.
    """
    _validate_index(n)
    modulus = cyclotomic_polynomial(n)
    coefficients = _reduce_coefficients(_validate_coefficients(alpha), modulus)

    conjugates = []
    for exponent in range(1, n + 1):
        if gcd(exponent, n) != 1:
            continue

        power = _cyclotomic_field_power(exponent, modulus)
        result = (Fraction(0),)

        for coefficient in reversed(coefficients):
            result = _multiply_reduced(result, power, modulus)
            result = cyclotomic_field_add(n, result, (coefficient,))

        conjugates.append(result)

    return tuple(conjugates)


def cyclotomic_field_trace(
    n: int,
    alpha: tuple[int | Fraction, ...],
) -> Fraction:
    """Return the field trace from Q(zeta_n) to Q."""
    conjugates = cyclotomic_field_conjugates(n, alpha)
    total = (Fraction(0),)

    for conjugate in conjugates:
        total = cyclotomic_field_add(n, total, conjugate)

    if any(coefficient != 0 for coefficient in total[1:]):
        raise ArithmeticError("The field trace is not rational.")

    return total[0]


def cyclotomic_field_norm(
    n: int,
    alpha: tuple[int | Fraction, ...],
) -> Fraction:
    """Return the field norm from Q(zeta_n) to Q."""
    conjugates = cyclotomic_field_conjugates(n, alpha)
    product = (Fraction(1),)

    for conjugate in conjugates:
        product = cyclotomic_field_multiply(n, product, conjugate)

    if any(coefficient != 0 for coefficient in product[1:]):
        raise ArithmeticError("The field norm is not rational.")

    return product[0]


def cyclotomic_field_minimal_polynomial(
    n: int,
    alpha: tuple[int | Fraction, ...],
) -> tuple[Fraction, ...]:
    """Return the minimal polynomial over Q in ascending coefficient order."""
    conjugates = tuple(dict.fromkeys(cyclotomic_field_conjugates(n, alpha)))
    zero = (Fraction(0),)
    polynomial = [(Fraction(1),)]

    for root in conjugates:
        product = [zero for _ in range(len(polynomial) + 1)]

        for degree, coefficient in enumerate(polynomial):
            product[degree + 1] = cyclotomic_field_add(
                n, product[degree + 1], coefficient
            )

            scaled_root = cyclotomic_field_multiply(n, coefficient, root)
            negative = tuple(-value for value in scaled_root)
            product[degree] = cyclotomic_field_add(n, product[degree], negative)

        polynomial = product

    rational_coefficients = []
    for coefficient in polynomial:
        if any(value != 0 for value in coefficient[1:]):
            raise ArithmeticError("A minimal polynomial coefficient is not rational.")
        rational_coefficients.append(coefficient[0])

    return tuple(rational_coefficients)


def cyclotomic_field_is_integer(n: int, alpha: tuple[int | Fraction, ...]) -> bool:
    """Return whether a cyclotomic field element is an algebraic integer.

    The reduced power basis is an integral basis for the cyclotomic field,
    so this is equivalent to all canonical coefficients being integers.
    """
    reduced = cyclotomic_field_reduce(n, alpha)
    return all(coefficient.denominator == 1 for coefficient in reduced)
