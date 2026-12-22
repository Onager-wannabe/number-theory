"""Multiplicative orders and primitive roots modulo an integer."""

from math import gcd

from .carmichael import carmichael_lambda
from .factorisation import prime_factorisation
from .modular_exponentiation import modular_pow
from .totient import euler_totient


def multiplicative_order(a: int, modulus: int) -> int:
    """Return the multiplicative order of a modulo modulus.

    The multiplicative order is the smallest positive integer k such that
    a**k is congruent to 1 modulo modulus.

    Args:
        a: The integer whose multiplicative order is to be calculated.
        modulus: The modulus, which must be at least 2.

    Returns:
        The multiplicative order of a modulo modulus.

    Raises:
        TypeError: If either argument is not an integer or is a boolean.
        ValueError: If the modulus is less than 2 or a is not coprime
            to the modulus.
    """
    if isinstance(a, bool) or not isinstance(a, int):
        raise TypeError("a must be an integer.")

    if isinstance(modulus, bool) or not isinstance(modulus, int):
        raise TypeError("modulus must be an integer.")

    if modulus < 2:
        raise ValueError("modulus must be at least 2.")

    if gcd(a, modulus) != 1:
        raise ValueError("a and modulus must be coprime.")

    order = carmichael_lambda(modulus)

    for prime in prime_factorisation(order):
        while order % prime == 0:
            candidate = order // prime

            if modular_pow(a, candidate, modulus) != 1:
                break

            order = candidate

    return order


def is_primitive_root(a: int, modulus: int) -> bool:
    """Return whether a is a primitive root modulo modulus.

    A primitive root modulo n is an element whose multiplicative order
    is equal to Euler's totient phi(n).

    Non-coprime values of a return False.

    Args:
        a: The candidate primitive root.
        modulus: The modulus, which must be at least 2.

    Returns:
        True if a is a primitive root modulo modulus, otherwise False.

    Raises:
        TypeError: If either argument is not an integer or is a boolean.
        ValueError: If the modulus is less than 2.
    """
    if isinstance(a, bool) or not isinstance(a, int):
        raise TypeError("a must be an integer.")

    if isinstance(modulus, bool) or not isinstance(modulus, int):
        raise TypeError("modulus must be an integer.")

    if modulus < 2:
        raise ValueError("modulus must be at least 2.")

    if gcd(a, modulus) != 1:
        return False

    return multiplicative_order(a, modulus) == euler_totient(modulus)


def primitive_roots(modulus: int) -> list[int]:
    """Return all primitive roots modulo modulus in ascending order.

    Primitive roots exist precisely when the modulus is 2, 4, an odd
    prime power, or twice an odd prime power.

    Args:
        modulus: The modulus, which must be at least 2.

    Returns:
        A sorted list of all primitive roots in the range
        1 <= a < modulus. Returns an empty list if no primitive roots
        exist.

    Raises:
        TypeError: If modulus is not an integer or is a boolean.
        ValueError: If modulus is less than 2.
    """
    if isinstance(modulus, bool) or not isinstance(modulus, int):
        raise TypeError("modulus must be an integer.")

    if modulus < 2:
        raise ValueError("modulus must be at least 2.")

    if modulus == 2:
        return [1]

    if modulus == 4:
        return [3]

    factors = prime_factorisation(modulus)
    odd_factors = {prime: exponent for prime, exponent in factors.items() if prime != 2}

    if len(odd_factors) != 1 or factors.get(2, 0) > 1:
        return []

    phi = euler_totient(modulus)

    generator = next(
        (
            candidate
            for candidate in range(2, modulus)
            if is_primitive_root(candidate, modulus)
        ),
        None,
    )

    if generator is None:
        return []

    return sorted(
        modular_pow(generator, exponent, modulus)
        for exponent in range(1, phi + 1)
        if gcd(exponent, phi) == 1
    )
