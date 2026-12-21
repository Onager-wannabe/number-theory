"""Legendre symbol."""

from __future__ import annotations

from number_theory.arithmetic.jacobi import jacobi_symbol
from number_theory.arithmetic.primality import is_prime


def legendre_symbol(a: int, p: int) -> int:
    """Return the Legendre symbol (a/p).

    The denominator p must be an odd prime.

    Raises:
        TypeError: If either argument is not an integer or is a boolean.
        ValueError: If p is not an odd prime.
    """
    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError("a must be an integer")

    if not isinstance(p, int) or isinstance(p, bool):
        raise TypeError("p must be an integer")

    if p == 2 or not is_prime(p):
        raise ValueError("p must be an odd prime")

    return jacobi_symbol(a, p)
