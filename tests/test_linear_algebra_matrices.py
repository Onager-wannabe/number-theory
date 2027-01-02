"""Tests for exact rational matrix representation and operations."""

from dataclasses import FrozenInstanceError
from fractions import Fraction

import pytest

from number_theory.linear_algebra import RationalMatrix, matrix_identity


def test_matrix_normalises_integer_entries():
    matrix = RationalMatrix(((1, Fraction(2, 3)), (-4, 5)))

    assert matrix.entries == (
        (Fraction(1), Fraction(2, 3)),
        (Fraction(-4), Fraction(5)),
    )


def test_matrix_dimensions():
    matrix = RationalMatrix(((1, 2, 3), (4, 5, 6)))

    assert matrix.nrows == 2
    assert matrix.ncols == 3
    assert matrix.shape == (2, 3)


def test_matrix_row_indexing():
    matrix = RationalMatrix(((1, 2), (3, 4)))

    assert matrix[0] == (Fraction(1), Fraction(2))
    assert matrix[1][0] == 3


def test_matrix_addition():
    first = RationalMatrix(((1, 2), (3, 4)))
    second = RationalMatrix(((5, 6), (7, 8)))

    assert first + second == RationalMatrix(((6, 8), (10, 12)))


def test_matrix_subtraction():
    first = RationalMatrix(((5, 6), (7, 8)))
    second = RationalMatrix(((1, 2), (3, 4)))

    assert first - second == RationalMatrix(((4, 4), (4, 4)))


def test_zero_row_matrix_addition_preserves_column_count():
    matrix = RationalMatrix((), ncols=3)

    assert (matrix + matrix).shape == (0, 3)


def test_zero_row_matrix_subtraction_preserves_column_count():
    matrix = RationalMatrix((), ncols=3)

    assert (matrix - matrix).shape == (0, 3)


def test_matrix_multiplication():
    first = RationalMatrix(((1, 2, 3), (4, 5, 6)))
    second = RationalMatrix(((7, 8), (9, 10), (11, 12)))

    assert first @ second == RationalMatrix(((58, 64), (139, 154)))


def test_matrix_multiplication_with_rational_entries():
    first = RationalMatrix(((Fraction(1, 2), Fraction(1, 3)),))
    second = RationalMatrix(((2,), (3,)))

    assert first @ second == RationalMatrix(((2,),))


def test_matrix_transpose():
    matrix = RationalMatrix(((1, 2, 3), (4, 5, 6)))

    assert matrix.T == RationalMatrix(((1, 4), (2, 5), (3, 6)))
    assert matrix.T.T == matrix


def test_identity_matrix():
    assert matrix_identity(0).shape == (0, 0)
    assert matrix_identity(1) == RationalMatrix(((1,),))
    assert matrix_identity(3) == RationalMatrix(((1, 0, 0), (0, 1, 0), (0, 0, 1)))


def test_identity_is_multiplicative():
    matrix = RationalMatrix(((1, 2), (3, 4)))
    identity = matrix_identity(2)

    assert matrix @ identity == matrix
    assert identity @ matrix == matrix


def test_matrix_is_immutable():
    matrix = RationalMatrix(((1, 2), (3, 4)))

    with pytest.raises(FrozenInstanceError):
        matrix.entries = ()


@pytest.mark.parametrize(
    "rows",
    [
        ((1, 2), (3,)),
        ((1,), (2, 3)),
    ],
)
def test_matrix_rejects_ragged_rows(rows):
    with pytest.raises(ValueError):
        RationalMatrix(rows)


@pytest.mark.parametrize(
    "rows",
    [
        ((True, 1),),
        ((1.5, 2),),
        (("1", 2),),
        ((None, 2),),
    ],
)
def test_matrix_rejects_invalid_entries(rows):
    with pytest.raises(TypeError):
        RationalMatrix(rows)


@pytest.mark.parametrize("rows", ["12", b"12", None, 42])
def test_matrix_rejects_invalid_row_containers(rows):
    with pytest.raises(TypeError):
        RationalMatrix(rows)


def test_matrix_addition_rejects_different_dimensions():
    first = RationalMatrix(((1, 2),))
    second = RationalMatrix(((1,), (2,)))

    with pytest.raises(ValueError):
        first + second


def test_matrix_subtraction_rejects_different_dimensions():
    first = RationalMatrix(((1, 2),))
    second = RationalMatrix(((1,), (2,)))

    with pytest.raises(ValueError):
        first - second


def test_matrix_multiplication_rejects_incompatible_dimensions():
    first = RationalMatrix(((1, 2),))
    second = RationalMatrix(((1, 2),))

    with pytest.raises(ValueError):
        first @ second


def test_zero_column_matrices():
    matrix = RationalMatrix(((), ()))

    assert matrix.shape == (2, 0)
    assert matrix.T.shape == (0, 2)


@pytest.mark.parametrize("size", [-1])
def test_identity_rejects_negative_size(size):
    with pytest.raises(ValueError):
        matrix_identity(size)


@pytest.mark.parametrize("size", [True, 1.5, "3"])
def test_identity_rejects_non_integer_size(size):
    with pytest.raises(TypeError):
        matrix_identity(size)


def test_zero_row_matrix_preserves_column_count():
    matrix = RationalMatrix((), ncols=2)

    assert matrix.shape == (0, 2)
    assert matrix.T.shape == (2, 0)
    assert matrix.T.T == matrix


def test_zero_column_matrix_transpose_round_trip():
    matrix = RationalMatrix(((), (), ()))

    assert matrix.shape == (3, 0)
    assert matrix.T.shape == (0, 3)
    assert matrix.T.T == matrix


def test_empty_matrix_with_explicit_zero_columns():
    matrix = RationalMatrix((), ncols=0)

    assert matrix.shape == (0, 0)


def test_matrix_rejects_inconsistent_explicit_column_count():
    with pytest.raises(ValueError):
        RationalMatrix(((1, 2), (3, 4)), ncols=3)


@pytest.mark.parametrize("ncols", [-1])
def test_matrix_rejects_negative_column_count(ncols):
    with pytest.raises(ValueError):
        RationalMatrix((), ncols=ncols)


@pytest.mark.parametrize("ncols", [True, 1.5, "2"])
def test_matrix_rejects_invalid_column_count(ncols):
    with pytest.raises(TypeError):
        RationalMatrix((), ncols=ncols)
