"""Examples of minimal polynomials in quadratic number fields."""

from fractions import Fraction

from number_theory import format_polynomial, quadratic_field_minimal_polynomial


def main() -> None:
    examples = [
        (2, (0, 1), "sqrt(2)"),
        (3, (1, 2), "1 + 2*sqrt(3)"),
        (5, (Fraction(1, 2), Fraction(1, 2)), "(1 + sqrt(5))/2"),
        (7, (3, 0), "3"),
        (-1, (2, Fraction(3, 2)), "2 + (3/2)*i"),
    ]

    print("MINIMAL POLYNOMIALS IN QUADRATIC FIELDS")
    print("=" * 72)

    for d, element, description in examples:
        polynomial = quadratic_field_minimal_polynomial(d, element)
        element_degree = len(polynomial) - 1
        print(f"\nField: Q(sqrt({d})) [degree 2]")
        print(f"Element: {description}  {element}")
        print(f"Element degree over Q: {element_degree}")
        print(f"Minimal polynomial: {format_polynomial(polynomial)}")


if __name__ == "__main__":
    main()
