"""Benchmark exact arithmetic in quadratic number fields against SymPy."""

import gc
import platform
from fractions import Fraction
from statistics import median
from timeit import repeat

import sympy
from sympy import QQ, Poly, invert, symbols

from number_theory import (
    quadratic_field_add,
    quadratic_field_inverse,
    quadratic_field_multiply,
)

X = symbols("x")
RADICANDS = [2, 5, -1, -3, 6, 13]
REPETITIONS = 5


def measure(function, number: int = 1000) -> float:
    """Return median execution time per call in milliseconds."""
    gc.collect()
    timings = repeat(function, number=number, repeat=REPETITIONS)
    return median(timings) * 1000 / number


def sympy_pair(polynomial: Poly) -> tuple[Fraction, Fraction]:
    """Return two rational coefficients in ascending order."""
    coefficients = list(reversed(polynomial.all_coeffs()))
    values = [
        Fraction(*map(int, coefficient.as_numer_denom()))
        for coefficient in coefficients
    ]
    values = (values + [Fraction(0), Fraction(0)])[:2]
    return values[0], values[1]


def benchmark_field_arithmetic() -> None:
    """Compare quadratic-field addition and multiplication with SymPy."""
    print("\nQUADRATIC FIELD ADDITION AND MULTIPLICATION")
    print("=" * 88)
    print(
        f"{'d':>6} {'Operation':>14} {'Our (ms)':>14} "
        f"{'SymPy (ms)':>14} {'Speed-up':>12}"
    )
    print("-" * 88)

    alpha = (Fraction(2, 3), Fraction(1, 2))
    beta = (Fraction(3, 5), Fraction(-2, 7))

    for d in RADICANDS:
        modulus = Poly(X**2 - d, X, domain=QQ)
        a = Poly(alpha[0] + alpha[1] * X, X, domain=QQ)
        b = Poly(beta[0] + beta[1] * X, X, domain=QQ)

        expected_add = sympy_pair((a + b).rem(modulus))
        expected_mul = sympy_pair((a * b).rem(modulus))

        actual_add = quadratic_field_add(d, alpha, beta)
        actual_mul = quadratic_field_multiply(d, alpha, beta)

        assert tuple(map(Fraction, actual_add)) == expected_add
        assert tuple(map(Fraction, actual_mul)) == expected_mul

        def our_add(d=d, alpha=alpha, beta=beta):
            return quadratic_field_add(d, alpha, beta)

        def our_mul(d=d, alpha=alpha, beta=beta):
            return quadratic_field_multiply(d, alpha, beta)

        def sympy_add(a=a, b=b, modulus=modulus):
            return sympy_pair((a + b).rem(modulus))

        def sympy_mul(a=a, b=b, modulus=modulus):
            return sympy_pair((a * b).rem(modulus))

        for name, ours, reference in (
            ("Addition", our_add, sympy_add),
            ("Multiplication", our_mul, sympy_mul),
        ):
            our_time = measure(ours)
            sympy_time = measure(reference)
            print(
                f"{d:6d} {name:>14} {our_time:14.6f} "
                f"{sympy_time:14.6f} {sympy_time / our_time:11.3f}x"
            )


def benchmark_field_inversion() -> None:
    """Compare exact quadratic-field inversion with SymPy polynomial inversion."""
    print("\nQUADRATIC FIELD MULTIPLICATIVE INVERSION")
    print("=" * 88)
    print(f"{'d':>6} {'Our (ms)':>14} {'SymPy (ms)':>14} {'Speed-up':>12}")
    print("-" * 88)

    alpha = (Fraction(2, 3), Fraction(1, 2))

    for d in RADICANDS:
        modulus = Poly(X**2 - d, X, domain=QQ)
        polynomial = Poly(alpha[0] + alpha[1] * X, X, domain=QQ)

        expected = sympy_pair(invert(polynomial, modulus))
        actual = quadratic_field_inverse(d, alpha)

        assert tuple(actual) == expected
        assert tuple(
            map(
                Fraction,
                quadratic_field_multiply(d, alpha, actual),
            )
        ) == (Fraction(1), Fraction(0))

        def our_inverse(d=d, alpha=alpha):
            return quadratic_field_inverse(d, alpha)

        def sympy_inverse(polynomial=polynomial, modulus=modulus):
            return sympy_pair(invert(polynomial, modulus))

        our_time = measure(our_inverse, number=1000)
        sympy_time = measure(sympy_inverse, number=1000)

        print(
            f"{d:6d} {our_time:14.6f} {sympy_time:14.6f} {sympy_time / our_time:11.3f}x"
        )


def main() -> None:
    """Run all quadratic-field benchmarks."""
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: median of 5 repetitions; 1,000 calls "
        "per measurement; garbage collection before timing. "
        "Times are reported per call in ms."
    )
    print("Timings are specific to this environment and these inputs.")
    print()
    benchmark_field_arithmetic()
    benchmark_field_inversion()


if __name__ == "__main__":
    main()
