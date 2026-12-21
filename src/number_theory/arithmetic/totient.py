"""Euler's totient function."""

from __future__ import annotations

from number_theory.arithmetic.factorisation import prime_factorisation


def euler_totient(n: int) -> int:
    """Return Euler's totient function evaluated at n.

    The function counts the positive integers up to n that are
    relatively prime to n.

    Raises:
        TypeError: If n is not an integer or is a boolean.
        ValueError: If n is not positive.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if n < 1:
        raise ValueError("n must be a positive integer")

    result = n

    for prime in prime_factorisation(n):
        result -= result // prime

    return result
