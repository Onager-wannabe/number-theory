"""Carmichael's lambda function."""

from __future__ import annotations

from number_theory.arithmetic.factorisation import prime_factorisation
from number_theory.arithmetic.lcm import lcm


def _prime_power_lambda(prime: int, exponent: int) -> int:
    """Return Carmichael's lambda function for a prime power."""
    if prime == 2:
        if exponent == 1:
            return 1
        if exponent == 2:
            return 2
        return 2 ** (exponent - 2)

    return prime ** (exponent - 1) * (prime - 1)


def carmichael_lambda(n: int) -> int:
    """Return Carmichael's lambda function evaluated at n.

    The value is the smallest positive integer m such that

        a**m == 1 (mod n)

    for every integer a coprime to n.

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
        prime_power_value = _prime_power_lambda(prime, exponent)
        result = lcm(result, prime_power_value)

    return result
