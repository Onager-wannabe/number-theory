"""Prime factorisation algorithms."""

from __future__ import annotations


def prime_factorisation(n: int) -> dict[int, int]:
    """Return the prime factorisation of an integer.

    The result maps each prime factor to its exponent.
    Negative integers are factorised using their absolute value.

    Raises:
        TypeError: If n is not an integer or is a boolean.
        ValueError: If n is zero.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if n == 0:
        raise ValueError("zero has no prime factorisation")

    remaining = abs(n)
    factors: dict[int, int] = {}

    while remaining % 2 == 0 and remaining > 1:
        factors[2] = factors.get(2, 0) + 1
        remaining //= 2

    divisor = 3

    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            remaining //= divisor

        divisor += 2

    if remaining > 1:
        factors[remaining] = factors.get(remaining, 0) + 1

    return factors
