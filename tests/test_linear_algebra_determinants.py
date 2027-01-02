"""Tests for exact rational matrix determinants."""

import random
from fractions import Fraction

import pytest

from number_theory.linear_algebra import RationalMatrix
from number_theory.linear_algebra.elimination import matrix_determinant


@pytest.mark.parametrize(
    ("rows", "expected"),
    [
        (((1, 0), (0, 1)), 1),
        (((1, 2), (3, 4)), -2),
        (((0, 1), (1, 0)), -1),
        (((2, 3), (4, 5)), -2),
        (((1, 2, 3), (0, 4, 5), (1, 0, 6)), 22),
        (((1, 2), (2, 4)), 0),
        (((0, 0), (0, 0)), 0),
        (
            ((Fraction(1, 2), Fraction(1, 3)), (Fraction(1, 4), Fraction(1, 2))),
            Fraction(1, 6),
        ),
        ((), 1),
    ],
)
def test_matrix_determinant(rows, expected):
    assert matrix_determinant(RationalMatrix(rows)) == expected


def test_matrix_determinant_random_matrices_matches_sympy():
    import sympy

    rng = random.Random(20270101)

    for size in range(1, 8):
        for _ in range(40):
            rows = [
                [Fraction(rng.randint(-8, 8), rng.randint(1, 7)) for _ in range(size)]
                for _ in range(size)
            ]
            matrix = RationalMatrix(rows)
            reference = sympy.Matrix(
                [
                    [
                        sympy.Rational(value.numerator, value.denominator)
                        for value in row
                    ]
                    for row in matrix.entries
                ]
            )
            expected = reference.det()

            assert matrix_determinant(matrix) == Fraction(
                int(expected.p), int(expected.q)
            )


def test_matrix_determinant_does_not_modify_input():
    matrix = RationalMatrix(((1, 2, 3), (4, 5, 6), (7, 8, 10)))
    original_entries = matrix.entries

    matrix_determinant(matrix)

    assert matrix.entries == original_entries


@pytest.mark.parametrize("rows", [((1, 2, 3), (4, 5, 6)), ((1,), (2,), (3,))])
def test_matrix_determinant_rejects_non_square_matrices(rows):
    with pytest.raises(ValueError, match="square"):
        matrix_determinant(RationalMatrix(rows))


@pytest.mark.parametrize("value", [((1, 2), (3, 4)), None, 42])
def test_matrix_determinant_rejects_non_matrix_input(value):
    with pytest.raises(TypeError):
        matrix_determinant(value)
