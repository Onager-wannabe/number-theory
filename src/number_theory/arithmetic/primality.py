"""Primality testing algorithms."""

from __future__ import annotations

import secrets

from number_theory.arithmetic.gcd import gcd_euclidean
from number_theory.arithmetic.jacobi import jacobi_symbol

_SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

# This set of bases makes Miller-Rabin deterministic for n < 2**64.
_DETERMINISTIC_BASES_64 = (
    2,
    325,
    9375,
    28178,
    450775,
    9780504,
    1795265022,
)

_UINT64_LIMIT = 1 << 64


def _validate_integer(n: int, name: str = "n") -> None:
    """Validate an integer argument, excluding booleans."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(f"{name} must be an integer")


def _miller_rabin(n: int, bases: tuple[int, ...] | list[int]) -> bool:
    """Return whether n passes Miller-Rabin for all supplied bases."""
    d = n - 1
    s = 0

    while d % 2 == 0:
        d //= 2
        s += 1

    for base in bases:
        a = base % n

        if a in (0, 1):
            continue

        x = pow(a, d, n)

        if x in (1, n - 1):
            continue

        for _ in range(s - 1):
            x = pow(x, 2, n)

            if x == n - 1:
                break
        else:
            return False

    return True


def _passes_small_prime_checks(n: int) -> bool | None:
    """Return a result for small cases, or None if further testing is needed."""
    if n < 2:
        return False

    for prime in _SMALL_PRIMES:
        if n == prime:
            return True

        if n % prime == 0:
            return False

    return None


def is_prime(n: int) -> bool:
    """Return whether n is a prime number.

    The result is exact for integers of arbitrary size.

    Deterministic Miller-Rabin is used for n < 2**64. Larger integers
    are checked using exact trial division.
    """
    _validate_integer(n)

    small_result = _passes_small_prime_checks(n)

    if small_result is not None:
        return small_result

    if n < _UINT64_LIMIT:
        return _miller_rabin(n, _DETERMINISTIC_BASES_64)

    divisor = 41

    while divisor * divisor <= n:
        if n % divisor == 0:
            return False

        divisor += 2

    return True


def is_probable_prime(n: int, rounds: int = 40) -> bool:
    """Return whether n is probably prime using Miller-Rabin.

    A False result proves that n is composite. A True result is
    probabilistic, with a false-positive probability of at most
    4**(-rounds) for composite odd integers, assuming independent,
    uniformly selected bases.

    Args:
        n: Integer to test.
        rounds: Number of independent Miller-Rabin rounds. Must be positive.

    Raises:
        TypeError: If n or rounds is not an integer, or is a boolean.
        ValueError: If rounds is not positive.
    """
    _validate_integer(n)
    _validate_integer(rounds, "rounds")

    if rounds < 1:
        raise ValueError("rounds must be a positive integer")

    small_result = _passes_small_prime_checks(n)

    if small_result is not None:
        return small_result

    bases = [secrets.randbelow(n - 3) + 2 for _ in range(rounds)]

    return _miller_rabin(n, bases)


def is_probable_prime_solovay_strassen(n: int, rounds: int = 40) -> bool:
    """Return whether n is probably prime using Solovay-Strassen.

    A False result proves that n is composite. A True result is
    probabilistic, with a false-positive probability of at most
    2**(-rounds) for composite odd integers, assuming independent,
    uniformly selected bases.

    Args:
        n: Integer to test.
        rounds: Number of independent rounds. Must be positive.

    Raises:
        TypeError: If n or rounds is not an integer, or is a boolean.
        ValueError: If rounds is not positive.
    """
    _validate_integer(n)
    _validate_integer(rounds, "rounds")

    if rounds < 1:
        raise ValueError("rounds must be a positive integer")

    small_result = _passes_small_prime_checks(n)

    if small_result is not None:
        return small_result

    for _ in range(rounds):
        a = secrets.randbelow(n - 2) + 2

        if gcd_euclidean(a, n) != 1:
            return False

        jacobi = jacobi_symbol(a, n)
        residue = pow(a, (n - 1) // 2, n)

        if residue != jacobi % n:
            return False

    return True
