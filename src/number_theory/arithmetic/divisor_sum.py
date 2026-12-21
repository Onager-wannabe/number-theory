"""The sum-of-divisors function."""

from __future__ import annotations

from number_theory.arithmetic.factorisation import prime_factorisation


def sigma(n: int) -> int:
    """Return the sum of the positive divisors of n.

    Uses the prime factorisation formula:

        sigma(n) = product((p**(a + 1) - 1) // (p - 1))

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
    for prime, exponent in factors.items():
        result *= (prime ** (exponent + 1) - 1) // (prime - 1)

    return result
