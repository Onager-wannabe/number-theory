"""Cyclotomic polynomials."""

from __future__ import annotations

from functools import cache
from math import isqrt


def _polynomial_divide_exact(
    dividend: list[int],
    divisor: list[int],
) -> list[int]:
    """Divide integer polynomials, requiring zero remainder."""
    remainder = dividend.copy()
    quotient = [0] * (len(dividend) - len(divisor) + 1)

    while len(remainder) >= len(divisor):
        coefficient = remainder[-1]
        shift = len(remainder) - len(divisor)

        if coefficient % divisor[-1] != 0:
            raise ArithmeticError("Polynomial division is not exact.")

        factor = coefficient // divisor[-1]
        quotient[shift] = factor

        for index, value in enumerate(divisor):
            remainder[shift + index] -= factor * value

        while remainder and remainder[-1] == 0:
            remainder.pop()

    if remainder:
        raise ArithmeticError("Polynomial division has a non-zero remainder.")

    while len(quotient) > 1 and quotient[-1] == 0:
        quotient.pop()

    return quotient


@cache
def _cyclotomic_polynomial_cached(n: int) -> tuple[int, ...]:
    """Return the nth cyclotomic polynomial's coefficients.

    Coefficients are ordered by increasing powers of x.

    The polynomial is defined by

        x**n - 1 = product(Phi_d(x) for d dividing n).
    """
    polynomial = [-1] + [0] * (n - 1) + [1]

    divisors = set()
    for divisor in range(1, isqrt(n) + 1):
        if n % divisor == 0:
            divisors.add(divisor)
            paired_divisor = n // divisor
            if paired_divisor != n:
                divisors.add(paired_divisor)

    for divisor in sorted(divisors):
        if divisor < n:
            polynomial = _polynomial_divide_exact(
                polynomial,
                list(_cyclotomic_polynomial_cached(divisor)),
            )

    return tuple(polynomial)


def cyclotomic_polynomial(n: int) -> tuple[int, ...]:
    """Return the nth cyclotomic polynomial's coefficients.

    Coefficients are ordered by increasing powers of x.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")
    if n < 1:
        raise ValueError("n must be a positive integer.")

    return _cyclotomic_polynomial_cached(n)
