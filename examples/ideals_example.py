"""Worked example of integral and fractional ideal arithmetic in Q(sqrt(5))."""

from number_theory import (
    FractionalQuadraticIdeal,
    QuadraticIdeal,
    quadratic_fractional_ideal_contains,
    quadratic_fractional_ideal_product,
    quadratic_ideal_contains,
    quadratic_ideal_inverse,
    quadratic_ideal_norm,
    quadratic_ideal_product,
    quadratic_ideal_sum,
    quadratic_principal_ideal,
)


def main() -> None:
    """Demonstrate integral ideals, fractional ideals and ideal inverses."""
    ideal = QuadraticIdeal(d=5, a=11, b=7, c=1)
    principal = quadratic_principal_ideal(5, (2, 0))

    summed = quadratic_ideal_sum(principal, ideal)
    product = quadratic_ideal_product(principal, ideal)

    inverse = quadratic_ideal_inverse(ideal)
    fractional_product = quadratic_fractional_ideal_product(
        FractionalQuadraticIdeal(ideal, 1),
        inverse,
    )

    print("Quadratic field: Q(√5)")
    print("Integral basis: 1, ω")
    print("Ideal I = (11, ω − 4)")
    print(f"I HNF parameters: ({ideal.a}, {ideal.b}, {ideal.c})")
    print(f"I contains ω − 4: {quadratic_ideal_contains(ideal, (7, 1))}")
    print(f"I contains 1: {quadratic_ideal_contains(ideal, (1, 0))}")
    print(f"Norm of I: {quadratic_ideal_norm(ideal)}")
    print()
    print("Principal ideal J = (2)")
    print(f"J HNF parameters: ({principal.a}, {principal.b}, {principal.c})")
    print(f"Norm of J: {principal.norm}")
    print()
    print("Integral ideal sum J + I")
    print(f"HNF parameters: ({summed.a}, {summed.b}, {summed.c})")
    print(f"Norm: {summed.norm}")
    print()
    print("Integral ideal product J · I")
    print(f"HNF parameters: ({product.a}, {product.b}, {product.c})")
    print(f"Norm: {product.norm}")
    print(f"Product norm identity: {product.norm == principal.norm * ideal.norm}")
    print()
    print("Fractional inverse I⁻¹")
    print(
        f"Numerator HNF: ({inverse.numerator.a}, "
        f"{inverse.numerator.b}, {inverse.numerator.c})"
    )
    print(f"Denominator: {inverse.denominator}")
    print(f"Fractional norm: {inverse.norm}")
    print(f"1 ∈ I⁻¹: {inverse.contains((1, 0))}")
    print()
    print("Fractional product I · I⁻¹")
    print(
        f"Numerator HNF: ({fractional_product.numerator.a}, "
        f"{fractional_product.numerator.b}, "
        f"{fractional_product.numerator.c})"
    )
    print(f"Denominator: {fractional_product.denominator}")
    print(f"Norm: {fractional_product.norm}")
    unit_ideal = FractionalQuadraticIdeal(
        QuadraticIdeal(5, 1, 0, 1),
        1,
    )
    print(f"Identity I · I⁻¹ = 𝒪_K: {fractional_product == unit_ideal}")
    print(
        "Fractional membership test: "
        f"{quadratic_fractional_ideal_contains(inverse, (1, 0))}"
    )


if __name__ == "__main__":
    main()
