"""Benchmark integral and fractional quadratic ideal arithmetic."""

import gc
import platform
from fractions import Fraction
from statistics import median
from timeit import repeat

from number_theory import (
    FractionalQuadraticIdeal,
    QuadraticIdeal,
    quadratic_fractional_ideal_contains,
    quadratic_fractional_ideal_product,
    quadratic_ideal_contains,
    quadratic_ideal_inverse,
    quadratic_ideal_norm,
    quadratic_ideal_product,
    quadratic_ideal_sum,
    quadratic_principal_ideal,
)

REPETITIONS = 5
NUMBER = 1000

IDEAL = QuadraticIdeal(d=5, a=11, b=7, c=1)
PRINCIPAL = quadratic_principal_ideal(5, (2, 0))
EXPECTED_SUM = QuadraticIdeal(d=5, a=1, b=0, c=1)
EXPECTED_PRODUCT = QuadraticIdeal(d=5, a=22, b=14, c=2)
FRACTIONAL = FractionalQuadraticIdeal(IDEAL, 2)
INVERSE = quadratic_ideal_inverse(IDEAL)
UNIT_FRACTIONAL = FractionalQuadraticIdeal(
    QuadraticIdeal(d=5, a=1, b=0, c=1),
    1,
)


def construction():
    return QuadraticIdeal(d=5, a=11, b=7, c=1)


def membership():
    return quadratic_ideal_contains(IDEAL, (7, 1))


def norm():
    return quadratic_ideal_norm(IDEAL)


def principal_ideal():
    return quadratic_principal_ideal(5, (2, 0))


def ideal_sum():
    return quadratic_ideal_sum(PRINCIPAL, IDEAL)


def ideal_product():
    return quadratic_ideal_product(PRINCIPAL, IDEAL)


def fractional_construction():
    return FractionalQuadraticIdeal(IDEAL, 2)


def fractional_membership():
    return quadratic_fractional_ideal_contains(FRACTIONAL, (7, 1))


def fractional_norm():
    return FRACTIONAL.norm


def inverse_ideal():
    return quadratic_ideal_inverse(IDEAL)


def fractional_product():
    return quadratic_fractional_ideal_product(
        FractionalQuadraticIdeal(IDEAL, 1),
        INVERSE,
    )


def measure(function) -> float:
    """Return median execution time per call in microseconds."""
    gc.collect()
    timings = repeat(function, number=NUMBER, repeat=REPETITIONS)
    return median(timings) * 1_000_000 / NUMBER


def main() -> None:
    """Verify ideal arithmetic and benchmark each public operation."""
    assert construction() == IDEAL
    assert membership() is True
    assert quadratic_ideal_contains(IDEAL, (1, 0)) is False
    assert norm() == 11
    assert principal_ideal() == PRINCIPAL
    assert PRINCIPAL.norm == 4
    assert ideal_sum() == EXPECTED_SUM
    assert EXPECTED_SUM.norm == 1
    assert ideal_product() == EXPECTED_PRODUCT
    assert EXPECTED_PRODUCT.norm == PRINCIPAL.norm * IDEAL.norm == 44

    assert fractional_construction() == FRACTIONAL
    assert fractional_membership() is True
    assert fractional_norm() == IDEAL.norm / 4
    assert inverse_ideal() == INVERSE
    assert INVERSE.norm == Fraction(1, IDEAL.norm)
    assert fractional_product() == UNIT_FRACTIONAL

    cases = (
        ("Integral ideal construction", construction),
        ("Integral ideal membership", membership),
        ("Integral ideal norm", norm),
        ("Principal ideal construction", principal_ideal),
        ("Integral ideal sum", ideal_sum),
        ("Integral ideal product", ideal_product),
        ("Fractional ideal construction", fractional_construction),
        ("Fractional ideal membership", fractional_membership),
        ("Fractional ideal norm", fractional_norm),
        ("Inverse ideal", inverse_ideal),
        ("Fractional ideal product", fractional_product),
    )

    print("Quadratic integral and fractional ideal benchmark")
    print(f"Python version: {platform.python_version()}")
    print(
        f"Measurement: median of {REPETITIONS} repetitions, "
        f"{NUMBER} calls per repetition; garbage collection "
        "before each measurement. Times are microseconds per call."
    )
    print("All expected results verified before timing.")
    print()
    print(f"{'Operation':<36} {'Time (us)':>14}")
    print("-" * 52)

    for name, function in cases:
        elapsed = measure(function)
        print(f"{name:<36} {elapsed:14.4f}")


if __name__ == "__main__":
    main()
