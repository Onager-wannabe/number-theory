"""Benchmark cyclotomic polynomials and exact cyclotomic-field arithmetic."""

import gc
import platform
from fractions import Fraction
from statistics import median
from timeit import repeat

import sympy
from sympy import QQ, Poly, cyclotomic_poly, invert, symbols

from number_theory import (
    cyclotomic_field_add,
    cyclotomic_field_inverse,
    cyclotomic_field_multiply,
    cyclotomic_field_reduce,
    cyclotomic_polynomial,
)

X = symbols("x")
INDICES = [5, 10, 20, 30, 60, 100, 120]
REPETITIONS = 5


def measure(function, number: int = 1000) -> float:
    """Return median execution time per call in milliseconds."""
    gc.collect()
    timings = repeat(function, number=number, repeat=REPETITIONS)
    return median(timings) * 1000 / number


def sympy_coefficients(poly: Poly) -> tuple[int, ...]:
    """Return integer polynomial coefficients in ascending order."""
    return tuple(reversed([int(c) for c in poly.all_coeffs()]))


def sympy_fraction_coefficients(poly: Poly) -> tuple[Fraction, ...]:
    """Return rational coefficients in ascending order."""
    coefficients = tuple(
        reversed(
            [
                Fraction(*map(int, coefficient.as_numer_denom()))
                for coefficient in poly.all_coeffs()
            ]
        )
    )
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients = coefficients[:-1]
    return coefficients or (Fraction(0),)


def benchmark_polynomials() -> None:
    """Compare cached cyclotomic-polynomial lookup with SymPy construction."""
    print("\nCYCLOTOMIC POLYNOMIAL LOOKUP (CACHED)")
    print("=" * 76)
    print(
        f"{'n':>6} {'Degree':>8} {'Our (ms)':>14} {'SymPy (ms)':>14} {'Speed-up':>12}"
    )
    print("-" * 76)

    for n in INDICES:
        expected = sympy_coefficients(Poly(cyclotomic_poly(n, X), X))
        actual = cyclotomic_polynomial(n)
        assert actual == expected

        our_time = measure(lambda n=n: cyclotomic_polynomial(n))
        sympy_time = measure(
            lambda n=n: sympy_coefficients(cyclotomic_poly(n, X, polys=True))
        )

        print(
            f"{n:6d} {len(actual) - 1:8d} {our_time:14.6f} "
            f"{sympy_time:14.6f} {sympy_time / our_time:11.3f}x"
        )


def benchmark_field_arithmetic() -> None:
    """Compare exact field arithmetic with SymPy quotient-polynomial arithmetic."""
    print("\nCYCLOTOMIC FIELD ARITHMETIC")
    print("=" * 88)
    print(
        f"{'n':>6} {'Operation':>12} {'Our (ms)':>14} "
        f"{'SymPy (ms)':>14} {'Speed-up':>12}"
    )
    print("-" * 88)

    for n in INDICES:
        modulus = Poly(cyclotomic_poly(n, X), X, domain=QQ)
        degree = modulus.degree()
        alpha = tuple(range(1, degree + 1))
        beta = tuple(range(degree, 0, -1))

        a = Poly(sum(c * X**i for i, c in enumerate(alpha)), X, domain=QQ)
        b = Poly(sum(c * X**i for i, c in enumerate(beta)), X, domain=QQ)

        expected_add = (a + b).rem(modulus)
        expected_mul = (a * b).rem(modulus)

        our_add = cyclotomic_field_add(n, alpha, beta)
        our_mul = cyclotomic_field_multiply(n, alpha, beta)

        expected_add_coeffs = sympy_fraction_coefficients(expected_add)
        expected_mul_coeffs = sympy_fraction_coefficients(expected_mul)

        assert tuple(our_add) == expected_add_coeffs
        assert tuple(our_mul) == expected_mul_coeffs

        def our_add(n=n, alpha=alpha, beta=beta):
            return cyclotomic_field_add(n, alpha, beta)

        def our_mul(n=n, alpha=alpha, beta=beta):
            return cyclotomic_field_multiply(n, alpha, beta)

        def sympy_add(a=a, b=b, n=n):
            modulus = Poly(cyclotomic_poly(n, X), X, domain=QQ)
            return sympy_fraction_coefficients((a + b).rem(modulus))

        def sympy_mul(a=a, b=b, n=n):
            modulus = Poly(cyclotomic_poly(n, X), X, domain=QQ)
            return sympy_fraction_coefficients((a * b).rem(modulus))

        for name, ours, reference in (
            ("Addition", our_add, sympy_add),
            ("Multiplication", our_mul, sympy_mul),
        ):
            our_time = measure(ours, number=20)
            sympy_time = measure(reference, number=20)
            print(
                f"{n:6d} {name:>12} {our_time:14.6f} "
                f"{sympy_time:14.6f} {sympy_time / our_time:11.3f}x"
            )


def benchmark_reduction() -> None:
    """Measure exact polynomial reduction for increasing input degrees."""
    print("\nCYCLOTOMIC POLYNOMIAL REDUCTION")
    print("=" * 76)
    print(
        f"{'n':>6} {'Input degree':>14} {'Our (ms)':>14} "
        f"{'SymPy (ms)':>14} {'Speed-up':>12}"
    )
    print("-" * 76)

    for n in INDICES:
        modulus_coeffs = cyclotomic_polynomial(n)
        degree = len(modulus_coeffs) - 1
        coefficients = tuple(range(1, 4 * degree + 2))
        polynomial = Poly(
            sum(c * X**i for i, c in enumerate(coefficients)),
            X,
            domain=QQ,
        )
        modulus = Poly(cyclotomic_poly(n, X), X, domain=QQ)

        expected = polynomial.rem(modulus)
        actual = cyclotomic_field_reduce(n, coefficients)
        expected_coeffs = sympy_fraction_coefficients(expected)
        assert tuple(actual) == expected_coeffs

        our_time = measure(
            lambda n=n, coefficients=coefficients: cyclotomic_field_reduce(
                n, coefficients
            ),
            number=20,
        )
        sympy_time = measure(
            lambda polynomial=polynomial, modulus=modulus: sympy_fraction_coefficients(
                polynomial.rem(modulus)
            ),
            number=20,
        )

        print(
            f"{n:6d} {len(coefficients) - 1:14d} "
            f"{our_time:14.6f} {sympy_time:14.6f} "
            f"{sympy_time / our_time:11.3f}x"
        )


def benchmark_field_inversion() -> None:
    """Compare exact field inversion with SymPy polynomial inversion."""
    print("\nCYCLOTOMIC FIELD MULTIPLICATIVE INVERSION")
    print("=" * 88)
    print(
        f"{'n':>6} {'Degree':>8} {'Our (ms)':>14} {'SymPy (ms)':>14} {'Speed-up':>12}"
    )
    print("-" * 88)

    for n in INDICES:
        modulus = Poly(cyclotomic_poly(n, X), X, domain=QQ)
        degree = modulus.degree()
        alpha = tuple(range(1, degree + 1))
        polynomial = Poly(
            sum(c * X**i for i, c in enumerate(alpha)),
            X,
            domain=QQ,
        )

        expected = invert(polynomial, modulus)
        expected_coefficients = sympy_fraction_coefficients(expected)
        actual = cyclotomic_field_inverse(n, alpha)

        assert tuple(actual) == expected_coefficients
        assert cyclotomic_field_multiply(n, alpha, actual) == (Fraction(1),)

        def our_inverse(n=n, alpha=alpha):
            return cyclotomic_field_inverse(n, alpha)

        def sympy_inverse(polynomial=polynomial, modulus=modulus):
            return sympy_fraction_coefficients(invert(polynomial, modulus))

        our_time = measure(our_inverse, number=5)
        sympy_time = measure(sympy_inverse, number=5)

        print(
            f"{n:6d} {degree:8d} {our_time:14.6f} "
            f"{sympy_time:14.6f} {sympy_time / our_time:11.3f}x"
        )


def main() -> None:
    """Run all cyclotomic benchmarks."""
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: median of 5 repetitions; 1,000 calls "
        "for polynomial lookup, 20 for field arithmetic and "
        "reduction, and 5 for inversion. Garbage collection "
        "before each measurement; times per call in ms."
    )
    print("Timings are specific to this environment and these inputs.")
    print()
    benchmark_polynomials()
    benchmark_field_arithmetic()
    benchmark_reduction()
    benchmark_field_inversion()


if __name__ == "__main__":
    main()
