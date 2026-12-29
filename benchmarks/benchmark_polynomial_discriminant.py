"""Benchmark exact polynomial discriminants against SymPy.

Polynomial construction and SymPy result conversion are excluded from timing.
Each reported time is the median of five repetitions, with 500 calls per
repetition. Exact output equivalence is checked before measurements begin.
"""

from fractions import Fraction
from functools import partial
from statistics import median
from timeit import repeat

import sympy
from sympy import Poly, Rational, symbols
from sympy.polys.domains import QQ

from number_theory import polynomial_discriminant

REPETITIONS = 5
NUMBER = 500
x = symbols("x")


def as_sympy_polynomial(
    coefficients: tuple[int | Fraction, ...],
) -> Poly:
    """Construct a SymPy polynomial from ascending exact coefficients."""
    descending = [
        Rational(value.numerator, value.denominator)
        if isinstance(value, Fraction)
        else Rational(value)
        for value in reversed(coefficients)
    ]
    return Poly.from_list(descending, gens=x, domain=QQ)


def as_fraction(value) -> Fraction:
    """Convert an exact SymPy rational to fractions.Fraction."""
    return Fraction(int(value.p), int(value.q))


def measure(function) -> float:
    """Return median milliseconds per call over five repetitions."""
    timings = repeat(function, repeat=REPETITIONS, number=NUMBER)
    return median(timings) * 1000 / NUMBER


cases = [
    ("Linear", (-1, 1)),
    ("Quadratic", (-1, 0, 1)),
    ("Quadratic, negative", (1, 0, 1)),
    ("Cubic", (1, 0, -2, 1)),
    ("Quartic", (1, 0, 0, 0, 1)),
    ("Quintic", (1, -2, 0, 1, 0, 1)),
    ("Degree 6", (1, -2, 0, 1, 0, 0, 1)),
    ("Degree 8", (1, 0, -2, 0, 1, 0, 0, 1, 1)),
    (
        "Rational coefficients",
        (Fraction(1, 3), Fraction(2, 5), 1),
    ),
    ("Repeated root", (-1, 3, -3, 1)),
]


def run_benchmarks() -> None:
    print("\nPOLYNOMIAL DISCRIMINANTS")
    print("=" * 84)
    print(
        f"{'Case':<26} {'Degree':>8} "
        f"{'Library (ms)':>16} {'SymPy (ms)':>14} {'Speed-up':>12}"
    )
    print("-" * 84)

    for description, coefficients in cases:
        sympy_polynomial = as_sympy_polynomial(coefficients)
        library_call = partial(polynomial_discriminant, coefficients)
        sympy_call = sympy_polynomial.discriminant

        library_result = library_call()
        sympy_result = as_fraction(sympy_call())

        if library_result != sympy_result:
            raise AssertionError(
                f"SymPy mismatch for {description}: {library_result} != {sympy_result}"
            )

        library_ms = measure(library_call)
        sympy_ms = measure(sympy_call)
        speed_up = sympy_ms / library_ms if library_ms else float("inf")
        degree = len(coefficients) - 1

        print(
            f"{description:<26} "
            f"{degree:>8} "
            f"{library_ms:>16.4f} "
            f"{sympy_ms:>14.4f} "
            f"{speed_up:>11.3f}x"
        )
        print(f"  Discriminant: {library_result}")


def main() -> None:
    print("EXACT POLYNOMIAL DISCRIMINANT BENCHMARK")
    print(f"SymPy version: {sympy.__version__}")
    print(
        f"Measurement: median of {REPETITIONS} repetitions, "
        f"{NUMBER} calls per repetition"
    )
    print("Polynomial construction and result conversion are excluded.")
    print("Both implementations are checked for exact agreement.")

    run_benchmarks()


if __name__ == "__main__":
    main()
