"""Examples of minimal polynomials in cyclotomic fields."""

from number_theory import (
    cyclotomic_field_degree,
    cyclotomic_field_minimal_polynomial,
    format_polynomial,
)


def main() -> None:
    examples = [
        (5, (0, 1), "zeta_5"),
        (5, (0, 1, 0, 0, 1), "zeta_5 + zeta_5^(-1)"),
        (8, (0, 1), "zeta_8"),
        (8, (0, 1, 0, -1), "zeta_8 + zeta_8^(-1)"),
        (12, (0, 2, 0, -1), "zeta_12 + zeta_12^(-1)"),
        (15, (0, 1), "zeta_15"),
        (20, (0, 2, 0, -1, 0, 1, 0, -1), "zeta_20 + zeta_20^(-1)"),
    ]

    print("MINIMAL POLYNOMIALS IN CYCLOTOMIC FIELDS")
    print("=" * 72)

    for n, element, description in examples:
        polynomial = cyclotomic_field_minimal_polynomial(n, element)
        ambient_degree = cyclotomic_field_degree(n)
        element_degree = len(polynomial) - 1
        print(f"\nField: Q(zeta_{n}) [degree {ambient_degree}]")
        print(f"Element: {description}  {element}")
        print(f"Element degree over Q: {element_degree}")
        print(f"Minimal polynomial: {format_polynomial(polynomial)}")


if __name__ == "__main__":
    main()
