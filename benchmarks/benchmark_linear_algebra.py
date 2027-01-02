"""Benchmark exact rational linear algebra against SymPy and legacy code."""

from __future__ import annotations

import gc
import platform
import tracemalloc
from fractions import Fraction
from statistics import median
from timeit import repeat

import sympy
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

from number_theory.linear_algebra import (
    IntegerMatrix,
    RationalMatrix,
    matrix_determinant,
    matrix_hermite_normal_form,
    matrix_inverse,
    matrix_rank,
    matrix_rref,
)


def make_matrix(size: int) -> RationalMatrix:
    """Create a deterministic, strictly diagonally dominant rational matrix."""
    rows = []

    for i in range(size):
        row = []
        for j in range(size):
            numerator = ((i + 2) * (j + 3) % 11) - 5
            denominator = (i + j) % 5 + 1
            value = Fraction(numerator, denominator)

            if i == j:
                value += 10 * size + 1

            row.append(value)
        rows.append(tuple(row))

    return RationalMatrix(rows)


def to_sympy(matrix: RationalMatrix) -> Matrix:
    """Convert a RationalMatrix to a SymPy matrix."""
    return Matrix(
        [
            [sympy.Rational(value.numerator, value.denominator) for value in row]
            for row in matrix.entries
        ]
    )


def to_fraction(value: sympy.Expr) -> Fraction:
    """Convert a SymPy rational to fractions.Fraction."""
    return Fraction(int(value.p), int(value.q))


def max_coefficient_bits(values) -> int:
    """Return the largest numerator or denominator bit length."""
    maximum = 0

    for value in values:
        rational = Fraction(value)
        maximum = max(
            maximum,
            abs(rational.numerator).bit_length(),
            rational.denominator.bit_length(),
        )

    return maximum


def matrix_coefficient_bits(matrix: RationalMatrix) -> int:
    """Return the largest coefficient bit length in a matrix."""
    return max_coefficient_bits(value for row in matrix.entries for value in row)


def measure(operation, *, number: int, repeats: int = 5) -> float:
    """Return median execution time per operation."""
    gc_enabled = gc.isenabled()
    gc.disable()

    try:
        samples = repeat(operation, number=number, repeat=repeats)
    finally:
        if gc_enabled:
            gc.enable()

    return median(samples) / number


def peak_memory(operation) -> int:
    """Measure peak traced memory for one operation."""
    gc.collect()
    tracemalloc.start()

    try:
        operation()
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    return peak


def legacy_determinant(matrix: RationalMatrix) -> Fraction:
    """Run the original mutating Gaussian-elimination implementation."""
    rows = [list(row) for row in matrix.entries]
    size = len(rows)
    determinant = Fraction(1)

    for column in range(size):
        pivot_row = next(
            (row for row in range(column, size) if rows[row][column] != 0),
            None,
        )

        if pivot_row is None:
            return Fraction(0)

        if pivot_row != column:
            rows[column], rows[pivot_row] = rows[pivot_row], rows[column]
            determinant = -determinant

        pivot = rows[column][column]
        determinant *= pivot

        for row in range(column + 1, size):
            if rows[row][column] == 0:
                continue

            factor = rows[row][column] / pivot
            for index in range(column + 1, size):
                rows[row][index] -= factor * rows[column][index]
            rows[row][column] = Fraction(0)

    return determinant


def verify_case(
    matrix: RationalMatrix,
    sympy_matrix: Matrix,
) -> tuple[Fraction, RationalMatrix, RationalMatrix]:
    """Verify determinant, RREF, rank and inverse against SymPy."""
    determinant = matrix_determinant(matrix)
    legacy = legacy_determinant(matrix)
    expected_determinant = to_fraction(sympy_matrix.det())

    assert determinant == legacy == expected_determinant

    reduced, pivots = matrix_rref(matrix)
    expected_reduced, expected_pivots = sympy_matrix.rref()

    assert pivots == tuple(expected_pivots)
    assert reduced.entries == tuple(
        tuple(to_fraction(expected_reduced[i, j]) for j in range(matrix.ncols))
        for i in range(matrix.nrows)
    )

    rank = matrix_rank(matrix)
    assert rank == sympy_matrix.rank() == len(pivots)

    inverse = matrix_inverse(matrix)
    expected_inverse = sympy_matrix.inv()

    assert inverse is not None
    assert inverse.entries == tuple(
        tuple(to_fraction(expected_inverse[i, j]) for j in range(matrix.ncols))
        for i in range(matrix.nrows)
    )

    assert matrix @ inverse == RationalMatrix(
        tuple(
            tuple(Fraction(int(i == j)) for j in range(matrix.ncols))
            for i in range(matrix.nrows)
        )
    )

    return determinant, reduced, inverse


def benchmark_case(size: int) -> None:
    """Benchmark all supported operations for one matrix size."""
    matrix = make_matrix(size)
    sympy_matrix = to_sympy(matrix)

    determinant, reduced, inverse = verify_case(matrix, sympy_matrix)

    number = max(3, 30 // size)

    operations = (
        (
            "Determinant",
            (
                ("Library", lambda: matrix_determinant(matrix)),
                ("Legacy", lambda: legacy_determinant(matrix)),
                ("SymPy", lambda: sympy_matrix.det()),
            ),
        ),
        (
            "RREF",
            (
                ("Library", lambda: matrix_rref(matrix)),
                ("SymPy", lambda: sympy_matrix.rref()),
            ),
        ),
        (
            "Rank",
            (
                ("Library", lambda: matrix_rank(matrix)),
                ("SymPy", lambda: sympy_matrix.rank()),
            ),
        ),
        (
            "Inverse",
            (
                ("Library", lambda: matrix_inverse(matrix)),
                ("SymPy", lambda: sympy_matrix.inv()),
            ),
        ),
    )

    print(f"\nMatrix size: {size} × {size}")
    print(f"  Input maximum coefficient size: {matrix_coefficient_bits(matrix)} bits")
    determinant_bits = max_coefficient_bits((determinant,))
    print(f"  Determinant coefficient size:    {determinant_bits} bits")
    print(f"  RREF maximum coefficient size:   {matrix_coefficient_bits(reduced)} bits")
    print(
        f"  Inverse maximum coefficient size:{matrix_coefficient_bits(inverse):>5} bits"
    )
    print(f"  Repetitions: 5; calls per repetition: {number}")

    for operation_name, implementations in operations:
        print(f"\n  {operation_name}")

        for implementation_name, operation in implementations:
            elapsed = measure(operation, number=number)
            memory = peak_memory(operation)

            print(
                f"    {implementation_name:8} "
                f"{elapsed * 1_000_000:12.2f} µs   "
                f"{memory:10,d} bytes peak"
            )


def make_integer_matrix(nrows: int, ncols: int) -> IntegerMatrix:
    """Create a deterministic full-row-rank integer matrix."""
    rows = []

    for i in range(nrows):
        row = []

        for j in range(ncols):
            value = ((i + 3) * (j + 5) % 17) - 8

            if i == j:
                value += 20 * nrows + 1

            row.append(value)

        rows.append(tuple(row))

    return IntegerMatrix(rows)


def to_sympy_integer(matrix: IntegerMatrix) -> Matrix:
    """Convert an IntegerMatrix to a SymPy matrix."""
    return Matrix(matrix.entries)


def integer_matrix_coefficient_bits(matrix: IntegerMatrix) -> int:
    """Return the largest coefficient bit length in an integer matrix."""
    return max_coefficient_bits(value for row in matrix.entries for value in row)


def verify_hnf_case(
    matrix: IntegerMatrix,
    sympy_matrix: Matrix,
) -> IntegerMatrix:
    """Verify the library HNF against SymPy."""
    result = matrix_hermite_normal_form(matrix)
    expected = hermite_normal_form(sympy_matrix)

    assert result.entries == tuple(
        tuple(int(expected[i, j]) for j in range(expected.cols))
        for i in range(expected.rows)
    )

    return result


def benchmark_hnf_case(nrows: int, ncols: int) -> None:
    """Benchmark column Hermite normal form for one matrix shape."""
    matrix = make_integer_matrix(nrows, ncols)
    sympy_matrix = to_sympy_integer(matrix)

    result = verify_hnf_case(matrix, sympy_matrix)
    number = max(3, 60 // ncols)

    operations = (
        ("Library", lambda: matrix_hermite_normal_form(matrix)),
        ("SymPy", lambda: hermite_normal_form(sympy_matrix)),
    )

    print()
    print(f"  INTEGER MATRIX: {nrows} × {ncols}")
    print("  " + "-" * 48)
    print(f"  Input coefficient size: {integer_matrix_coefficient_bits(matrix)} bits")
    print(f"  HNF coefficient size:   {integer_matrix_coefficient_bits(result)} bits")
    print(f"  HNF output shape:       {result.shape}")
    print(f"  Repetitions: 5; calls per repetition: {number}")
    print()
    print("  Implementation         Time      Peak memory")
    print("  -------------- ------------ ----------------")

    for implementation_name, operation in operations:
        elapsed = measure(operation, number=number)
        memory = peak_memory(operation)

        print(
            f"  {implementation_name:<14} "
            f"{elapsed * 1_000_000:>9.2f} µs "
            f"{memory:>12,d} bytes"
        )


def main() -> None:
    """Run the exact linear algebra benchmark suite."""
    print("EXACT RATIONAL LINEAR ALGEBRA BENCHMARK")
    print("=" * 72)
    print(f"Python: {platform.python_version()}")
    print(f"SymPy:  {sympy.__version__}")
    print("Algorithms: Gaussian elimination and Gauss–Jordan elimination")
    print("Timing: median of five repetitions; matrix construction excluded")
    print("Memory: peak traced Python allocations for one operation")
    print("Correctness: exact equality verified before timing")

    for size in (3, 5, 8, 10):
        benchmark_case(size)

    print("\nINTEGER MATRIX COLUMN HERMITE NORMAL FORM")
    print("=" * 72)
    print("Algorithms: exact unimodular column operations")
    print("Correctness: exact canonical-form equality verified against SymPy")

    for nrows, ncols in ((2, 4), (4, 7), (6, 10)):
        benchmark_hnf_case(nrows, ncols)


if __name__ == "__main__":
    main()
