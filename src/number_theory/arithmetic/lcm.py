"""Least common multiple algorithms."""

from __future__ import annotations

from number_theory.arithmetic.gcd import _validate_integers, gcd_euclidean


def lcm(a: int, b: int) -> int:
    """Calculate the least common multiple of two integers.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        The non-negative least common multiple. Returns 0 if either
        argument is zero.

    Examples:
        >>> lcm(12, 18)
        36
        >>> lcm(-4, 6)
        12
        >>> lcm(42, 0)
        0
    """
    _validate_integers(a, b)

    if a == 0 or b == 0:
        return 0

    return abs((a // gcd_euclidean(a, b)) * b)
