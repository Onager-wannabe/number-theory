"""Tests for exact Gaussian elimination."""

from fractions import Fraction

import pytest

from number_theory.linear_algebra import RationalMatrix
from number_theory.linear_algebra.elimination import (
    matrix_kernel,
    matrix_rank,
    matrix_rref,
)


@pytest.mark.parametrize(
    ("rows", "expected", "pivots"),
    [
        (
            ((1, 2), (3, 4)),
            ((1, 0), (0, 1)),
            (0, 1),
        ),
        (
            ((1, 2, 3), (2, 4, 6)),
            ((1, 2, 3), (0, 0, 0)),
            (0,),
        ),
        (
            ((0, 2, 4), (0, 1, 3)),
            ((0, 1, 0), (0, 0, 1)),
            (1, 2),
        ),
        (
            ((1, 2), (2, 4), (3, 6)),
            ((1, 2), (0, 0), (0, 0)),
            (0,),
        ),
        (
            ((0, 0), (0, 0)),
            ((0, 0), (0, 0)),
            (),
        ),
        (
            ((1, 2, 3), (0, 1, 1)),
            ((1, 0, 1), (0, 1, 1)),
            (0, 1),
        ),
    ],
)
def test_matrix_rref(rows, expected, pivots):
    matrix = RationalMatrix(rows)

    reduced, actual_pivots = matrix_rref(matrix)

    assert reduced == RationalMatrix(expected)
    assert actual_pivots == pivots


def test_matrix_rref_uses_exact_fraction_arithmetic():
    matrix = RationalMatrix(
        (
            (1, 2),
            (3, 7),
        )
    )

    reduced, pivots = matrix_rref(matrix)

    assert reduced == RationalMatrix(
        (
            (1, 0),
            (0, 1),
        )
    )
    assert pivots == (0, 1)


def test_matrix_rref_does_not_modify_input():
    matrix = RationalMatrix(((1, 2), (3, 4)))
    original_entries = matrix.entries

    matrix_rref(matrix)

    assert matrix.entries == original_entries


def test_matrix_rref_empty_matrix():
    matrix = RationalMatrix(())

    reduced, pivots = matrix_rref(matrix)

    assert reduced.shape == (0, 0)
    assert pivots == ()


def test_matrix_rref_zero_column_matrix():
    matrix = RationalMatrix(((), ()))

    reduced, pivots = matrix_rref(matrix)

    assert reduced.shape == (2, 0)
    assert pivots == ()


def test_matrix_rref_zero_row_matrix():
    matrix = RationalMatrix((), ncols=3)

    reduced, pivots = matrix_rref(matrix)

    assert reduced.shape == (0, 3)
    assert pivots == ()


def test_matrix_rref_fractional_input():
    matrix = RationalMatrix(
        (
            (Fraction(1, 2), Fraction(1, 3)),
            (Fraction(1, 4), Fraction(1, 2)),
        )
    )

    reduced, pivots = matrix_rref(matrix)

    assert reduced == RationalMatrix(((1, 0), (0, 1)))
    assert pivots == (0, 1)


def test_matrix_rank():
    assert matrix_rank(RationalMatrix(((1, 2), (3, 4)))) == 2
    assert matrix_rank(RationalMatrix(((1, 2), (2, 4)))) == 1
    assert matrix_rank(RationalMatrix(((0, 0), (0, 0)))) == 0
    assert matrix_rank(RationalMatrix(())) == 0


@pytest.mark.parametrize("value", [((1, 2), (3, 4)), None, 42])
def test_matrix_rref_rejects_non_matrix_input(value):
    with pytest.raises(TypeError):
        matrix_rref(value)


@pytest.mark.parametrize("value", [((1, 2), (3, 4)), None, 42])
def test_matrix_rank_rejects_non_matrix_input(value):
    with pytest.raises(TypeError):
        matrix_rank(value)


@pytest.mark.parametrize(
    ("rows", "expected"),
    [
        (
            ((1, 2, 3), (2, 4, 6)),
            (
                (Fraction(-2), Fraction(1), Fraction(0)),
                (Fraction(-3), Fraction(0), Fraction(1)),
            ),
        ),
        (
            ((1, 2), (3, 4)),
            (),
        ),
        (
            ((0, 0, 0), (0, 0, 0)),
            (
                (Fraction(1), Fraction(0), Fraction(0)),
                (Fraction(0), Fraction(1), Fraction(0)),
                (Fraction(0), Fraction(0), Fraction(1)),
            ),
        ),
        (
            ((0, 1, 2), (0, 0, 1)),
            ((Fraction(1), Fraction(0), Fraction(0)),),
        ),
        (
            ((), ()),
            (),
        ),
    ],
)
def test_matrix_kernel(rows, expected):
    from number_theory.linear_algebra import matrix_kernel

    assert matrix_kernel(RationalMatrix(rows)) == expected


def test_matrix_kernel_fractional_input():
    from number_theory.linear_algebra import matrix_kernel

    matrix = RationalMatrix(((Fraction(1, 2), Fraction(1, 3)),))
    basis = matrix_kernel(matrix)

    assert len(basis) == 1
    assert (
        sum(
            (
                entry * value
                for entry, value in zip(matrix.entries[0], basis[0], strict=True)
            ),
            Fraction(0),
        )
        == 0
    )


def test_matrix_kernel_zero_row_matrix_with_columns():
    from number_theory.linear_algebra import matrix_kernel

    assert matrix_kernel(RationalMatrix((), ncols=3)) == (
        (Fraction(1), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(1)),
    )


def test_matrix_kernel_does_not_modify_input():
    from number_theory.linear_algebra import matrix_kernel

    matrix = RationalMatrix(((1, 2, 3), (2, 4, 6)))
    original_entries = matrix.entries

    matrix_kernel(matrix)

    assert matrix.entries == original_entries


def test_matrix_kernel_rejects_non_matrix_input():
    from number_theory.linear_algebra import matrix_kernel

    with pytest.raises(TypeError):
        matrix_kernel(((1, 2), (3, 4)))


@pytest.mark.parametrize(
    "rows",
    [
        ((1, 2, 3), (2, 4, 6)),
        ((1, 0, 2), (0, 1, 3)),
        ((0, 0, 0), (0, 0, 0)),
        ((1, 2), (3, 4), (5, 6)),
        ((), ()),
        (),
    ],
)
def test_matrix_kernel_basis_properties(rows):
    matrix = RationalMatrix(rows)
    basis = matrix_kernel(matrix)

    for vector in basis:
        column = RationalMatrix(tuple((entry,) for entry in vector))
        product = matrix @ column
        assert product == RationalMatrix(
            tuple((Fraction(0),) for _ in range(matrix.nrows)),
            ncols=1,
        )

    basis_matrix = RationalMatrix(
        tuple(
            tuple(basis[j][i] for j in range(len(basis))) for i in range(matrix.ncols)
        ),
        ncols=len(basis),
    )

    assert matrix_rank(basis_matrix) == len(basis)
    assert len(basis) + matrix_rank(matrix) == matrix.ncols


def test_matrix_multiplication_preserves_zero_row_result_shape():
    left = RationalMatrix((), ncols=3)
    right = RationalMatrix(((1, 2), (3, 4), (5, 6)))

    result = left @ right

    assert result.shape == (0, 2)
