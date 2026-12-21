"""Jacobi symbol."""

from __future__ import annotations


def jacobi_symbol(a: int, n: int) -> int:
    """Return the Jacobi symbol (a/n).

    The denominator n must be a positive odd integer.

    Raises:
        TypeError: If either argument is not an integer or is a boolean.
        ValueError: If n is not a positive odd integer.
    """
    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError("a must be an integer")

    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if n <= 0 or n % 2 == 0:
        raise ValueError("n must be a positive odd integer")

    a %= n
    result = 1

    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result

        a, n = n, a

        if a % 4 == 3 and n % 4 == 3:
            result = -result

        a %= n

    return result if n == 1 else 0
