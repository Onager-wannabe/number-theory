"""Computational verification for Exercise 1: Q(sqrt(3))."""

from fractions import Fraction

from number_theory import quadratic_field_integral_basis
from number_theory.arithmetic.quadratic_field import (
    quadratic_field_fundamental_unit,
    quadratic_field_is_integer,
    quadratic_field_norm,
)
from number_theory.arithmetic.real_quadratic_forms import (
    real_quadratic_field_class_number,
    real_quadratic_field_narrow_class_number,
    real_quadratic_field_reduced_form_cycles,
)


def main() -> None:
    d = 3

    # Ring of integers and integral basis.
    basis = quadratic_field_integral_basis(d)
    assert basis == ("1", "sqrt(d)")

    print(f"Field: Q(√{d})")
    print(f"Integral basis: {basis}")
    print(f"Ring of integers: Z[√{d}]")

    # Representative elements in rational power-basis coordinates.
    integral_elements = [
        (1, 0),
        (0, 1),
        (1, 1),
        (1, 2),
    ]
    non_integral_elements = [
        (1, Fraction(1, 2)),
        (Fraction(1, 2), 0),
        (Fraction(1, 2), Fraction(1, 2)),
    ]

    for element in integral_elements:
        assert quadratic_field_is_integer(d, element)

    for element in non_integral_elements:
        assert not quadratic_field_is_integer(d, element)

    print("Integral-element tests: passed")
    print("Non-integral-element tests: passed")

    # Fundamental unit and its norm.
    unit = quadratic_field_fundamental_unit(d)
    unit_norm = quadratic_field_norm(d, unit)

    assert unit == (2, 1)
    assert unit_norm == 1

    print(f"Fundamental unit (coordinates): {unit}")
    print(f"Fundamental unit: 2 + √{d}")
    print(f"Unit norm: {unit_norm}")

    # Reduction cycles and class numbers.
    cycles = real_quadratic_field_reduced_form_cycles(d)
    narrow_class_number = real_quadratic_field_narrow_class_number(d)
    class_number = real_quadratic_field_class_number(d)

    cycle_lengths = tuple(map(len, cycles))

    assert cycle_lengths == (2, 2)
    assert narrow_class_number == 2
    assert class_number == 1

    print(f"Reduction cycle lengths: {cycle_lengths}")
    print(f"Narrow class number: {narrow_class_number}")
    print(f"Ordinary class number: {class_number}")
    print("All computational checks passed.")


if __name__ == "__main__":
    main()
