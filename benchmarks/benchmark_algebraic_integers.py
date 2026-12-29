"""Benchmark algebraic-integer tests against SymPy minimal-polynomial tests.

The methods are not algorithmically equivalent: this library uses
field-specific integral-basis criteria, whereas the SymPy reference computes
a minimal polynomial. The timings are therefore contextual.
"""

import gc
import platform
from fractions import Fraction
from statistics import median
from timeit import repeat

import sympy
from sympy import I, Poly, Rational, exp, minimal_polynomial, pi, sqrt, symbols

from number_theory import (
    cyclotomic_field_is_integer,
    format_polynomial,
    quadratic_field_is_integer,
)

X = symbols("x")
REPETITIONS = 5


def measure(function, number: int) -> float:
    """Return median execution time per call in milliseconds."""
    gc.collect()
    timings = repeat(function, number=number, repeat=REPETITIONS)
    return median(timings) * 1000 / number


def sympy_minimal_polynomial(expression) -> tuple[Fraction, ...]:
    """Return SymPy's minimal polynomial in ascending coefficient order."""
    polynomial = Poly(minimal_polynomial(expression, X), X, domain=sympy.QQ)
    return tuple(
        Fraction(int(coefficient.p), int(coefficient.q))
        for coefficient in reversed(polynomial.all_coeffs())
    )


def sympy_is_algebraic_integer(expression) -> bool:
    """Test integrality using the monic minimal-polynomial criterion."""
    coefficients = sympy_minimal_polynomial(expression)
    return coefficients[-1] == 1 and all(
        coefficient.denominator == 1 for coefficient in coefficients
    )


def quadratic_cases():
    """Yield exact quadratic-field inputs and equivalent SymPy expressions."""
    cases = (
        (2, (Fraction(0), Fraction(1))),
        (2, (Fraction(0), Fraction(1, 2))),
        (5, (Fraction(1, 2), Fraction(1, 2))),
        (5, (Fraction(0), Fraction(1, 2))),
    )
    for d, element in cases:
        expression = Rational(element[0].numerator, element[0].denominator) + Rational(
            element[1].numerator, element[1].denominator
        ) * sqrt(d)
        yield d, element, expression


def cyclotomic_cases():
    """Yield exact cyclotomic-field inputs and equivalent SymPy expressions."""
    cases = (
        (5, (Fraction(0), Fraction(1))),
        (5, (Fraction(1, 2),)),
        (8, (Fraction(0), Fraction(1))),
        (8, (Fraction(0), Fraction(1, 2))),
    )
    for n, element in cases:
        zeta = exp(2 * pi * I / n)
        expression = sum(
            Rational(coefficient.numerator, coefficient.denominator) * zeta**i
            for i, coefficient in enumerate(element)
        )
        yield n, element, expression


def benchmark_quadratic() -> None:
    """Compare quadratic-field membership tests with SymPy."""
    print("\nQUADRATIC FIELD ALGEBRAIC-INTEGER TEST")
    print("=" * 76)

    for d, element, expression in quadratic_cases():
        expected = sympy_is_algebraic_integer(expression)
        actual = quadratic_field_is_integer(d, element)
        assert actual == expected

        library_time = measure(
            lambda d=d, element=element: quadratic_field_is_integer(d, element),
            number=1000,
        )
        sympy_time = measure(
            lambda expression=expression: sympy_is_algebraic_integer(expression),
            number=20,
        )
        minimal_polynomial = sympy_minimal_polynomial(expression)

        print(f"\nField: Q(sqrt({d}))")
        print(f"Element: {format_polynomial(element, variable='s')}")
        print(f"Minimal polynomial: {format_polynomial(minimal_polynomial)}")
        print(f"Algebraic integer: {actual}")
        print(
            f"Library: {library_time:.6f} ms; SymPy: {sympy_time:.6f} ms; "
            f"ratio: {sympy_time / library_time:.2f}x"
        )


def benchmark_cyclotomic() -> None:
    """Compare cyclotomic-field membership tests with SymPy."""
    print("\nCYCLOTOMIC FIELD ALGEBRAIC-INTEGER TEST")
    print("=" * 76)

    for n, element, expression in cyclotomic_cases():
        expected = sympy_is_algebraic_integer(expression)
        actual = cyclotomic_field_is_integer(n, element)
        assert actual == expected

        library_time = measure(
            lambda n=n, element=element: cyclotomic_field_is_integer(n, element),
            number=1000,
        )
        sympy_time = measure(
            lambda expression=expression: sympy_is_algebraic_integer(expression),
            number=20,
        )
        minimal_polynomial = sympy_minimal_polynomial(expression)

        print(f"\nField: Q(zeta_{n})")
        print(f"Element: {format_polynomial(element, variable='zeta')}")
        print(f"Minimal polynomial: {format_polynomial(minimal_polynomial)}")
        print(f"Algebraic integer: {actual}")
        print(
            f"Library: {library_time:.6f} ms; SymPy: {sympy_time:.6f} ms; "
            f"ratio: {sympy_time / library_time:.2f}x"
        )


def main() -> None:
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: median of 5 repetitions; 1,000 library calls and "
        "20 SymPy calls per repetition; garbage collection before timing. "
        "Times are reported per call in ms."
    )
    print(
        "The methods perform different work: field-specific membership "
        "tests versus minimal-polynomial construction."
    )
    benchmark_quadratic()
    benchmark_cyclotomic()


if __name__ == "__main__":
    main()
