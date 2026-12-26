"""Benchmark exact minimal-polynomial calculations against SymPy.

Element construction and conversion of SymPy results are excluded from timing.
Each reported time is the median of five repetitions, with three calls per
repetition. Exact output equivalence is checked before measurements begin.
"""

from fractions import Fraction
from functools import partial
from statistics import median
from timeit import repeat

import sympy
from sympy import I, Poly, Rational, S, exp, minimal_polynomial, pi, sqrt, symbols
from sympy.polys.domains import QQ

from number_theory import (
    cyclotomic_field_degree,
    cyclotomic_field_minimal_polynomial,
    format_polynomial,
    quadratic_field_minimal_polynomial,
)

REPETITIONS = 5
NUMBER = 3
x = symbols("x")


def as_sympy_rational(value: int | Fraction):
    """Convert an exact Python rational to a SymPy rational."""
    value = Fraction(value)
    return Rational(value.numerator, value.denominator)


def sympy_coefficients(expression) -> tuple[Fraction, ...]:
    """Return ascending coefficients of the monic SymPy polynomial."""
    polynomial = Poly(expression, x, domain=QQ).monic()
    return tuple(
        Fraction(int(coefficient.p), int(coefficient.q))
        for coefficient in reversed(polynomial.all_coeffs())
    )


def measure(function) -> float:
    """Return median milliseconds per call over five repetitions."""
    timings = repeat(function, repeat=REPETITIONS, number=NUMBER)
    return median(timings) * 1000 / NUMBER


quadratic_cases = [
    (
        "sqrt(2)",
        2,
        (0, 1),
        sqrt(2),
    ),
    (
        "1 + 2*sqrt(3)",
        3,
        (1, 2),
        1 + 2 * sqrt(3),
    ),
    (
        "(1 + sqrt(5))/2",
        5,
        (Fraction(1, 2), Fraction(1, 2)),
        (1 + sqrt(5)) / 2,
    ),
    (
        "3 + 2*sqrt(7)",
        7,
        (3, 2),
        3 + 2 * sqrt(7),
    ),
    (
        "3",
        7,
        (3, 0),
        S(3),
    ),
    (
        "2 + (3/2)*i",
        -1,
        (2, Fraction(3, 2)),
        2 + Rational(3, 2) * I,
    ),
]

cyclotomic_cases = [
    ("zeta_5", 5, (0, 1)),
    ("zeta_5 + zeta_5^(-1)", 5, (0, 1, 0, 0, 1)),
    ("zeta_8", 8, (0, 1)),
    ("zeta_8 + zeta_8^(-1)", 8, (0, 1, 0, -1)),
    ("zeta_12 + zeta_12^(-1)", 12, (0, 2, 0, -1)),
    ("zeta_15", 15, (0, 1)),
    ("zeta_20 + zeta_20^(-1)", 20, (0, 2, 0, -1, 0, 1, 0, -1)),
]


def run_quadratic_benchmarks() -> None:
    print("\nQUADRATIC FIELD MINIMAL POLYNOMIALS")
    print("=" * 104)
    print(
        f"{'Element':<24} {'Field':>7} {'Element':>8} "
        f"{'Library ms':>12} {'SymPy ms':>12} {'Speed-up':>10}"
    )
    print("-" * 104)

    for description, d, element, sympy_element in quadratic_cases:
        library_call = partial(quadratic_field_minimal_polynomial, d, element)
        sympy_call = partial(minimal_polynomial, sympy_element, x)

        library_result = library_call()
        sympy_result = sympy_coefficients(sympy_call())

        if library_result != sympy_result:
            raise AssertionError(
                f"Exact result mismatch for quadratic case {description}: "
                f"{library_result} != {sympy_result}"
            )

        library_ms = measure(library_call)
        sympy_ms = measure(sympy_call)
        speed_up = sympy_ms / library_ms

        print(
            f"{description:<24} {2:>7} {len(library_result) - 1:>8} "
            f"{library_ms:>12.4f} {sympy_ms:>12.4f} {speed_up:>9.3f}x"
        )
        print(f"  Minimal polynomial: {format_polynomial(library_result)}")


def run_cyclotomic_benchmarks() -> None:
    print("\nCYCLOTOMIC FIELD MINIMAL POLYNOMIALS")
    print("=" * 104)
    print(
        f"{'Element':<30} {'Field':>7} {'Element':>8} "
        f"{'Library ms':>12} {'SymPy ms':>12} {'Speed-up':>10}"
    )
    print("-" * 104)

    for description, n, element in cyclotomic_cases:
        zeta = exp(2 * pi * I / n)
        sympy_element = sum(
            (
                as_sympy_rational(coefficient) * zeta**power
                for power, coefficient in enumerate(element)
            ),
            S.Zero,
        )

        library_call = partial(cyclotomic_field_minimal_polynomial, n, element)
        sympy_call = partial(minimal_polynomial, sympy_element, x)

        library_result = library_call()
        sympy_result = sympy_coefficients(sympy_call())

        if library_result != sympy_result:
            raise AssertionError(
                f"Exact result mismatch for cyclotomic case {description}: "
                f"{library_result} != {sympy_result}"
            )

        library_ms = measure(library_call)
        sympy_ms = measure(sympy_call)
        speed_up = sympy_ms / library_ms

        print(
            f"{description:<30} {cyclotomic_field_degree(n):>7} "
            f"{len(library_result) - 1:>8} "
            f"{library_ms:>12.4f} {sympy_ms:>12.4f} {speed_up:>9.3f}x"
        )
        print(f"  Minimal polynomial: {format_polynomial(library_result)}")


def main() -> None:
    print("EXACT MINIMAL POLYNOMIAL BENCHMARK")
    print(f"SymPy version: {sympy.__version__}")
    print(
        f"Measurement: median of {REPETITIONS} repetitions, "
        f"{NUMBER} calls per repetition"
    )
    print("All element construction and result conversion are excluded.")

    run_quadratic_benchmarks()
    run_cyclotomic_benchmarks()


if __name__ == "__main__":
    main()
