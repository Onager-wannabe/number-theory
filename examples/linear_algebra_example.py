"""Examples of exact rational matrix arithmetic and linear systems."""

from fractions import Fraction

from number_theory import (
    IntegerMatrix,
    RationalMatrix,
    matrix_determinant,
    matrix_hermite_normal_form,
    matrix_identity,
    matrix_inverse,
    matrix_kernel,
    matrix_rank,
    matrix_rref,
    matrix_solve,
)


def format_fraction(value: Fraction) -> str:
    """Format a rational number as an integer or a/b."""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def format_vector(vector: tuple[Fraction, ...]) -> str:
    """Format a vector using readable rational coefficients."""
    values = ", ".join(format_fraction(value) for value in vector)
    return f"({values})"


def format_matrix(matrix: RationalMatrix) -> str:
    """Format a matrix as rows of readable rational coefficients."""
    rows = ", ".join(format_vector(row) for row in matrix.entries)
    return f"({rows})"


def format_basis(
    basis: tuple[tuple[Fraction, ...], ...],
) -> str:
    """Format a basis as a tuple of vectors."""
    vectors = ", ".join(format_vector(vector) for vector in basis)
    return f"({vectors})"


def main() -> None:
    print("EXACT RATIONAL LINEAR ALGEBRA")
    print("=" * 60)

    print("\n1. MATRIX ARITHMETIC AND INVERSION")

    matrix = RationalMatrix(((2, 1), (1, 1)))
    identity = matrix_identity(2)
    inverse = matrix_inverse(matrix)

    print(f"Matrix: {format_matrix(matrix)}")
    print(f"Transpose: {format_matrix(matrix.T)}")
    print(f"Determinant: {matrix_determinant(matrix)}")
    print(f"Rank: {matrix_rank(matrix)}")
    print(f"Inverse: {format_matrix(inverse) if inverse is not None else None}")
    print(f"Identity: {format_matrix(identity)}")

    assert inverse is not None
    assert matrix @ inverse == identity
    assert inverse @ matrix == identity
    assert matrix_determinant(matrix) == 1

    print("\n2. UNIQUE SOLUTION")

    right_hand_side = (5, 3)
    solution = matrix_solve(matrix, right_hand_side)

    assert solution is not None
    assert solution.particular == (Fraction(2), Fraction(1))
    assert solution.kernel_basis == ()

    print(f"System matrix: {format_matrix(matrix)}")
    print(f"Right-hand side: {right_hand_side}")
    print(f"Solution: {format_vector(solution.particular)}")
    print(f"Kernel basis: {format_basis(solution.kernel_basis)}")

    print("\n3. UNDERDETERMINED SYSTEM")

    underdetermined = RationalMatrix(((1, 2, 3), (2, 4, 6)))
    right_hand_side = (4, 8)

    reduced, pivots = matrix_rref(underdetermined)
    kernel = matrix_kernel(underdetermined)
    solution = matrix_solve(underdetermined, right_hand_side)

    assert solution is not None
    assert reduced == RationalMatrix(((1, 2, 3), (0, 0, 0)))
    assert pivots == (0,)
    assert matrix_rank(underdetermined) == 1
    assert kernel == (
        (Fraction(-2), Fraction(1), Fraction(0)),
        (Fraction(-3), Fraction(0), Fraction(1)),
    )
    assert solution.particular == (Fraction(4), Fraction(0), Fraction(0))
    assert solution.kernel_basis == kernel

    print(f"System matrix: {format_matrix(underdetermined)}")
    print(f"RREF: {format_matrix(reduced)}")
    print(f"Pivot columns: {pivots}")
    print(f"Rank: {matrix_rank(underdetermined)}")
    print(f"Particular solution: {format_vector(solution.particular)}")
    print(f"Kernel basis: {format_basis(solution.kernel_basis)}")
    print("General solution:")
    print("  x = (4, 0, 0) + s(-2, 1, 0) + t(-3, 0, 1)")
    print("  where s, t are arbitrary rational numbers.")

    print("\n4. INCONSISTENT SYSTEM")

    inconsistent = matrix_solve(underdetermined, (4, 9))

    assert inconsistent is None
    print("Right-hand side: (4, 9)")
    print(f"Solution: {inconsistent}")

    print("\n5. INTEGER MATRICES AND COLUMN HERMITE NORMAL FORM")

    integer_matrix = IntegerMatrix(
        (
            (2, 4, 4),
            (0, 6, 8),
        )
    )
    hnf = matrix_hermite_normal_form(integer_matrix)

    expected_hnf = IntegerMatrix(
        (
            (2, 0),
            (0, 2),
        )
    )

    assert hnf == expected_hnf
    assert hnf.ncols == 2

    print(f"Generator matrix: {integer_matrix.entries}")
    print(f"Column HNF: {hnf.entries}")
    print(f"Input shape: {integer_matrix.shape}")
    print(f"HNF shape: {hnf.shape}")


if __name__ == "__main__":
    main()
