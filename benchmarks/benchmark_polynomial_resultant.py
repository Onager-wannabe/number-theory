"""Benchmark exact polynomial resultants against SymPy.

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
from sympy.polys.polytools import resultant as sympy_resultant

from number_theory.arithmetic.polynomial_invariants import (
    _polynomial_resultant_determinant,
    _polynomial_resultant_subresultant,
)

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
    ("Linear / linear", (-1, 1), (-2, 1)),
    ("Quadratic / linear", (1, 0, 1), (1, 1)),
    ("Quadratic / quadratic", (1, 0, 1), (1, 1, 1)),
    ("Quadratic / cubic", (1, 0, 1), (1, 1, 0, 1)),
    ("Cubic / quadratic", (2, -1, 0, 1), (1, 0, 1)),
    ("Cubic / cubic", (2, -1, 0, 1), (1, 0, -1, 1)),
    ("Cubic / quartic", (2, -1, 0, 1), (1, 0, -1, 0, 1)),
    ("Quartic / cubic", (1, 2, 0, -1, 1), (2, 0, 1, 1)),
    ("Quartic / quartic", (1, 2, 0, -1, 1), (2, 0, 1, 0, 1)),
    ("Degree 5 / degree 5", (1, -2, 0, 1, 0, 1), (2, 0, -1, 0, 1, 1)),
    ("Degree 6 / degree 5", (1, -2, 0, 1, 0, 0, 1), (2, 0, -1, 0, 1, 1)),
    (
        "Degree 8 / degree 7",
        (1, 0, -2, 0, 1, 0, 0, 1, 1),
        (2, -1, 0, 0, 1, 0, 1, 1),
    ),
    (
        "Rational coefficients",
        (Fraction(1, 2), Fraction(1, 3), 1),
        (Fraction(2, 5), 1, Fraction(-1, 2)),
    ),
    ("Common root", (-1, 0, 1), (-1, 1)),
]


def run_benchmarks() -> None:
    print("\nPOLYNOMIAL RESULTANTS")
    print("=" * 116)
    print(
        f"{'Case':<26} {'Degrees':>12} "
        f"{'Determinant':>13} {'Subresultant':>14} "
        f"{'SymPy':>12} {'Det. / subr.':>16}"
    )
    print("-" * 116)

    for description, f, g in cases:
        sympy_f = as_sympy_polynomial(f)
        sympy_g = as_sympy_polynomial(g)

        determinant_call = partial(_polynomial_resultant_determinant, f, g)
        subresultant_call = partial(_polynomial_resultant_subresultant, f, g)
        sympy_call = partial(sympy_resultant, sympy_f, sympy_g)

        determinant_result = determinant_call()
        subresultant_result = subresultant_call()
        sympy_result = as_fraction(sympy_call())

        if determinant_result != subresultant_result:
            raise AssertionError(
                f"Implementation mismatch for {description}: "
                f"{determinant_result} != {subresultant_result}"
            )

        if determinant_result != sympy_result:
            raise AssertionError(
                f"SymPy mismatch for {description}: "
                f"{determinant_result} != {sympy_result}"
            )

        determinant_ms = measure(determinant_call)
        subresultant_ms = measure(subresultant_call)
        sympy_ms = measure(sympy_call)
        speed_up = determinant_ms / subresultant_ms if subresultant_ms else float("inf")

        degree_f = len(f) - 1
        degree_g = len(g) - 1

        print(
            f"{description:<26} "
            f"{f'{degree_f} / {degree_g}':>12} "
            f"{determinant_ms:>13.4f} "
            f"{subresultant_ms:>14.4f} "
            f"{sympy_ms:>12.4f} "
            f"{speed_up:>15.3f}x"
        )
        print(f"  Resultant: {determinant_result}")


def main() -> None:
    print("EXACT POLYNOMIAL RESULTANT BENCHMARK")
    print(f"SymPy version: {sympy.__version__}")
    print(
        f"Measurement: median of {REPETITIONS} repetitions, "
        f"{NUMBER} calls per repetition"
    )
    print("Polynomial construction and result conversion are excluded.")
    print("All three implementations are checked for exact agreement.")

    run_benchmarks()


if __name__ == "__main__":
    main()
