"""Verify the relation between principal ideal norms and algebraic norms."""

from number_theory.arithmetic.ideals import (
    quadratic_ideal_norm,
    quadratic_principal_ideal,
)
from number_theory.arithmetic.quadratic_field import quadratic_integer_norm


def main() -> None:
    d = 5

    examples = (
        ("omega", (0, 1), -1),
        ("2 + omega", (2, 1), 5),
        ("1 - 2*omega", (1, -2), -5),
    )

    print("Field: Q(√5)")
    print("Integral basis: (1, omega)")
    print()

    for name, element, expected_norm in examples:
        algebraic_norm = quadratic_integer_norm(d, element)
        ideal = quadratic_principal_ideal(d, element)
        ideal_norm = quadratic_ideal_norm(ideal)

        assert algebraic_norm == expected_norm
        assert ideal_norm == abs(algebraic_norm)

        print(f"Element: {name}")
        print(f"  Integral-basis coordinates: {element}")
        print(f"  Algebraic norm: {algebraic_norm}")
        print(f"  Principal ideal norm: {ideal_norm}")
        print("  Identity: passed")
        print()

    print("All principal ideal norm checks passed.")


if __name__ == "__main__":
    main()
