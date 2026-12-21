"""The divisor-counting function."""

from __future__ import annotations

from number_theory.arithmetic.factorisation import prime_factorisation


def tau(n: int) -> int:
    """Return the number of positive divisors of n.

    Uses the prime factorisation formula:

        tau(n) = product(a + 1)

    for each prime power p**a in the factorisation of n.

    Raises:
        TypeError: If n is not an integer or is a boolean.
        ValueError: If n is not positive.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if n < 1:
        raise ValueError("n must be a positive integer")

    factors = prime_factorisation(n)

    result = 1
    for exponent in factors.values():
        result *= exponent + 1

    return result
