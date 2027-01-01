"""Examples of exact arithmetic in general number fields."""

from fractions import Fraction

from number_theory import NumberField


def main() -> None:
    print("QUADRATIC NUMBER FIELD")
    print("=" * 60)

    quadratic = NumberField((-2, 0, 1), irreducibility_prime=3)
    alpha = quadratic.generator

    print("Defining polynomial: x² − 2")
    print(f"Degree: {quadratic.degree}")
    print(f"Generator: {alpha}")
    print(f"Square: α² = {alpha**2}")
    print(f"Relation α² = 2: {alpha**2 == 2}")

    inverse = (1 + alpha).inverse()
    print(f"(1 + α)⁻¹ = {inverse}")
    print(f"(1 + α) · (1 + α)⁻¹ = {(1 + alpha) * inverse}")

    assert alpha**2 == quadratic.element((2,))
    assert (1 + alpha) * inverse == quadratic.one

    rational_element = quadratic.element((Fraction(1, 2), Fraction(2, 3)))
    print(f"Rational element: {rational_element}")
    print(f"Difference from itself: {rational_element - rational_element}")

    assert rational_element - rational_element == quadratic.zero

    print("\nCUBIC NUMBER FIELD")
    print("=" * 60)

    cubic = NumberField((-2, 0, 0, 1), irreducibility_prime=7)
    alpha = cubic.generator

    print("Defining polynomial: x³ − 2")
    print(f"Degree: {cubic.degree}")
    print(f"Generator: {alpha}")
    print(f"Cube: α³ = {alpha**3}")
    print(f"Relation α³ = 2: {alpha**3 == 2}")

    inverse = alpha.inverse()
    print(f"Inverse: α⁻¹ = {inverse}")
    print(f"Product: α · α⁻¹ = {alpha * inverse}")

    assert alpha**3 == cubic.element((2,))
    assert alpha * inverse == cubic.one


if __name__ == "__main__":
    main()
