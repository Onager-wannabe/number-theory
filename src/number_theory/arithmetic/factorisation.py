"""Prime factorisation algorithms."""

from __future__ import annotations

from math import gcd
from random import Random

from number_theory.arithmetic.primality import (
    is_prime,
    is_probable_prime,
)

_SMALL_PRIMES = (
    2,
    3,
    5,
    7,
    11,
    13,
    17,
    19,
    23,
    29,
    31,
    37,
)
_UINT64_LIMIT = 1 << 64
_TRIAL_DIVISION_LIMIT = 1_000_000_000


def _trial_factorisation(n: int) -> dict[int, int]:
    """Factorise a small positive integer using trial division."""
    factors: dict[int, int] = {}

    while n % 2 == 0:
        factors[2] = factors.get(2, 0) + 1
        n //= 2

    divisor = 3

    while divisor * divisor <= n:
        while n % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            n //= divisor

        divisor += 2

    if n > 1:
        factors[n] = factors.get(n, 0) + 1

    return factors


def _fermat_factorisation(
    n: int,
    max_iterations: int = 10,
) -> int | None:
    """Try to find a factor using bounded Fermat factorisation."""
    from math import isqrt

    if n % 2 == 0:
        return 2

    a = isqrt(n)

    if a * a < n:
        a += 1

    for _ in range(max_iterations):
        difference = a * a - n
        b = isqrt(difference)

        if b * b == difference:
            factor = a - b

            if 1 < factor < n:
                return factor

        a += 1

    return None


def _is_prime_for_factorisation(n: int) -> bool:
    """Test primality efficiently while preserving exact classification."""
    if n < _UINT64_LIMIT:
        return is_prime(n)

    if not is_probable_prime(n, rounds=40):
        return False

    return is_prime(n)


def _pollard_brent(
    n: int,
    block_size: int = 128,
    max_steps: int = 250_000,
    max_attempts: int = 10,
) -> int:
    """Return a non-trivial factor of an odd composite integer."""
    parameters = {
        "n": n,
        "block_size": block_size,
        "max_steps": max_steps,
        "max_attempts": max_attempts,
    }

    for name, value in parameters.items():
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{name} must be an integer")

    if n < 2:
        raise ValueError("n must be greater than or equal to 2")

    for name in ("block_size", "max_steps", "max_attempts"):
        if parameters[name] < 1:
            raise ValueError(f"{name} must be positive")

    if n % 2 == 0:
        return 2

    if n % 3 == 0:
        return 3

    rng = Random(2026)

    for _ in range(max_attempts):
        y = rng.randrange(1, n)
        c = rng.randrange(1, n)

        g = 1
        r = 1
        steps = 0
        x = 0
        ys = 0

        while g == 1 and steps < max_steps:
            x = y

            for _ in range(min(r, max_steps - steps)):
                y = (y * y + c) % n
                steps += 1

            k = 0

            while k < r and g == 1 and steps < max_steps:
                ys = y
                q = 1
                limit = min(block_size, r - k, max_steps - steps)

                for _ in range(limit):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                    steps += 1

                g = gcd(q, n)
                k += limit

            r *= 2

        if g == n:
            while steps < max_steps:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
                steps += 1

                if g > 1:
                    break

        if 1 < g < n:
            return g

    raise ArithmeticError(
        f"Pollard-Brent failed to find a factor after {max_attempts} attempts"
    )


def _factorise_recursive(n: int, factors: dict[int, int]) -> None:
    """Recursively factorise a composite integer."""
    if n == 1:
        return

    if _is_prime_for_factorisation(n):
        factors[n] = factors.get(n, 0) + 1
        return

    divisor = _fermat_factorisation(n)

    if divisor is None:
        divisor = _pollard_brent(n)

    _factorise_recursive(divisor, factors)
    _factorise_recursive(n // divisor, factors)


def prime_factorisation(n: int) -> dict[int, int]:
    """Return the prime factorisation of an integer.

    The result maps each prime factor to its exponent.
    Negative integers are factorised using their absolute value.

    Raises:
        TypeError: If n is not an integer or is a boolean.
        ValueError: If n is zero.
        ArithmeticError: If Pollard-Brent fails to find a factor within
            its configured attempt limit.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if n == 0:
        raise ValueError("zero has no prime factorisation")

    remaining = abs(n)

    if remaining <= 1:
        return {}

    if remaining < _UINT64_LIMIT and is_prime(remaining):
        return {remaining: 1}

    if remaining <= _TRIAL_DIVISION_LIMIT:
        return _trial_factorisation(remaining)

    factors: dict[int, int] = {}

    for prime in _SMALL_PRIMES:
        while remaining % prime == 0:
            factors[prime] = factors.get(prime, 0) + 1
            remaining //= prime

    if remaining > 1:
        _factorise_recursive(remaining, factors)

    return dict(sorted(factors.items()))
