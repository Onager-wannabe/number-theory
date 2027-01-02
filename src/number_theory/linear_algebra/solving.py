"""Exact solutions of linear systems over the rational numbers."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from number_theory.linear_algebra.elimination import matrix_kernel, matrix_rref
from number_theory.linear_algebra.matrices import RationalMatrix


@dataclass(frozen=True, slots=True)
class LinearSystemSolution:
    """Represent all solutions of a consistent rational linear system."""

    particular: tuple[Fraction, ...]
    kernel_basis: tuple[tuple[Fraction, ...], ...]


def matrix_solve(
    matrix: RationalMatrix,
    right_hand_side: tuple[int | Fraction, ...],
) -> LinearSystemSolution | None:
    """Solve A*x = b over the rational numbers.

    Return None if the system is inconsistent. Otherwise return one
    particular solution together with a basis for the kernel of A.
    """
    if not isinstance(matrix, RationalMatrix):
        raise TypeError("Input must be a RationalMatrix.")

    if not isinstance(right_hand_side, tuple):
        raise TypeError("Right-hand side must be a tuple.")

    if len(right_hand_side) != matrix.nrows:
        raise ValueError("Right-hand side length must equal the row count.")

    values: list[Fraction] = []

    for value in right_hand_side:
        if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
            raise TypeError("Right-hand side entries must be integers or Fractions.")
        values.append(Fraction(value))

    augmented = RationalMatrix(
        tuple((*matrix.entries[row], values[row]) for row in range(matrix.nrows)),
        ncols=matrix.ncols + 1,
    )

    reduced, pivots = matrix_rref(augmented)

    for row in range(matrix.nrows):
        if all(reduced.entries[row][column] == 0 for column in range(matrix.ncols)):
            if reduced.entries[row][matrix.ncols] != 0:
                return None

    particular = [Fraction(0) for _ in range(matrix.ncols)]

    for row, pivot_column in enumerate(pivots):
        if pivot_column == matrix.ncols:
            continue
        particular[pivot_column] = reduced.entries[row][matrix.ncols]

    return LinearSystemSolution(
        particular=tuple(particular),
        kernel_basis=matrix_kernel(matrix),
    )
