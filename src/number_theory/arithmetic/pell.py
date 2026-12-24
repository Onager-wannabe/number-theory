"""Pell equations and continued fractions of square roots."""

from __future__ import annotations

from math import isqrt


def _validate_d(d: int) -> None:
    if isinstance(d, bool) or not isinstance(d, int):
        raise TypeError("d must be an integer.")
    if d <= 0:
        raise ValueError("d must be positive.")
    if isqrt(d) ** 2 == d:
        raise ValueError("d must not be a perfect square.")


def continued_fraction_sqrt(d: int) -> tuple[int, list[int]]:
    """Return the continued fraction of sqrt(d) as (a0, period).

    The period contains the repeating coefficients after the initial
    integer part a0.
    """
    _validate_d(d)

    a0 = isqrt(d)
    m = 0
    denominator = 1
    a = a0
    period: list[int] = []

    while True:
        m = denominator * a - m
        denominator = (d - m * m) // denominator
        a = (a0 + m) // denominator
        period.append(a)

        if a == 2 * a0:
            break

    return a0, period


def pell_fundamental_solution(d: int) -> tuple[int, int]:
    """Return the fundamental positive solution (x, y) of x² - d*y² = 1."""
    a0, period = continued_fraction_sqrt(d)
    period_length = len(period)
    target_index = (
        period_length - 1 if period_length % 2 == 0 else 2 * period_length - 1
    )

    p_previous_previous, p_previous = 0, 1
    q_previous_previous, q_previous = 1, 0

    for index in range(target_index + 1):
        coefficient = a0 if index == 0 else period[(index - 1) % period_length]
        p = coefficient * p_previous + p_previous_previous
        q = coefficient * q_previous + q_previous_previous

        p_previous_previous, p_previous = p_previous, p
        q_previous_previous, q_previous = q_previous, q

    return p_previous, q_previous


def pell_solutions(d: int, count: int) -> list[tuple[int, int]]:
    """Return the first count positive solutions of x² - d*y² = 1."""
    _validate_d(d)

    if isinstance(count, bool) or not isinstance(count, int):
        raise TypeError("count must be an integer.")
    if count < 0:
        raise ValueError("count must be non-negative.")

    if count == 0:
        return []

    x1, y1 = pell_fundamental_solution(d)
    solutions = []
    x, y = 1, 0

    for _ in range(count):
        x, y = x * x1 + d * y * y1, x * y1 + y * x1
        solutions.append((x, y))

    return solutions
