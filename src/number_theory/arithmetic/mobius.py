"""The Möbius function."""

from __future__ import annotations

from number_theory.arithmetic.factorisation import prime_factorisation


def mobius(n: int) -> int:
    """Return the value of the Möbius function at n.

    The function returns:
    - 1 if n is 1.
    - 0 if n is divisible by the square of a prime.
    - (-1)**k if n is a product of k distinct primes.

    Raises:
        TypeError: If n is not an integer or is a boolean.
        ValueError: If n is not positive.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if n < 1:
        raise ValueError("n must be a positive integer")

    factors = prime_factorisation(n)

    if any(exponent > 1 for exponent in factors.values()):
        return 0

    return (-1) ** len(factors)
