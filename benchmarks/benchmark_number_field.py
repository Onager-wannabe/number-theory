"""Benchmark exact arithmetic in general number fields against SymPy."""

from __future__ import annotations

import gc
import platform
from fractions import Fraction
from statistics import median
from timeit import repeat

import sympy
from sympy import Poly, symbols

from number_theory import NumberField

X = symbols("x")


def measure(operation, *, number: int = 1000, repeats: int = 5) -> float:
    """Return the median execution time per operation."""
    gc_enabled = gc.isenabled()
    gc.disable()
    try:
        samples = repeat(operation, number=number, repeat=repeats)
    finally:
        if gc_enabled:
            gc.enable()
    return median(samples) / number


def sympy_coefficients(polynomial: Poly) -> tuple[Fraction, ...]:
    """Return polynomial coefficients in ascending order."""
    coefficients = tuple(
        Fraction(str(value)) for value in reversed(polynomial.all_coeffs())
    )
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients = coefficients[:-1]
    return coefficients


def field_cases():
    """Yield representative number fields of increasing degrees."""
    yield (
        "Quadratic field Q(√2), degree 2",
        NumberField((-2, 0, 1), irreducibility_prime=3),
        (Fraction(2, 3), Fraction(1, 2)),
        (Fraction(3, 5), Fraction(-2, 7)),
    )
    yield (
        "Cubic field Q(∛2), degree 3",
        NumberField((-2, 0, 0, 1), irreducibility_prime=7),
        (Fraction(2, 3), Fraction(1, 2), Fraction(-1, 3)),
        (Fraction(3, 5), Fraction(-2, 7), Fraction(1, 4)),
    )
    yield (
        "Quintic field x⁵ + x² + 1, degree 5",
        NumberField((1, 0, 1, 0, 0, 1), irreducibility_prime=2),
        (
            Fraction(2, 3),
            Fraction(1, 2),
            Fraction(-1, 3),
            Fraction(2, 5),
            Fraction(-1, 4),
        ),
        (
            Fraction(3, 5),
            Fraction(-2, 7),
            Fraction(1, 4),
            Fraction(-3, 8),
            Fraction(2, 9),
        ),
    )
    yield (
        "Sextic field x⁶ + x + 1, degree 6",
        NumberField((1, 1, 0, 0, 0, 0, 1), irreducibility_prime=2),
        (
            Fraction(2, 3),
            Fraction(1, 2),
            Fraction(-1, 3),
            Fraction(2, 5),
            Fraction(-1, 4),
            Fraction(3, 7),
        ),
        (
            Fraction(3, 5),
            Fraction(-2, 7),
            Fraction(1, 4),
            Fraction(-3, 8),
            Fraction(2, 9),
            Fraction(-1, 6),
        ),
    )


def benchmark_field_construction(field: NumberField) -> None:
    """Measure construction and modular irreducibility certification."""
    elapsed = measure(
        lambda: NumberField(
            field.defining_polynomial,
            irreducibility_prime=field.irreducibility_prime,
        ),
        number=100,
    )
    print(f"  Construction: {elapsed * 1_000_000:.2f} µs")


def benchmark_field_arithmetic(
    name: str,
    field: NumberField,
    alpha_coefficients: tuple[Fraction, ...],
    beta_coefficients: tuple[Fraction, ...],
) -> None:
    """Compare field arithmetic with SymPy polynomial arithmetic."""
    alpha = field.element(alpha_coefficients)
    beta = field.element(beta_coefficients)

    modulus = Poly(
        sum(
            coefficient * X**power
            for power, coefficient in enumerate(field.defining_polynomial)
        ),
        X,
        domain=sympy.QQ,
    )
    sympy_alpha = Poly(
        sum(
            coefficient * X**power
            for power, coefficient in enumerate(alpha_coefficients)
        ),
        X,
        domain=sympy.QQ,
    )
    sympy_beta = Poly(
        sum(
            coefficient * X**power
            for power, coefficient in enumerate(beta_coefficients)
        ),
        X,
        domain=sympy.QQ,
    )

    # Verify that both implementations produce identical exact results.
    expected_sum = (sympy_alpha + sympy_beta).rem(modulus)
    expected_product = (sympy_alpha * sympy_beta).rem(modulus)
    expected_inverse = sympy_alpha.invert(modulus)

    assert (alpha + beta).coefficients == sympy_coefficients(expected_sum)
    assert (alpha * beta).coefficients == sympy_coefficients(expected_product)
    assert alpha.inverse().coefficients == sympy_coefficients(expected_inverse)
    assert alpha * alpha.inverse() == field.one

    print(f"\n{name}")
    print("  NumberField:")
    print(f"    Addition:       {measure(lambda: alpha + beta) * 1_000_000:.2f} µs")
    print(f"    Multiplication: {measure(lambda: alpha * beta) * 1_000_000:.2f} µs")
    print(
        f"    Inversion:      {measure(alpha.inverse, number=500) * 1_000_000:.2f} µs"
    )

    print("  SymPy:")
    print(
        f"    Addition:       "
        f"{measure(lambda: (sympy_alpha + sympy_beta).rem(modulus)) * 1_000_000:.2f} µs"
    )
    print(
        f"    Multiplication: "
        f"{measure(lambda: (sympy_alpha * sympy_beta).rem(modulus)) * 1_000_000:.2f} µs"
    )
    print(
        f"    Inversion:      "
        f"{measure(lambda: sympy_alpha.invert(modulus), number=500) * 1_000_000:.2f} µs"
    )


def main() -> None:
    print("GENERAL NUMBER FIELD BENCHMARK")
    print("=" * 60)
    print(f"Python: {platform.python_version()}")
    print(f"SymPy:  {sympy.__version__}")
    print("Degrees: 2, 3, 5, 6")
    print("Timing: median of 5 runs; time reported per operation.")
    print("Correctness: exact results checked before timing.")

    for name, field, alpha, beta in field_cases():
        benchmark_field_construction(field)
        benchmark_field_arithmetic(name, field, alpha, beta)


if __name__ == "__main__":
    main()
