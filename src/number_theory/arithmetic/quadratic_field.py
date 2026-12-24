"""Quadratic number fields and their rings of integers."""

from __future__ import annotations

from math import isqrt


def is_squarefree(n: int) -> bool:
    """Return whether n is a square-free integer."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")

    n = abs(n)
    if n == 0:
        return False

    for p in range(2, isqrt(n) + 1):
        if n % (p * p) == 0:
            return False

    return True


def _validate_radicand(d: int) -> None:
    if isinstance(d, bool) or not isinstance(d, int):
        raise TypeError("d must be an integer.")
    if d in (0, 1) or not is_squarefree(d):
        raise ValueError("d must be square-free and different from 0 and 1.")


def quadratic_field_discriminant(d: int) -> int:
    """Return the discriminant of the quadratic field Q(sqrt(d))."""
    _validate_radicand(d)
    return d if d % 4 == 1 else 4 * d


def quadratic_field_integral_basis(d: int) -> tuple[str, str]:
    """Return symbolic descriptions of an integral basis of Q(sqrt(d))."""
    _validate_radicand(d)
    if d % 4 == 1:
        return ("1", "(1 + sqrt(d)) / 2")
    return ("1", "sqrt(d)")
