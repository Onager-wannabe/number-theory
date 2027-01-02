"""Tests for exact rational matrix inversion."""

from fractions import Fraction

import pytest

from number_theory.linear_algebra import RationalMatrix, matrix_identity
from number_theory.linear_algebra.elimination import matrix_inverse


@pytest.mark.parametrize(
    ("rows", "expected"),
    [
        (((1, 0), (0, 1)), ((1, 0), (0, 1))),
        (((1, 2), (3, 4)), ((-2, 1), (Fraction(3, 2), Fraction(-1, 2)))),
        (((0, 1), (1, 0)), ((0, 1), (1, 0))),
        (
            ((1, 2, 3), (0, 1, 4), (5, 6, 0)),
            ((-24, 18, 5), (20, -15, -4), (-5, 4, 1)),
        ),
        (
            (
                (Fraction(1, 2), Fraction(1, 3)),
                (Fraction(1, 4), Fraction(1, 2)),
            ),
            ((3, -2), (Fraction(-3, 2), 3)),
        ),
        ((), ()),
    ],
)
def test_matrix_inverse(rows, expected):
    matrix = RationalMatrix(rows)
    inverse = matrix_inverse(matrix)

    assert inverse == RationalMatrix(expected)
    assert matrix @ inverse == matrix_identity(matrix.nrows)
    assert inverse @ matrix == matrix_identity(matrix.nrows)


@pytest.mark.parametrize(
    "rows",
    [
        ((1, 2), (2, 4)),
        ((0, 0), (0, 0)),
        ((1, 2, 3), (2, 4, 6), (3, 6, 9)),
    ],
)
def test_matrix_inverse_singular_matrix_returns_none(rows):
    assert matrix_inverse(RationalMatrix(rows)) is None


def test_matrix_inverse_does_not_modify_input():
    matrix = RationalMatrix(((1, 2, 3), (0, 1, 4), (5, 6, 0)))
    original_entries = matrix.entries

    matrix_inverse(matrix)

    assert matrix.entries == original_entries


@pytest.mark.parametrize(
    "rows",
    [
        ((1, 2, 3), (4, 5, 6)),
        ((1,), (2,), (3,)),
    ],
)
def test_matrix_inverse_rejects_non_square_matrix(rows):
    with pytest.raises(ValueError, match="square"):
        matrix_inverse(RationalMatrix(rows))


@pytest.mark.parametrize("value", [((1, 2), (3, 4)), None, 42])
def test_matrix_inverse_rejects_non_matrix_input(value):
    with pytest.raises(TypeError):
        matrix_inverse(value)
