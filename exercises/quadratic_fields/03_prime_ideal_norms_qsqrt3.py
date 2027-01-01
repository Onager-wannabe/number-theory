"""Verify prime ideal norms in Q(sqrt(3))."""

from number_theory.arithmetic.ideals import (
    QuadraticIdeal,
    quadratic_ideal_norm,
    quadratic_ideal_product,
    quadratic_prime_ideal_factorisation,
    quadratic_principal_ideal,
)

D = 3

expected = {
    2: ("ramified", (2,)),
    3: ("ramified", (3,)),
    5: ("inert", (25,)),
    11: ("split", (11, 11)),
}

unit_ideal = QuadraticIdeal(D, 1, 0, 1)

print("Field: Q(√3)")
print("Integral basis: (1, √3)")
print()

for p, (splitting_type, expected_norms) in expected.items():
    factors = quadratic_prime_ideal_factorisation(D, p)
    principal_ideal = quadratic_principal_ideal(D, (p, 0))

    reconstructed = unit_ideal
    norm_product = 1
    prime_norms = []

    for prime_ideal, exponent in factors:
        prime_norm = quadratic_ideal_norm(prime_ideal)
        prime_norms.append(prime_norm)
        norm_product *= prime_norm**exponent

        for _ in range(exponent):
            reconstructed = quadratic_ideal_product(
                reconstructed,
                prime_ideal,
            )

    assert tuple(sorted(prime_norms)) == tuple(sorted(expected_norms))
    assert reconstructed == principal_ideal
    assert norm_product == p**2
    assert quadratic_ideal_norm(principal_ideal) == p**2

    print(f"p = {p}: {splitting_type}")
    for prime_ideal, exponent in factors:
        print(
            f"  HNF = ({prime_ideal.a}, {prime_ideal.b}, "
            f"{prime_ideal.c}), exponent = {exponent}, "
            f"norm = {quadratic_ideal_norm(prime_ideal)}"
        )
    print(f"  Norm of (p): {quadratic_ideal_norm(principal_ideal)}")
    print(f"  Product of prime ideal norms: {norm_product}")
    print("  Reconstruction: passed")
    print()

print("All prime ideal norm checks passed.")
