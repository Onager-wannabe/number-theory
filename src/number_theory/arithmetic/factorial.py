"""Factorial-related number-theoretic functions."""

from __future__ import annotations

from number_theory.arithmetic.primality import is_prime


def factorial_valuation(n: int, p: int) -> int:
    """Return the exponent of the prime p in n!, using Legendre's formula.

    Args:
        n: A non-negative integer.
        p: A prime number.

    Raises:
        TypeError: If either argument is not an integer or is a boolean.
        ValueError: If n is negative or p is not prime.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if not isinstance(p, int) or isinstance(p, bool):
        raise TypeError("p must be an integer")

    if n < 0:
        raise ValueError("n must be a non-negative integer")

    if not is_prime(p):
        raise ValueError("p must be prime")

    result = 0

    while n:
        n //= p
        result += n

    return result
