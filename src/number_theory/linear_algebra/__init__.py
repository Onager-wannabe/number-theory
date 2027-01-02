"""Exact linear algebra over the rational numbers."""

from number_theory.linear_algebra.elimination import (
    matrix_determinant,
    matrix_inverse,
    matrix_kernel,
    matrix_rank,
    matrix_rref,
)
from number_theory.linear_algebra.integer_matrices import IntegerMatrix
from number_theory.linear_algebra.matrices import (
    RationalMatrix,
    matrix_identity,
)
from number_theory.linear_algebra.normal_forms import (
    matrix_hermite_normal_form,
)
from number_theory.linear_algebra.solving import (
    LinearSystemSolution,
    matrix_solve,
)

__all__ = [
    "IntegerMatrix",
    "RationalMatrix",
    "matrix_identity",
    "matrix_hermite_normal_form",
    "matrix_determinant",
    "matrix_inverse",
    "matrix_kernel",
    "matrix_rank",
    "matrix_rref",
    "LinearSystemSolution",
    "matrix_solve",
]
