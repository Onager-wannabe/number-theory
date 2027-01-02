"""Tests for exact solutions of rational linear systems."""

from dataclasses import FrozenInstanceError
from fractions import Fraction

import pytest

from number_theory.linear_algebra import RationalMatrix
from number_theory.linear_algebra.solving import (
    LinearSystemSolution,
    matrix_solve,
)


def test_matrix_solve_unique_solution():
    matrix = RationalMatrix(((1, 2), (3, 4)))

    result = matrix_solve(matrix, (5, 11))

    assert result == LinearSystemSolution(
        particular=(Fraction(1), Fraction(2)),
        kernel_basis=(),
    )


def test_matrix_solve_infinite_solutions():
    matrix = RationalMatrix(((1, 2, 3), (2, 4, 6)))

    result = matrix_solve(matrix, (4, 8))

    assert result == LinearSystemSolution(
        particular=(Fraction(4), Fraction(0), Fraction(0)),
        kernel_basis=(
            (Fraction(-2), Fraction(1), Fraction(0)),
            (Fraction(-3), Fraction(0), Fraction(1)),
        ),
    )


def test_matrix_solve_inconsistent_system():
    matrix = RationalMatrix(((1, 2), (2, 4)))

    assert matrix_solve(matrix, (3, 7)) is None


def test_matrix_solve_fractional_solution():
    matrix = RationalMatrix(((2, 1), (1, -1)))

    result = matrix_solve(matrix, (1, 0))

    assert result == LinearSystemSolution(
        particular=(Fraction(1, 3), Fraction(1, 3)),
        kernel_basis=(),
    )


def test_matrix_solve_zero_matrix():
    matrix = RationalMatrix(((0, 0), (0, 0)))

    result = matrix_solve(matrix, (0, 0))

    assert result == LinearSystemSolution(
        particular=(Fraction(0), Fraction(0)),
        kernel_basis=(
            (Fraction(1), Fraction(0)),
            (Fraction(0), Fraction(1)),
        ),
    )


def test_matrix_solve_zero_matrix_inconsistent():
    matrix = RationalMatrix(((0, 0), (0, 0)))

    assert matrix_solve(matrix, (0, 1)) is None


def test_matrix_solve_zero_rows():
    matrix = RationalMatrix((), ncols=3)

    result = matrix_solve(matrix, ())

    assert result == LinearSystemSolution(
        particular=(Fraction(0), Fraction(0), Fraction(0)),
        kernel_basis=(
            (Fraction(1), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(1), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(1)),
        ),
    )


def test_matrix_solve_zero_columns():
    matrix = RationalMatrix(((), ()))

    assert matrix_solve(matrix, (0, 0)) == LinearSystemSolution((), ())
    assert matrix_solve(matrix, (0, 1)) is None


def test_matrix_solve_rejects_non_matrix():
    with pytest.raises(TypeError):
        matrix_solve(((1, 2),), (3,))


@pytest.mark.parametrize("right_hand_side", [(1,), (1, 2, 3)])
def test_matrix_solve_rejects_wrong_rhs_length(right_hand_side):
    with pytest.raises(ValueError):
        matrix_solve(RationalMatrix(((1, 2), (3, 4))), right_hand_side)


@pytest.mark.parametrize("right_hand_side", [[1, 2], None, 42])
def test_matrix_solve_requires_rhs_tuple(right_hand_side):
    with pytest.raises(TypeError):
        matrix_solve(RationalMatrix(((1, 2), (3, 4))), right_hand_side)


@pytest.mark.parametrize("value", [True, 1.5, "1", None])
def test_matrix_solve_rejects_invalid_rhs_entries(value):
    with pytest.raises(TypeError):
        matrix_solve(RationalMatrix(((1,),)), (value,))


def test_linear_system_solution_is_immutable():
    result = LinearSystemSolution((Fraction(1),), ())

    with pytest.raises(FrozenInstanceError):
        result.particular = (Fraction(2),)
