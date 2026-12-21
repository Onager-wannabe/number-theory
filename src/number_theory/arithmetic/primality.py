"""Primality testing algorithms."""

from __future__ import annotations


def is_prime(n: int) -> bool:
    """Return whether n is a prime number.

    A prime number is an integer greater than one whose only positive
    divisors are one and itself.

    This implementation uses trial division.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if n < 2:
        return False

    if n == 2:
        return True

    if n % 2 == 0:
        return False

    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2

    return True
