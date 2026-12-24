"""Diophantine equations."""

from __future__ import annotations

from number_theory.arithmetic.gcd import extended_gcd


def solve_linear_diophantine(a: int, b: int, c: int) -> tuple[int, int] | None:
    """Find an integer solution to a*x + b*y = c.

    Returns one solution (x, y), or None if no integer solution exists.
    All solutions can be obtained from the returned solution using

        x = x0 + (b // g) * t
        y = y0 - (a // g) * t

    for any integer t, where g = gcd(a, b).

    The convention for a = b = c = 0 is to return (0, 0).

    Args:
        a: Coefficient of x.
        b: Coefficient of y.
        c: Right-hand side.

    Raises:
        TypeError: If an argument is not an integer or is a boolean.
    """
    for name, value in (("a", a), ("b", b), ("c", c)):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{name} must be an integer")

    if a == 0 and b == 0:
        return (0, 0) if c == 0 else None

    g, u, v = extended_gcd(a, b)

    if c % g != 0:
        return None

    factor = c // g
    return u * factor, v * factor
