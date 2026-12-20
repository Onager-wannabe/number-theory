"""Modular arithmetic algorithms."""

from __future__ import annotations

from number_theory.arithmetic.gcd import extended_gcd


def mod_inverse(a: int, modulus: int) -> int:
    """Calculate the modular multiplicative inverse of an integer.

    Args:
        a: The integer whose inverse is sought.
        modulus: The positive modulus.

    Returns:
        The modular inverse in the range [0, modulus).

    Raises:
        TypeError: If either argument is not an integer.
        ValueError: If the modulus is not positive or the inverse
            does not exist.

    Examples:
        >>> mod_inverse(3, 11)
        4
        >>> mod_inverse(7, 26)
        15
        >>> mod_inverse(-3, 11)
        7
    """
    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError("a must be an integer")

    if not isinstance(modulus, int) or isinstance(modulus, bool):
        raise TypeError("modulus must be an integer")

    if modulus <= 0:
        raise ValueError("modulus must be positive")

    gcd, x, _ = extended_gcd(a, modulus)

    if gcd != 1:
        raise ValueError(
            f"modular inverse does not exist for a={a} and modulus={modulus}"
        )

    return x % modulus
