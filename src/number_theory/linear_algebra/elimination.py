"""Exact Gaussian elimination over the rational numbers."""

from __future__ import annotations

from fractions import Fraction

from number_theory.linear_algebra.matrices import RationalMatrix


def matrix_rref(
    matrix: RationalMatrix,
) -> tuple[RationalMatrix, tuple[int, ...]]:
    """Return the reduced row-echelon form and pivot column indices.

    The input matrix is not modified. All calculations are exact.
    """
    if not isinstance(matrix, RationalMatrix):
        raise TypeError("Input must be a RationalMatrix.")

    rows = [list(row) for row in matrix.entries]
    pivot_columns: list[int] = []
    pivot_row = 0

    for column in range(matrix.ncols):
        if pivot_row >= matrix.nrows:
            break

        selected_row = next(
            (row for row in range(pivot_row, matrix.nrows) if rows[row][column] != 0),
            None,
        )

        if selected_row is None:
            continue

        rows[pivot_row], rows[selected_row] = (
            rows[selected_row],
            rows[pivot_row],
        )

        pivot = rows[pivot_row][column]
        rows[pivot_row] = [value / pivot for value in rows[pivot_row]]

        for row in range(matrix.nrows):
            if row == pivot_row:
                continue

            factor = rows[row][column]
            if factor == 0:
                continue

            rows[row] = [
                rows[row][j] - factor * rows[pivot_row][j] for j in range(matrix.ncols)
            ]

        pivot_columns.append(column)
        pivot_row += 1

    return RationalMatrix(rows, ncols=matrix.ncols), tuple(pivot_columns)


def matrix_rank(matrix: RationalMatrix) -> int:
    """Return the rank of a rational matrix."""
    _, pivot_columns = matrix_rref(matrix)
    return len(pivot_columns)


def matrix_determinant(matrix: RationalMatrix) -> Fraction:
    """Return the exact determinant of a square rational matrix.

    The input matrix is not modified. The determinant of the empty
    zero-by-zero matrix is defined as one.
    """
    if not isinstance(matrix, RationalMatrix):
        raise TypeError("Input must be a RationalMatrix.")

    if matrix.nrows != matrix.ncols:
        raise ValueError("Determinant requires a square matrix.")

    rows = [list(row) for row in matrix.entries]
    determinant = Fraction(1)

    for column in range(matrix.ncols):
        pivot_row = next(
            (row for row in range(column, matrix.nrows) if rows[row][column] != 0),
            None,
        )

        if pivot_row is None:
            return Fraction(0)

        if pivot_row != column:
            rows[column], rows[pivot_row] = rows[pivot_row], rows[column]
            determinant = -determinant

        pivot = rows[column][column]
        determinant *= pivot

        for row in range(column + 1, matrix.nrows):
            if rows[row][column] == 0:
                continue

            factor = rows[row][column] / pivot
            for index in range(column + 1, matrix.ncols):
                rows[row][index] -= factor * rows[column][index]
            rows[row][column] = Fraction(0)

    return determinant


def matrix_inverse(matrix: RationalMatrix) -> RationalMatrix | None:
    """Return the exact inverse of a square rational matrix.

    Return None if the matrix is singular. The input is not modified.
    The inverse of the empty zero-by-zero matrix is the empty matrix.
    """
    if not isinstance(matrix, RationalMatrix):
        raise TypeError("Input must be a RationalMatrix.")

    if matrix.nrows != matrix.ncols:
        raise ValueError("Inverse requires a square matrix.")

    size = matrix.nrows
    rows = [
        list(matrix.entries[row])
        + [Fraction(int(row == column)) for column in range(size)]
        for row in range(size)
    ]

    for column in range(size):
        pivot_row = next(
            (row for row in range(column, size) if rows[row][column] != 0),
            None,
        )

        if pivot_row is None:
            return None

        rows[column], rows[pivot_row] = rows[pivot_row], rows[column]

        pivot = rows[column][column]
        rows[column] = [value / pivot for value in rows[column]]

        for row in range(size):
            if row == column:
                continue

            factor = rows[row][column]
            if factor == 0:
                continue

            rows[row] = [
                rows[row][index] - factor * rows[column][index]
                for index in range(2 * size)
            ]

    return RationalMatrix(
        tuple(tuple(row[size:]) for row in rows),
        ncols=size,
    )


def matrix_kernel(
    matrix: RationalMatrix,
) -> tuple[tuple[Fraction, ...], ...]:
    """Return a basis for the kernel of a rational matrix.

    Each basis vector is represented as a tuple of Fractions.
    The returned basis is derived from the reduced row-echelon form.
    """
    reduced, pivot_columns = matrix_rref(matrix)
    free_columns = tuple(
        column for column in range(matrix.ncols) if column not in pivot_columns
    )

    basis: list[tuple[Fraction, ...]] = []

    for free_column in free_columns:
        vector = [Fraction(0) for _ in range(matrix.ncols)]
        vector[free_column] = Fraction(1)

        for pivot_row, pivot_column in enumerate(pivot_columns):
            vector[pivot_column] = -reduced.entries[pivot_row][free_column]

        basis.append(tuple(vector))

    return tuple(basis)
