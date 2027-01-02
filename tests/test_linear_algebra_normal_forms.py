"""Tests for exact integer matrix normal forms."""

from random import Random

import pytest
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

from number_theory.linear_algebra.integer_matrices import IntegerMatrix
from number_theory.linear_algebra.normal_forms import (
    matrix_hermite_normal_form,
)


@pytest.mark.parametrize(
    ("entries", "expected"),
    [
        (
            ((2, 1), (0, 3)),
            ((2, 1), (0, 3)),
        ),
        (
            ((4, 6, 8), (2, 4, 6)),
            ((2, 0), (0, 2)),
        ),
        (
            ((0, 2, 4), (3, 6, 9)),
            ((2, 0), (0, 3)),
        ),
        (
            ((2, 0, 4), (1, 3, 7), (0, 0, 0)),
            ((2, 0), (0, 1), (0, 0)),
        ),
        (
            ((2, 4), (4, 8), (6, 12)),
            ((2,), (4,), (6,)),
        ),
        (
            ((-2, 1), (0, -3)),
            ((2, 1), (0, 3)),
        ),
        (
            ((0, 0, 0), (0, 0, 0)),
            ((), ()),
        ),
    ],
)
def test_hermite_normal_form_known_cases(entries, expected):
    result = matrix_hermite_normal_form(IntegerMatrix(entries))
    assert result.entries == expected


@pytest.mark.parametrize(
    ("matrix", "expected_shape"),
    [
        (IntegerMatrix((), ncols=4), (0, 0)),
        (IntegerMatrix(((), (), ())), (3, 0)),
        (IntegerMatrix(((),), ncols=0), (1, 0)),
        (IntegerMatrix(((0, 0), (0, 0))), (2, 0)),
        (IntegerMatrix(((5,), (0,), (0,))), (3, 1)),
    ],
)
def test_hermite_normal_form_dimensions(matrix, expected_shape):
    result = matrix_hermite_normal_form(matrix)
    assert result.shape == expected_shape


def test_hermite_normal_form_rejects_non_integer_matrix():
    with pytest.raises(TypeError, match="IntegerMatrix"):
        matrix_hermite_normal_form(((1, 2), (3, 4)))


def test_hermite_normal_form_matches_sympy_random_matrices():
    generator = Random(20270102)

    for nrows in range(1, 5):
        for ncols in range(1, 6):
            for _ in range(20):
                entries = tuple(
                    tuple(generator.randint(-8, 8) for _ in range(ncols))
                    for _ in range(nrows)
                )
                matrix = IntegerMatrix(entries)

                actual = matrix_hermite_normal_form(matrix)
                expected = hermite_normal_form(Matrix(entries))

                assert actual.shape == expected.shape
                assert actual.entries == tuple(
                    tuple(int(expected[i, j]) for j in range(expected.cols))
                    for i in range(expected.rows)
                )


def test_hermite_normal_form_is_invariant_under_unimodular_column_swap():
    matrix = IntegerMatrix(((2, 1, 4), (0, 3, 6), (0, 0, 0)))
    swapped = IntegerMatrix(((1, 2, 4), (3, 0, 6), (0, 0, 0)))

    assert matrix_hermite_normal_form(matrix) == (matrix_hermite_normal_form(swapped))
