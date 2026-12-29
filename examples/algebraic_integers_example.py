"""Worked examples of algebraic integers in quadratic and cyclotomic fields."""

from fractions import Fraction

from number_theory import (
    cyclotomic_field_is_integer,
    format_polynomial,
    quadratic_field_is_integer,
    quadratic_field_to_integer_basis,
    quadratic_integer_to_field_basis,
)


def main() -> None:
    print("ALGEBRAIC INTEGERS IN QUADRATIC FIELDS")
    print("=" * 60)

    d = 5
    omega = (Fraction(1, 2), Fraction(1, 2))
    integral = quadratic_field_is_integer(d, omega)
    integral_coordinates = quadratic_field_to_integer_basis(d, omega)
    round_trip = quadratic_integer_to_field_basis(d, integral_coordinates)

    print(f"Field: Q(sqrt({d}))")
    print(f"Element: {format_polynomial(omega, variable='s')}")
    print(f"Is the element an algebraic integer? {integral}")
    print(f"Integral-basis coordinates: {integral_coordinates}")
    print(
        "Converted back to the power basis: "
        f"{format_polynomial(round_trip, variable='s')}"
    )
    assert integral
    assert integral_coordinates == (0, 1)
    assert round_trip == omega

    non_integral = (Fraction(0), Fraction(1, 2))
    print(f"Element: {format_polynomial(non_integral, variable='s')}")
    print(
        "Is the element an algebraic integer? "
        f"{quadratic_field_is_integer(d, non_integral)}"
    )
    assert not quadratic_field_is_integer(d, non_integral)

    print("\nALGEBRAIC INTEGERS IN CYCLOTOMIC FIELDS")
    print("=" * 60)

    n = 5
    zeta = (Fraction(0), Fraction(1))
    rational_half = (Fraction(1, 2),)

    print(f"Field: Q(ζ_{n})")
    print(f"Generator: ζ_{n} = e^(2πi/{n})")
    print("Cyclotomic polynomial: Φ₅(x) = x⁴ + x³ + x² + x + 1")
    print(f"Element: {format_polynomial(zeta, variable='ζ')}")
    print(
        f"Is the element an algebraic integer? {cyclotomic_field_is_integer(n, zeta)}"
    )
    print(f"Element: {format_polynomial(rational_half, variable='zeta')}")
    print(
        "Is the element an algebraic integer? "
        f"{cyclotomic_field_is_integer(n, rational_half)}"
    )
    assert cyclotomic_field_is_integer(n, zeta)
    assert not cyclotomic_field_is_integer(n, rational_half)


if __name__ == "__main__":
    main()
