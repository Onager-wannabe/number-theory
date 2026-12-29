"""Polynomial invariants over the rational numbers."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, lcm

from number_theory.arithmetic.polynomial_arithmetic import _polynomial_trim


def _normalise_polynomial(
    coefficients: tuple[int | Fraction, ...],
) -> list[Fraction]:
    if not isinstance(coefficients, tuple):
        raise TypeError("Polynomial coefficients must be provided as a tuple.")

    result = []
    for coefficient in coefficients:
        if isinstance(coefficient, bool) or not isinstance(
            coefficient, (int, Fraction)
        ):
            raise TypeError("Polynomial coefficients must be integers or Fractions.")
        result.append(Fraction(coefficient))

    return _polynomial_trim(result)


def _determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Compute a determinant by exact Gaussian elimination."""
    size = len(matrix)
    determinant = Fraction(1)

    for column in range(size):
        pivot_row = next(
            (row for row in range(column, size) if matrix[row][column] != 0),
            None,
        )

        if pivot_row is None:
            return Fraction(0)

        if pivot_row != column:
            matrix[column], matrix[pivot_row] = (
                matrix[pivot_row],
                matrix[column],
            )
            determinant = -determinant

        pivot = matrix[column][column]
        determinant *= pivot

        for row in range(column + 1, size):
            if matrix[row][column] == 0:
                continue

            factor = matrix[row][column] / pivot
            for index in range(column + 1, size):
                matrix[row][index] -= factor * matrix[column][index]
            matrix[row][column] = Fraction(0)

    return determinant


def _polynomial_resultant_determinant(
    f: tuple[int | Fraction, ...],
    g: tuple[int | Fraction, ...],
) -> Fraction:
    """Return the exact resultant of two rational polynomials.

    Coefficients are supplied in ascending order of degree.
    The empty tuple represents the zero polynomial.
    """
    first = _normalise_polynomial(f)
    second = _normalise_polynomial(g)

    if first == [Fraction(0)] or second == [Fraction(0)]:
        return Fraction(0)

    degree_f = len(first) - 1
    degree_g = len(second) - 1

    if degree_f == 0 and degree_g == 0:
        return Fraction(1)

    if degree_f == 0:
        return first[0] ** degree_g

    if degree_g == 0:
        return second[0] ** degree_f

    first_descending = first[::-1]
    second_descending = second[::-1]
    size = degree_f + degree_g

    matrix = [[Fraction(0) for _ in range(size)] for _ in range(size)]

    for row in range(degree_g):
        for index, coefficient in enumerate(first_descending):
            matrix[row][row + index] = coefficient

    for row in range(degree_f):
        for index, coefficient in enumerate(second_descending):
            matrix[degree_g + row][row + index] = coefficient

    return _determinant(matrix)


def _polynomial_resultant_subresultant(
    f: tuple[int | Fraction, ...],
    g: tuple[int | Fraction, ...],
) -> Fraction:
    """Return the exact rational resultant using integer subresultants."""
    first = _normalise_polynomial(f)
    second = _normalise_polynomial(g)

    if first == [Fraction(0)] or second == [Fraction(0)]:
        return Fraction(0)

    degree_f = len(first) - 1
    degree_g = len(second) - 1

    if degree_f == 0 and degree_g == 0:
        return Fraction(1)

    if degree_f == 0:
        return first[0] ** degree_g

    if degree_g == 0:
        return second[0] ** degree_f

    denominator_f = 1
    for coefficient in first:
        denominator_f = lcm(denominator_f, coefficient.denominator)

    denominator_g = 1
    for coefficient in second:
        denominator_g = lcm(denominator_g, coefficient.denominator)

    integer_f = [int(coefficient * denominator_f) for coefficient in first]
    integer_g = [int(coefficient * denominator_g) for coefficient in second]

    content_f = 0
    for coefficient in integer_f:
        content_f = gcd(content_f, abs(coefficient))

    content_g = 0
    for coefficient in integer_g:
        content_g = gcd(content_g, abs(coefficient))

    primitive_f = [coefficient // content_f for coefficient in integer_f]
    primitive_g = [coefficient // content_g for coefficient in integer_g]

    from number_theory.arithmetic.polynomial_arithmetic import (
        _polynomial_subresultants,
    )

    reversed_order = degree_f < degree_g
    sequence, scalars = _polynomial_subresultants(primitive_f, primitive_g)

    if len(sequence[-1]) > 1:
        integer_resultant = 0
    else:
        integer_resultant = scalars[-1]

    if reversed_order and (degree_f * degree_g) % 2:
        integer_resultant = -integer_resultant

    scale = Fraction(
        content_f**degree_g * content_g**degree_f,
        denominator_f**degree_g * denominator_g**degree_f,
    )
    return scale * integer_resultant


def polynomial_resultant(
    f: tuple[int | Fraction, ...],
    g: tuple[int | Fraction, ...],
) -> Fraction:
    """Return the exact resultant of two rational polynomials.

    Coefficients are supplied in ascending order of degree.
    The empty tuple represents the zero polynomial.
    """
    return _polynomial_resultant_subresultant(f, g)


def polynomial_discriminant(
    coefficients: tuple[int | Fraction, ...],
) -> Fraction:
    """Return the exact discriminant of a rational polynomial.

    Coefficients are supplied in ascending order of degree.
    The empty tuple represents the zero polynomial. The discriminant
    of the zero polynomial is defined as zero, while nonzero constants
    have discriminant one.
    """
    polynomial = _normalise_polynomial(coefficients)

    if polynomial == [Fraction(0)]:
        return Fraction(0)

    degree = len(polynomial) - 1
    if degree == 0:
        return Fraction(1)

    derivative = tuple(index * polynomial[index] for index in range(1, len(polynomial)))
    resultant = polynomial_resultant(tuple(polynomial), derivative)
    sign = -1 if (degree * (degree - 1) // 2) % 2 else 1

    return Fraction(sign) * resultant / polynomial[-1]
