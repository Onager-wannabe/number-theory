"""Worked examples of exact polynomial discriminants.

Run from the project root:

    python examples/polynomial_discriminant.py
"""

from fractions import Fraction

from number_theory import polynomial_discriminant


def main() -> None:
    # Example 1: a quadratic with two distinct real roots.
    # f(x) = x^2 - 1
    f = (-1, 0, 1)

    print("Example 1: quadratic with distinct roots")
    print("f(x) = x^2 - 1")
    print("Call: polynomial_discriminant(f)")

    result = polynomial_discriminant(f)
    expected = Fraction(4)

    assert result == expected
    print(f"Discriminant: {result}")
    print(f"Verified:     {result == expected}")

    # Example 2: a cubic with a repeated root.
    # g(x) = x^3 - 3x^2 + 3x - 1 = (x - 1)^3
    g = (-1, 3, -3, 1)

    print("Example 2: cubic with a repeated root")
    print("g(x) = x^3 - 3x^2 + 3x - 1 = (x - 1)^3")
    print("Call: polynomial_discriminant(g)")

    result = polynomial_discriminant(g)

    assert result == 0
    print(f"Discriminant: {result}")
    print(f"Verified:     {result == 0}")

    # Example 3: a quadratic with rational coefficients.
    # h(x) = x^2 + (2/5)x + 1/3
    h = (Fraction(1, 3), Fraction(2, 5), 1)

    print("Example 3: rational coefficients")
    print("h(x) = x^2 + (2/5)x + 1/3")
    print("Call: polynomial_discriminant(h)")

    result = polynomial_discriminant(h)
    expected = Fraction(-88, 75)

    assert result == expected
    print(f"Discriminant: {result}")
    print(f"Verified:     {result == expected}")


if __name__ == "__main__":
    main()
