"""Examples of narrow and ordinary class groups of real quadratic fields."""

from number_theory import (
    indefinite_quadratic_form_successor,
    quadratic_field_fundamental_unit,
    quadratic_integer_norm,
    real_quadratic_field_class_number,
    real_quadratic_field_narrow_class_number,
    real_quadratic_field_reduced_form_cycles,
)


def demonstrate_field(d: int) -> None:
    """Display the fundamental unit and class group data."""
    unit = quadratic_field_fundamental_unit(d)
    unit_norm = quadratic_integer_norm(d, unit)
    cycles = real_quadratic_field_reduced_form_cycles(d)
    narrow_class_number = real_quadratic_field_narrow_class_number(d)
    class_number = real_quadratic_field_class_number(d)

    forms = [form for cycle in cycles for form in cycle]
    assert len(forms) == len(set(forms))
    assert unit_norm in (-1, 1)
    assert narrow_class_number == len(cycles)

    for cycle in cycles:
        for index, form in enumerate(cycle):
            assert (
                indefinite_quadratic_form_successor(form)
                == (cycle[(index + 1) % len(cycle)])
            )

    expected_class_number = (
        narrow_class_number if unit_norm == -1 else narrow_class_number // 2
    )
    assert unit_norm != 1 or narrow_class_number % 2 == 0
    assert class_number == expected_class_number

    print(f"\nQ(√{d})")
    print("-" * 56)
    print(f"Fundamental unit coordinates: {unit}")
    print(f"Fundamental unit norm: {unit_norm}")
    print(f"Reduced-form cycle lengths: {tuple(map(len, cycles))}")
    print(f"Narrow class number: {narrow_class_number}")
    print(f"Ordinary class number: {class_number}")


def main() -> None:
    """Demonstrate real quadratic class groups."""
    print("REAL QUADRATIC CLASS GROUPS")
    print("=" * 56)

    for radicand in (3, 10, 30):
        demonstrate_field(radicand)


if __name__ == "__main__":
    main()
