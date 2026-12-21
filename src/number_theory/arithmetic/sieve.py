"""Prime number generation algorithms."""

from __future__ import annotations


def sieve_of_eratosthenes(limit: int) -> list[int]:
    """Return all prime numbers up to and including limit.

    The implementation uses the Sieve of Eratosthenes.
    """
    if not isinstance(limit, int) or isinstance(limit, bool):
        raise TypeError("limit must be an integer")

    if limit < 2:
        return []

    is_prime = [True] * (limit + 1)
    is_prime[0] = False
    is_prime[1] = False

    divisor = 2
    while divisor * divisor <= limit:
        if is_prime[divisor]:
            for multiple in range(
                divisor * divisor,
                limit + 1,
                divisor,
            ):
                is_prime[multiple] = False

        divisor += 1

    return [number for number, prime in enumerate(is_prime) if prime]
