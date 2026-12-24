"""Prime-adic valuations."""

from __future__ import annotations

from number_theory.arithmetic.primality import is_prime


def p_adic_valuation(n: int, p: int) -> int:
    """Return the exponent of the prime p in the factorisation of n.

    The function returns the largest non-negative integer k such that
    p**k divides n. The sign of n does not affect the result.

    Args:
        n: A non-zero integer.
        p: A prime number.

    Raises:
        TypeError: If either argument is not an integer or is a boolean.
        ValueError: If n is zero or p is not prime.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if not isinstance(p, int) or isinstance(p, bool):
        raise TypeError("p must be an integer")

    if n == 0:
        raise ValueError("n must be non-zero")

    if not is_prime(p):
        raise ValueError("p must be prime")

    n = abs(n)
    valuation = 0

    while n % p == 0:
        n //= p
        valuation += 1

    return valuation
