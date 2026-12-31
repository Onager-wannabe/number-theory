"""Quadratic number fields and their rings of integers."""

from __future__ import annotations

from fractions import Fraction
from math import isqrt

from number_theory.arithmetic.jacobi import jacobi_symbol
from number_theory.arithmetic.primality import is_prime


def is_squarefree(n: int) -> bool:
    """Return whether n is a square-free integer."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")

    n = abs(n)
    if n == 0:
        return False

    for p in range(2, isqrt(n) + 1):
        if n % (p * p) == 0:
            return False

    return True


def _validate_radicand(d: int) -> None:
    if isinstance(d, bool) or not isinstance(d, int):
        raise TypeError("d must be an integer.")
    if d in (0, 1) or not is_squarefree(d):
        raise ValueError("d must be square-free and different from 0 and 1.")


def quadratic_field_discriminant(d: int) -> int:
    """Return the discriminant of the quadratic field Q(sqrt(d))."""
    _validate_radicand(d)
    return d if d % 4 == 1 else 4 * d


def quadratic_field_integral_basis(d: int) -> tuple[str, str]:
    """Return symbolic descriptions of an integral basis of Q(sqrt(d))."""
    _validate_radicand(d)
    if d % 4 == 1:
        return ("1", "(1 + sqrt(d)) / 2")
    return ("1", "sqrt(d)")


def quadratic_field_conjugate(
    d: int, element: tuple[int | Fraction, int | Fraction]
) -> tuple[int | Fraction, int | Fraction]:
    """Return the algebraic conjugate of a + b*sqrt(d)."""
    _validate_radicand(d)
    a, b = _validate_element(element)
    return (a, -b)


def quadratic_field_trace(
    d: int, element: tuple[int | Fraction, int | Fraction]
) -> int | Fraction:
    """Return the field trace of a + b*sqrt(d)."""
    _validate_radicand(d)
    a, _ = _validate_element(element)
    return 2 * a


def quadratic_field_norm(
    d: int, element: tuple[int | Fraction, int | Fraction]
) -> int | Fraction:
    """Return the field norm of a + b*sqrt(d)."""
    _validate_radicand(d)
    a, b = _validate_element(element)
    return a * a - d * b * b


def quadratic_field_minimal_polynomial(
    d: int,
    element: tuple[int | Fraction, int | Fraction],
) -> tuple[Fraction, ...]:
    """Return the minimal polynomial over Q in ascending coefficient order."""
    _validate_radicand(d)
    a, b = _validate_element(element)

    if b == 0:
        return (Fraction(-a), Fraction(1))

    trace = quadratic_field_trace(d, element)
    norm = quadratic_field_norm(d, element)
    return (Fraction(norm), Fraction(-trace), Fraction(1))


def _validate_integral_element(element: tuple[int, int]) -> tuple[int, int]:
    if not isinstance(element, tuple) or len(element) != 2:
        raise TypeError("element must be a pair (x, y).")
    x, y = element
    if any(isinstance(value, bool) or not isinstance(value, int) for value in (x, y)):
        raise TypeError("integral element coefficients must be integers.")
    return x, y


def quadratic_integer_add(
    d: int, alpha: tuple[int, int], beta: tuple[int, int]
) -> tuple[int, int]:
    _validate_radicand(d)
    a, b = _validate_integral_element(alpha)
    c, e = _validate_integral_element(beta)
    return a + c, b + e


def quadratic_integer_multiply(
    d: int, alpha: tuple[int, int], beta: tuple[int, int]
) -> tuple[int, int]:
    _validate_radicand(d)
    a, b = _validate_integral_element(alpha)
    c, e = _validate_integral_element(beta)
    if d % 4 == 1:
        return a * c + ((d - 1) // 4) * b * e, a * e + b * c + b * e
    return a * c + d * b * e, a * e + b * c


def quadratic_integer_conjugate(d: int, element: tuple[int, int]) -> tuple[int, int]:
    _validate_radicand(d)
    x, y = _validate_integral_element(element)
    if d % 4 == 1:
        return x + y, -y
    return x, -y


def quadratic_integer_trace(d: int, element: tuple[int, int]) -> int:
    _validate_radicand(d)
    x, y = _validate_integral_element(element)
    if d % 4 == 1:
        return 2 * x + y
    return 2 * x


def quadratic_integer_norm(d: int, element: tuple[int, int]) -> int:
    _validate_radicand(d)
    x, y = _validate_integral_element(element)
    if d % 4 == 1:
        return x * x + x * y + ((1 - d) // 4) * y * y
    return x * x - d * y * y


def _validate_element(
    element: tuple[int | Fraction, int | Fraction],
) -> tuple[int | Fraction, int | Fraction]:
    if not isinstance(element, tuple) or len(element) != 2:
        raise TypeError("element must be a pair (a, b).")
    a, b = element
    for value in (a, b):
        if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
            raise TypeError(
                "element coefficients must be rational numbers (int or Fraction)."
            )
    return a, b


def quadratic_field_add(
    d: int,
    alpha: tuple[int | Fraction, int | Fraction],
    beta: tuple[int | Fraction, int | Fraction],
) -> tuple[int | Fraction, int | Fraction]:
    """Add two elements of Q(sqrt(d)) in rational power-basis coordinates."""
    _validate_radicand(d)
    a, b = _validate_element(alpha)
    c, e = _validate_element(beta)
    return a + c, b + e


def quadratic_field_multiply(
    d: int,
    alpha: tuple[int | Fraction, int | Fraction],
    beta: tuple[int | Fraction, int | Fraction],
) -> tuple[int | Fraction, int | Fraction]:
    """Multiply two elements of Q(sqrt(d)) in rational power-basis coordinates."""
    _validate_radicand(d)
    a, b = _validate_element(alpha)
    c, e = _validate_element(beta)
    return a * c + d * b * e, a * e + b * c


def quadratic_field_inverse(
    d: int,
    element: tuple[int | Fraction, int | Fraction],
) -> tuple[Fraction, Fraction]:
    """Return the exact multiplicative inverse in Q(sqrt(d))."""
    _validate_radicand(d)
    a, b = _validate_element(element)
    norm = a * a - d * b * b
    if norm == 0:
        raise ValueError("The zero element has no multiplicative inverse.")
    denominator = Fraction(norm)
    return Fraction(a) / denominator, Fraction(-b) / denominator


def quadratic_field_prime_splitting(d: int, p: int) -> str:
    """Classify a rational prime in the quadratic field Q(sqrt(d)).

    Return "ramified", "split", or "inert" according to the factorisation
    of the prime ideal (p) in the ring of integers.

    The classification is determined by the fundamental discriminant D:
    for odd p, the Kronecker symbol (D/p) is 0, 1, or -1 respectively.
    The prime p=2 is handled separately using D modulo 8.

    Raises:
        TypeError: If d or p is not an integer or is a boolean.
        ValueError: If d is not a valid radicand or p is not prime.
    """
    _validate_radicand(d)
    if isinstance(p, bool) or not isinstance(p, int):
        raise TypeError("p must be an integer.")
    if not is_prime(p):
        raise ValueError("p must be a positive prime.")

    discriminant = quadratic_field_discriminant(d)

    if p == 2:
        if discriminant % 2 == 0:
            return "ramified"
        return "split" if discriminant % 8 == 1 else "inert"

    symbol = jacobi_symbol(discriminant, p)
    if symbol == 0:
        return "ramified"
    return "split" if symbol == 1 else "inert"


def quadratic_field_is_integer(
    d: int, element: tuple[int | Fraction, int | Fraction]
) -> bool:
    """Return whether an exact quadratic-field element is an algebraic integer."""
    _validate_radicand(d)
    a, b = _validate_element(element)

    if d % 4 == 1:
        x, y = Fraction(a) - Fraction(b), 2 * Fraction(b)
    else:
        x, y = Fraction(a), Fraction(b)

    return x.denominator == 1 and y.denominator == 1


def quadratic_field_to_integer_basis(
    d: int, element: tuple[int | Fraction, int | Fraction]
) -> tuple[int, int]:
    """Convert power-basis coordinates to integral-basis coordinates.

    Raise ValueError if the field element is not an algebraic integer.
    """
    _validate_radicand(d)
    a, b = _validate_element(element)

    if d % 4 == 1:
        x, y = Fraction(a) - Fraction(b), 2 * Fraction(b)
    else:
        x, y = Fraction(a), Fraction(b)

    if x.denominator != 1 or y.denominator != 1:
        raise ValueError("The field element is not an algebraic integer.")
    return int(x), int(y)


def quadratic_integer_to_field_basis(
    d: int, element: tuple[int, int]
) -> tuple[Fraction, Fraction]:
    """Convert integral-basis coordinates to rational power-basis coordinates."""
    _validate_radicand(d)
    x, y = _validate_integral_element(element)

    if d % 4 == 1:
        return Fraction(x) + Fraction(y, 2), Fraction(y, 2)
    return Fraction(x), Fraction(y)


def quadratic_field_fundamental_unit(d: int) -> tuple[int, int]:
    """Return the fundamental unit in the integral basis (1, omega).

    The returned pair (a, b) represents a + b*omega, where
    omega = (1 + sqrt(d))/2 if d == 1 (mod 4), and omega = sqrt(d)
    otherwise.

    The unit is positive and greater than one under the positive real
    embedding. Its norm is either 1 or -1.
    """
    _validate_radicand(d)
    if d < 0:
        raise ValueError("d must be positive for a real quadratic field.")

    a0 = isqrt(d)
    m = 0
    denominator = 1
    coefficient = a0

    p_previous_previous, p_previous = 0, 1
    q_previous_previous, q_previous = 1, 0

    while True:
        for k in range(1, coefficient + 1):
            p = p_previous_previous + k * p_previous
            q = q_previous_previous + k * q_previous
            norm = p * p - d * q * q

            if d % 4 == 1:
                if norm in (-1, 1):
                    return p - q, 2 * q
                if norm in (-4, 4) and (p - q) % 2 == 0:
                    return (p - q) // 2, q
            elif norm in (-1, 1):
                return p, q

        p_previous_previous, p_previous = (
            p_previous,
            p_previous_previous + coefficient * p_previous,
        )
        q_previous_previous, q_previous = (
            q_previous,
            q_previous_previous + coefficient * q_previous,
        )

        m = denominator * coefficient - m
        denominator = (d - m * m) // denominator
        coefficient = (a0 + m) // denominator
