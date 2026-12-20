"""Greatest common divisor algorithms."""

from __future__ import annotations


def _validate_integers(a: int, b: int) -> None:
    """Validate that both arguments are integers."""
    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError("a must be an integer")

    if not isinstance(b, int) or isinstance(b, bool):
        raise TypeError("b must be an integer")


def gcd_euclidean(a: int, b: int) -> int:
    """Calculate the greatest common divisor using Euclid's algorithm.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        The non-negative greatest common divisor.

    Examples:
        >>> gcd_euclidean(252, 105)
        21
        >>> gcd_euclidean(-48, 18)
        6
        >>> gcd_euclidean(42, 0)
        42
    """
    _validate_integers(a, b)

    a, b = abs(a), abs(b)

    while b:
        a, b = b, a % b

    return a


def gcd_recursive(a: int, b: int) -> int:
    """Calculate the greatest common divisor recursively.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        The non-negative greatest common divisor.
    """
    _validate_integers(a, b)

    a, b = abs(a), abs(b)

    if b == 0:
        return a

    return gcd_recursive(b, a % b)


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Calculate the GCD and Bézout coefficients.

    Returns:
        A tuple (g, x, y) satisfying:

            a*x + b*y = g = gcd(a, b)

        The convention for (0, 0) is (0, 0, 0).
    """
    _validate_integers(a, b)

    if a == 0 and b == 0:
        return 0, 0, 0

    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1

    while r != 0:
        quotient = old_r // r

        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t

    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t

    return old_r, old_s, old_t
