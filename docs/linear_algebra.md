# Exact Rational Linear Algebra

## Scope

The `number_theory.linear_algebra` package provides exact linear algebra over
the rational numbers. Its purpose is to supply reusable matrix algorithms for
the number-theoretic parts of the library without introducing a dependency on
a general-purpose computer algebra system.

All calculations use Python integers and `fractions.Fraction`. No floating-point
approximations are used.

The initial implementation focuses on:

- immutable rational matrices and integer matrices;
- matrix arithmetic and identity matrices;
- column Hermite normal form for integer matrices;
- reduced row-echelon form and matrix rank;
- determinants and matrix inverses;
- kernel bases;
- exact solutions of linear systems.

The package is independent of `number_theory.arithmetic`. Number-theoretic
algorithms can use the linear algebra layer without making the lower-level
matrix implementation depend on arithmetic-specific objects.

## Rational matrices

`RationalMatrix` represents a matrix whose entries are rational numbers.

```python
from fractions import Fraction

from number_theory.linear_algebra import RationalMatrix

matrix = RationalMatrix(
    [
        [2, 1],
        [Fraction(1, 2), 3],
    ]
)

print(matrix.shape)
print(matrix[0, 1])
print(matrix.T)
```

The constructor accepts integers and `Fraction` instances. Boolean values and
floating-point numbers are rejected so that an accidental conversion from
approximate arithmetic cannot enter an exact calculation.

Matrices are immutable. Their entries are stored as tuples of tuples, and
arithmetic operations return new matrices rather than modifying their inputs.

The principal properties are:

| Property | Meaning |
| --- | --- |
| `entries` | Immutable tuple of matrix rows |
| `nrows` | Number of rows |
| `ncols` | Number of columns |
| `shape` | Pair `(nrows, ncols)` |
| `T` | Transposed matrix |

The class supports indexing, addition, subtraction and matrix multiplication
with `@`.

```python
from number_theory.linear_algebra import (
    RationalMatrix,
    matrix_identity,
)

a = RationalMatrix([[1, 2], [3, 4]])
b = RationalMatrix([[2, 0], [1, 2]])

print(a + b)
print(a - b)
print(a @ b)
print(matrix_identity(2))
```

Empty matrices retain their dimensions. For example,
`RationalMatrix((), ncols=3)` represents a matrix with zero rows and three
columns. This distinction is important when working with zero-dimensional
linear maps and their results.

## Integer matrices and Hermite normal form

`IntegerMatrix` represents an immutable matrix with exact integer entries.
Boolean values and non-integer values are rejected.

`matrix_hermite_normal_form` computes the canonical column Hermite normal
form using exact unimodular column operations. The result generates the
same integer column lattice as the input. Its number of columns equals
the rank of the input matrix.

For a full-row-rank matrix, the two-dimensional HNF has positive diagonal
entries and a reduced upper-right entry.

```python
from number_theory.linear_algebra import (
    IntegerMatrix,
    matrix_hermite_normal_form,
)

generators = IntegerMatrix([[2, 4, 4], [0, 6, 8]])
hnf = matrix_hermite_normal_form(generators)

assert hnf == IntegerMatrix([[2, 0], [0, 2]])
assert hnf.shape == (2, 2)
```

The input has three generator columns; the HNF gives a two-column basis
for the same lattice. Quadratic ideal arithmetic also uses this general
HNF implementation.

## Row reduction and rank

`matrix_rref` computes the reduced row-echelon form using exact Gauss–Jordan
elimination.

It returns a pair:

1. the reduced matrix;
2. a tuple containing the pivot column indices.

`matrix_rank` returns the number of pivots.

```python
from number_theory.linear_algebra import (
    RationalMatrix,
    matrix_rank,
    matrix_rref,
)

matrix = RationalMatrix(
    [
        [1, 2, 3],
        [2, 4, 6],
    ]
)

reduced, pivots = matrix_rref(matrix)

print(reduced)
print(pivots)
print(matrix_rank(matrix))
```

The input matrix is not modified. Pivot selection and row operations are
performed using exact rational arithmetic, so the resulting pivot structure
does not depend on numerical tolerances.

For an \(m \times n\) matrix, ordinary dense elimination has cubic
arithmetic-operation complexity when \(m\) and \(n\) are of comparable size.
The actual running time also depends on the sizes of the rational numerators
and denominators generated during elimination.

## Determinants

`matrix_determinant` computes the determinant of a square matrix using
Gaussian elimination.

```python
from number_theory.linear_algebra import (
    RationalMatrix,
    matrix_determinant,
)

matrix = RationalMatrix(
    [
        [2, 1],
        [1, 1],
    ]
)

print(matrix_determinant(matrix))
```

A non-square matrix raises `ValueError`. The determinant of the
\(0 \times 0\) matrix is defined to be \(1\), consistent with the usual
algebraic convention.

The implementation uses exact arithmetic throughout. Row swaps are accounted
for in the determinant, and singular matrices produce a determinant of zero.

## Matrix inverse

`matrix_inverse` computes the inverse of a square matrix using exact
Gauss–Jordan elimination.

It returns a `RationalMatrix` when the matrix is invertible and `None` when
the matrix is singular.

```python
from number_theory.linear_algebra import (
    RationalMatrix,
    matrix_identity,
    matrix_inverse,
)

matrix = RationalMatrix(
    [
        [2, 1],
        [1, 1],
    ]
)

inverse = matrix_inverse(matrix)

assert inverse is not None
assert matrix @ inverse == matrix_identity(2)
```

A non-square matrix raises `ValueError`. The inverse of the
\(0 \times 0\) matrix is the empty \(0 \times 0\) matrix.

## Kernel

`matrix_kernel` returns a basis for the null space of a matrix.

The result is a tuple of rational vectors. Each vector is represented as a
tuple of `Fraction` values.

```python
from number_theory.linear_algebra import (
    RationalMatrix,
    matrix_kernel,
)

matrix = RationalMatrix(
    [
        [1, 2, 3],
        [2, 4, 6],
    ]
)

basis = matrix_kernel(matrix)

for vector in basis:
    print(vector)
```

Every returned vector \(v\) satisfies \(Av=0\), and the vectors form a basis
for the kernel. The empty tuple is returned when the kernel is trivial.

The basis is derived from the pivot and free columns of the reduced
row-echelon form.

## Solving linear systems

`matrix_solve` solves a system

\[
Ax=b
\]

over the rational numbers.

The right-hand side is supplied as a tuple. The function returns either
`None`, when the system is inconsistent, or a `LinearSystemSolution`
instance.

`LinearSystemSolution` contains:

- `particular`: one particular solution;
- `kernel_basis`: a basis for the kernel of the coefficient matrix.

If \(x_0\) is the particular solution and \(v_1,\ldots,v_k\) are the kernel
basis vectors, every solution is given by

\[
x=x_0+t_1v_1+\cdots+t_kv_k,
\]

where the parameters \(t_i\) are arbitrary rational numbers.

```python
from fractions import Fraction

from number_theory.linear_algebra import (
    RationalMatrix,
    matrix_solve,
)

matrix = RationalMatrix(
    [
        [1, 2, 3],
        [2, 4, 6],
    ]
)

solution = matrix_solve(
    matrix,
    (4, 8),
)

assert solution is not None
assert solution.particular == (
    Fraction(4),
    Fraction(0),
    Fraction(0),
)
assert len(solution.kernel_basis) == 2
```

An inconsistent system returns `None`.

The number of entries in the right-hand side must equal the number of rows
of the coefficient matrix. The solution routine uses exact row reduction
and does not modify either input.

## Public API

The package exports the following names:

| Name | Description |
| --- | --- |
| `RationalMatrix` | Immutable matrix over the rational numbers |
| `IntegerMatrix` | Immutable matrix over the integers |
| `matrix_hermite_normal_form` | Compute canonical column HNF |
| `matrix_identity` | Construct an identity matrix |
| `matrix_rref` | Compute reduced row-echelon form and pivot columns |
| `matrix_rank` | Compute matrix rank |
| `matrix_determinant` | Compute an exact determinant |
| `matrix_inverse` | Compute an exact inverse, or return `None` if singular |
| `matrix_kernel` | Compute a basis for the kernel |
| `LinearSystemSolution` | Store a particular solution and kernel basis |
| `matrix_solve` | Solve an exact rational linear system |

The same public API is available from the top-level
`number_theory` package where exported.

## Complexity and coefficient growth

For dense matrices, the implemented elimination algorithms have the familiar
cubic arithmetic-operation complexity for square matrices of dimension \(n\).

This operation count alone does not describe the cost of exact rational
arithmetic. During elimination, numerators and denominators can grow, and
arithmetic on large integers becomes increasingly expensive.

The benchmark in `benchmarks/benchmark_linear_algebra.py` compares the
library's determinant, row-reduction, rank and inverse calculations with
SymPy. It also compares the determinant implementation with the existing
private determinant routine used by polynomial invariants.

The benchmark records elapsed time, traced Python memory allocations and
coefficient bit lengths. Its results are specific to the tested matrices and
runtime environment; they should not be interpreted as universal performance
claims.

In particular, the benchmark's invertible test matrices reduce to the
identity matrix. Their final RREF coefficients therefore do not measure
intermediate coefficient growth. Further benchmark work should include
matrices with larger rational entries, nontrivial reduced forms and sparse
structure.

## Examples and tests

A runnable example is provided in:

- `examples/linear_algebra_example.py`

It demonstrates matrix arithmetic, inversion, uniquely determined systems,
underdetermined systems, inconsistent systems and integer column HNF.

The implementation is covered by:

- `tests/test_linear_algebra_matrices.py`
- `tests/test_linear_algebra_integer_matrices.py`
- `tests/test_linear_algebra_normal_forms.py`
- `tests/test_linear_algebra_elimination.py`
- `tests/test_linear_algebra_determinants.py`
- `tests/test_linear_algebra_inverse.py`
- `tests/test_linear_algebra_solving.py`
- `tests/test_public_api.py`

Run the complete test suite and quality checks from the repository root:

```bash
.venv/bin/pytest -q
.venv/bin/ruff check .
.venv/bin/ruff format --check .
git diff --check
```

## Future extensions

The current package deliberately focuses on exact rational matrix operations.
Potential extensions include:

- fraction-free elimination to control intermediate coefficient growth;
- Smith normal form;
- sparse rational matrices;
- additional matrix decompositions;
- algorithms over other exact coefficient domains.

These extensions should be introduced when required by concrete number-theoretic
applications and supported by independent tests, examples and benchmarks.
