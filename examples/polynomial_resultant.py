"""Worked examples of exact polynomial resultants.

Run from the project root:

    python examples/polynomial_resultant.py
"""

from fractions import Fraction

from number_theory import polynomial_resultant


def main() -> None:
    # Example 1: two polynomials with rational coefficients.
    # f(x) = x^2 + (2/5)x + 1/3
    # g(x) = -2x^3 - 3x + 2
    f = (Fraction(1, 3), Fraction(2, 5), 1)
    g = (2, -3, 0, -2)

    print("Example 1: rational coefficients")
    print("f(x) = x^2 + (2/5)x + 1/3")
    print("g(x) = -2x^3 - 3x + 2")
    print("Call: polynomial_resultant(f, g)")

    result = polynomial_resultant(f, g)
    expected = Fraction(24269, 3375)

    assert result == expected
    print(f"Resultant: {result}")
    print(f"Verified:  {result == expected}")

    # Example 2: polynomials sharing the root x = 1.
    # f(x) = x - 1
    # g(x) = x^2 - 3x + 2 = (x - 1)(x - 2)
    f = (-1, 1)
    g = (2, -3, 1)

    print("Example 2: common root")
    print("f(x) = x - 1")
    print("g(x) = x^2 - 3x + 2 = (x - 1)(x - 2)")
    print("Call: polynomial_resultant(f, g)")

    result = polynomial_resultant(f, g)

    assert result == 0
    print(f"Resultant: {result}")
    print(f"Verified:  {result == 0}")


if __name__ == "__main__":
    main()
