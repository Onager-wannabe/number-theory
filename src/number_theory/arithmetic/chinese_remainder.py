"""Chinese Remainder Theorem algorithms."""

from __future__ import annotations

from collections.abc import Sequence

from number_theory.arithmetic.gcd import extended_gcd


def chinese_remainder_theorem(
    remainders: Sequence[int],
    moduli: Sequence[int],
) -> tuple[int, int]:
    """Solve a system of congruences using the generalised CRT.

    The moduli do not need to be pairwise coprime.

    Args:
        remainders: The remainders of the congruences.
        moduli: The positive moduli of the congruences.

    Returns:
        A tuple (solution, combined_modulus), where solution is the
        smallest non-negative solution and combined_modulus is the
        least common multiple of all moduli.

    Raises:
        TypeError: If either argument is not a sequence of integers.
        ValueError: If the sequences are empty, have different lengths,
            contain non-positive moduli, or describe an inconsistent
            system.

    Examples:
        >>> chinese_remainder_theorem([2, 3], [3, 5])
        (8, 15)
        >>> chinese_remainder_theorem([2, 5], [6, 9])
        (14, 18)
    """
    if not isinstance(remainders, Sequence) or isinstance(remainders, (str, bytes)):
        raise TypeError("remainders must be a sequence of integers")

    if not isinstance(moduli, Sequence) or isinstance(moduli, (str, bytes)):
        raise TypeError("moduli must be a sequence of integers")

    if not remainders or not moduli:
        raise ValueError("remainders and moduli must not be empty")

    if len(remainders) != len(moduli):
        raise ValueError("remainders and moduli must have the same length")

    for remainder in remainders:
        if not isinstance(remainder, int) or isinstance(remainder, bool):
            raise TypeError("all remainders must be integers")

    for modulus in moduli:
        if not isinstance(modulus, int) or isinstance(modulus, bool):
            raise TypeError("all moduli must be integers")
        if modulus <= 0:
            raise ValueError("all moduli must be positive")

    solution = remainders[0] % moduli[0]
    combined_modulus = moduli[0]

    for remainder, modulus in zip(remainders[1:], moduli[1:], strict=True):
        remainder %= modulus

        gcd, coefficient, _ = extended_gcd(combined_modulus, modulus)
        difference = remainder - solution

        if difference % gcd != 0:
            raise ValueError("the system of congruences has no solution")

        reduced_modulus = modulus // gcd

        if reduced_modulus == 1:
            multiplier = 0
        else:
            multiplier = ((difference // gcd) * coefficient) % reduced_modulus

        solution += combined_modulus * multiplier
        combined_modulus *= reduced_modulus
        solution %= combined_modulus

    return solution, combined_modulus
