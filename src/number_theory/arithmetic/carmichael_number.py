"""Carmichael number detection using Korselt's criterion."""

from __future__ import annotations

from number_theory.arithmetic.factorisation import prime_factorisation


def is_carmichael_number(n: int) -> bool:
    """Return whether n is a Carmichael number.

    Korselt's criterion states that n is a Carmichael number if and only if:
    - n is composite and square-free;
    - p - 1 divides n - 1 for every prime factor p of n.

    Args:
        n: Integer to test.

    Raises:
        TypeError: If n is not an integer or is a boolean.

    Returns:
        True if n is a Carmichael number, otherwise False.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if n < 2:
        return False

    factors = prime_factorisation(n)

    if len(factors) < 2:
        return False

    if any(exponent != 1 for exponent in factors.values()):
        return False

    return all((n - 1) % (prime - 1) == 0 for prime in factors)
