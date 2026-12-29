"""Compare determinant, subresultant, and hybrid resultant strategies."""

from fractions import Fraction
from functools import partial
from math import gcd, lcm
from statistics import median
from timeit import repeat

import sympy
from sympy import Poly, Rational, symbols
from sympy.polys.domains import QQ
from sympy.polys.polytools import resultant as sympy_resultant

from number_theory.arithmetic.polynomial_invariants import (
    _normalise_polynomial,
)

REPETITIONS = 5
NUMBER = 500
x = symbols("x")


def as_sympy_polynomial(coefficients):
    descending = [
        Rational(value.numerator, value.denominator)
        if isinstance(value, Fraction)
        else Rational(value)
        for value in reversed(coefficients)
    ]
    return Poly.from_list(descending, gens=x, domain=QQ)


def as_fraction(value):
    return Fraction(int(value.p), int(value.q))


def measure(function):
    timings = repeat(function, repeat=REPETITIONS, number=NUMBER)
    return median(timings) * 1000 / NUMBER


def determinant_normalised(first, second):
    if first == [Fraction(0)] or second == [Fraction(0)]:
        return Fraction(0)

    degree_f = len(first) - 1
    degree_g = len(second) - 1

    if degree_f == 0 and degree_g == 0:
        return Fraction(1)
    if degree_f == 0:
        return first[0] ** degree_g
    if degree_g == 0:
        return second[0] ** degree_f

    first_descending = first[::-1]
    second_descending = second[::-1]
    size = degree_f + degree_g
    matrix = [[Fraction(0) for _ in range(size)] for _ in range(size)]

    for row in range(degree_g):
        for index, coefficient in enumerate(first_descending):
            matrix[row][row + index] = coefficient

    for row in range(degree_f):
        for index, coefficient in enumerate(second_descending):
            matrix[degree_g + row][row + index] = coefficient

    from number_theory.arithmetic.polynomial_invariants import _determinant

    return _determinant(matrix)


def subresultant_normalised(first, second):
    if first == [Fraction(0)] or second == [Fraction(0)]:
        return Fraction(0)

    degree_f = len(first) - 1
    degree_g = len(second) - 1

    if degree_f == 0 and degree_g == 0:
        return Fraction(1)
    if degree_f == 0:
        return first[0] ** degree_g
    if degree_g == 0:
        return second[0] ** degree_f

    denominator_f = 1
    for coefficient in first:
        denominator_f = lcm(denominator_f, coefficient.denominator)

    denominator_g = 1
    for coefficient in second:
        denominator_g = lcm(denominator_g, coefficient.denominator)

    integer_f = [int(value * denominator_f) for value in first]
    integer_g = [int(value * denominator_g) for value in second]

    content_f = 0
    for coefficient in integer_f:
        content_f = gcd(content_f, abs(coefficient))

    content_g = 0
    for coefficient in integer_g:
        content_g = gcd(content_g, abs(coefficient))

    primitive_f = [value // content_f for value in integer_f]
    primitive_g = [value // content_g for value in integer_g]

    from number_theory.arithmetic.polynomial_arithmetic import (
        _polynomial_subresultants,
    )

    sequence, scalars = _polynomial_subresultants(primitive_f, primitive_g)
    integer_resultant = 0 if len(sequence[-1]) > 1 else scalars[-1]

    if degree_f < degree_g and (degree_f * degree_g) % 2:
        integer_resultant = -integer_resultant

    scale = Fraction(
        content_f**degree_g * content_g**degree_f,
        denominator_f**degree_g * denominator_g**degree_f,
    )
    return scale * integer_resultant


def hybrid_normalised(first, second):
    degree_sum = len(first) + len(second) - 2

    if degree_sum <= 3:
        return determinant_normalised(first, second)

    return subresultant_normalised(first, second)


def hybrid_resultant(f, g):
    first = _normalise_polynomial(f)
    second = _normalise_polynomial(g)
    return hybrid_normalised(first, second)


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


def run_benchmarks():
    print("\nPOLYNOMIAL RESULTANT STRATEGIES")
    print("=" * 112)
    print(
        f"{'Case':<26} {'Degrees':>12} "
        f"{'Determinant':>13} {'Subresultant':>14} "
        f"{'Hybrid':>12} {'SymPy':>12}"
    )
    print("-" * 112)

    for description, f, g in cases:
        sympy_f = as_sympy_polynomial(f)
        sympy_g = as_sympy_polynomial(g)

        first = _normalise_polynomial(f)
        second = _normalise_polynomial(g)

        determinant_call = partial(determinant_normalised, first, second)
        subresultant_call = partial(subresultant_normalised, first, second)
        hybrid_call = partial(hybrid_normalised, first, second)
        sympy_call = partial(sympy_resultant, sympy_f, sympy_g)

        expected = determinant_call()
        results = (
            subresultant_call(),
            hybrid_call(),
            as_fraction(sympy_call()),
        )

        if any(result != expected for result in results):
            raise AssertionError(
                f"Result mismatch for {description}: "
                f"determinant={expected}, others={results}"
            )

        timings = (
            measure(determinant_call),
            measure(subresultant_call),
            measure(hybrid_call),
            measure(sympy_call),
        )

        degree_f = len(f) - 1
        degree_g = len(g) - 1

        print(
            f"{description:<26} "
            f"{f'{degree_f} / {degree_g}':>12} "
            f"{timings[0]:>13.4f} "
            f"{timings[1]:>14.4f} "
            f"{timings[2]:>12.4f} "
            f"{timings[3]:>12.4f}"
        )


def main():
    print("EXACT POLYNOMIAL RESULTANT STRATEGY BENCHMARK")
    print(f"SymPy version: {sympy.__version__}")
    print(
        f"Measurement: median of {REPETITIONS} repetitions, "
        f"{NUMBER} calls per repetition"
    )
    print(
        "Polynomial construction, input normalisation, and "
        "SymPy result conversion are excluded."
    )
    print("All three library strategies are timed on the same normalised inputs.")
    print("All strategies are checked for exact agreement.")
    run_benchmarks()


if __name__ == "__main__":
    main()
