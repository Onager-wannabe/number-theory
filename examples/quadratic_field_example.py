"""Examples of quadratic fields, integral bases, trace, and norm."""

from fractions import Fraction

from number_theory import (
    quadratic_field_add,
    quadratic_field_conjugate,
    quadratic_field_discriminant,
    quadratic_field_integral_basis,
    quadratic_field_inverse,
    quadratic_field_multiply,
    quadratic_field_norm,
    quadratic_field_trace,
    quadratic_integer_add,
    quadratic_integer_conjugate,
    quadratic_integer_multiply,
    quadratic_integer_norm,
    quadratic_integer_trace,
)


def demonstrate_field(d: int, element: tuple[int | Fraction, int | Fraction]) -> None:
    """Display field data and the conjugate, trace, and norm of an element."""
    conjugate = quadratic_field_conjugate(d, element)
    trace = quadratic_field_trace(d, element)
    norm = quadratic_field_norm(d, element)

    print(f"\nQ(sqrt({d}))")
    print("-" * 60)
    print(f"Discriminant: {quadratic_field_discriminant(d)}")
    print(f"Integral basis: {quadratic_field_integral_basis(d)}")
    print(f"Element (a, b): {element}")
    print(f"Conjugate: {conjugate}")
    print(f"Trace: {trace}")
    print(f"Norm: {norm}")


def main() -> None:
    print("QUADRATIC NUMBER FIELDS")
    print("=" * 60)

    demonstrate_field(2, (3, 2))
    demonstrate_field(5, (1, 1))

    print("\nARITHMETIC IN THE INTEGRAL BASIS")
    print("=" * 60)

    d = 5
    alpha = (2, 3)
    beta = (-1, 4)

    print(f"Field: Q(sqrt({d}))")
    print(f"Integral basis: {quadratic_field_integral_basis(d)}")
    print(f"alpha = {alpha}")
    print(f"beta = {beta}")
    print(f"alpha + beta: {quadratic_integer_add(d, alpha, beta)}")
    print(f"alpha * beta: {quadratic_integer_multiply(d, alpha, beta)}")
    print(f"Conjugate of alpha: {quadratic_integer_conjugate(d, alpha)}")
    print(f"Trace of alpha: {quadratic_integer_trace(d, alpha)}")
    print(f"Norm of alpha: {quadratic_integer_norm(d, alpha)}")

    print("\nEXACT RATIONAL COEFFICIENTS")
    print("=" * 60)

    d = 2
    element = (Fraction(1, 2), Fraction(2, 3))

    print(f"Element: {element[0]} + {element[1]}*sqrt({d})")
    other = (Fraction(1, 3), Fraction(-1, 2))
    print(f"Other element: {other}")
    print(f"Sum: {quadratic_field_add(d, element, other)}")
    print(f"Product: {quadratic_field_multiply(d, element, other)}")
    print(f"Inverse: {quadratic_field_inverse(d, element)}")
    print(f"Conjugate: {quadratic_field_conjugate(d, element)}")
    print(f"Trace: {quadratic_field_trace(d, element)}")
    print(f"Norm: {quadratic_field_norm(d, element)}")


if __name__ == "__main__":
    main()
