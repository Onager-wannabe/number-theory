"""Tests for exact integer matrix representation."""

from dataclasses import FrozenInstanceError

import pytest

from number_theory.linear_algebra import IntegerMatrix


def test_matrix_dimensions():
    matrix = IntegerMatrix(((1, 2, 3), (4, 5, 6)))

    assert matrix.nrows == 2
    assert matrix.ncols == 3
    assert matrix.shape == (2, 3)


def test_matrix_row_indexing():
    matrix = IntegerMatrix(((1, 2), (3, 4)))

    assert matrix[0] == (1, 2)
    assert matrix[1][0] == 3


def test_matrix_transpose():
    matrix = IntegerMatrix(((1, 2, 3), (4, 5, 6)))

    assert matrix.T == IntegerMatrix(((1, 4), (2, 5), (3, 6)))
    assert matrix.T.T == matrix


def test_matrix_is_immutable():
    matrix = IntegerMatrix(((1, 2), (3, 4)))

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
        IntegerMatrix(rows)


@pytest.mark.parametrize(
    "rows",
    [
        ((True, 1),),
        ((1.5, 2),),
        ((1 + 0j, 2),),
        (("1", 2),),
        ((None, 2),),
    ],
)
def test_matrix_rejects_invalid_entries(rows):
    with pytest.raises(TypeError):
        IntegerMatrix(rows)


@pytest.mark.parametrize("rows", ["12", b"12", None, 42])
def test_matrix_rejects_invalid_row_containers(rows):
    with pytest.raises(TypeError):
        IntegerMatrix(rows)


def test_zero_row_matrix_preserves_column_count():
    matrix = IntegerMatrix((), ncols=3)

    assert matrix.shape == (0, 3)
    assert matrix.T.shape == (3, 0)
    assert matrix.T.T == matrix


def test_zero_column_matrix_transpose_round_trip():
    matrix = IntegerMatrix(((), (), ()))

    assert matrix.shape == (3, 0)
    assert matrix.T.shape == (0, 3)
    assert matrix.T.T == matrix


def test_empty_matrix_with_explicit_zero_columns():
    matrix = IntegerMatrix((), ncols=0)

    assert matrix.shape == (0, 0)


def test_matrix_rejects_inconsistent_explicit_column_count():
    with pytest.raises(ValueError):
        IntegerMatrix(((1, 2), (3, 4)), ncols=3)


@pytest.mark.parametrize("ncols", [-1])
def test_matrix_rejects_negative_column_count(ncols):
    with pytest.raises(ValueError):
        IntegerMatrix((), ncols=ncols)


@pytest.mark.parametrize("ncols", [True, 1.5, "2"])
def test_matrix_rejects_invalid_column_count(ncols):
    with pytest.raises(TypeError):
        IntegerMatrix((), ncols=ncols)
