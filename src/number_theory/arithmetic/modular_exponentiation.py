"""Modular exponentiation algorithms."""

from __future__ import annotations


def modular_pow(base: int, exponent: int, modulus: int) -> int:
    """Calculate modular exponentiation using binary exponentiation.

    Calculate base**exponent modulo modulus without constructing
    the potentially very large intermediate power.

    Args:
        base: The integer base.
        exponent: The non-negative integer exponent.
        modulus: The positive modulus.

    Returns:
        The result in the range [0, modulus).

    Raises:
        TypeError: If an argument is not an integer.
        ValueError: If the exponent is negative or the modulus
            is not positive.

    Examples:
        >>> modular_pow(2, 10, 1000)
        24
        >>> modular_pow(3, 0, 11)
        1
        >>> modular_pow(-2, 5, 13)
        7
    """
    if not isinstance(base, int) or isinstance(base, bool):
        raise TypeError("base must be an integer")

    if not isinstance(exponent, int) or isinstance(exponent, bool):
        raise TypeError("exponent must be an integer")

    if not isinstance(modulus, int) or isinstance(modulus, bool):
        raise TypeError("modulus must be an integer")

    if exponent < 0:
        raise ValueError("exponent must be non-negative")

    if modulus <= 0:
        raise ValueError("modulus must be positive")

    result = 1 % modulus
    base %= modulus

    while exponent > 0:
        if exponent & 1:
            result = (result * base) % modulus

        base = (base * base) % modulus
        exponent >>= 1

    return result
