"""Verify unique prime ideal factorisation in Q(sqrt(5))."""

from number_theory.arithmetic.ideals import (
    QuadraticIdeal,
    quadratic_ideal_norm,
    quadratic_ideal_prime_factorisation,
    quadratic_ideal_product,
    quadratic_prime_ideal_factorisation,
)

D = 5

unit_ideal = QuadraticIdeal(D, 1, 0, 1)

# Select one prime ideal above each rational prime.
q2 = quadratic_prime_ideal_factorisation(D, 2)[0][0]
q5 = quadratic_prime_ideal_factorisation(D, 5)[0][0]
q11 = quadratic_prime_ideal_factorisation(D, 11)[0][0]

# Construct I = q11^2 * q5 * q2.
ideal = unit_ideal
for prime_ideal, exponent in ((q11, 2), (q5, 1), (q2, 1)):
    for _ in range(exponent):
        ideal = quadratic_ideal_product(ideal, prime_ideal)

print("Field: Q(√5)")
print("Integral basis: (1, (1 + √5)/2)")
print()

print("Selected prime ideals:")
for name, prime_ideal in (("q2", q2), ("q5", q5), ("q11", q11)):
    print(
        f"  {name}: HNF = ({prime_ideal.a}, {prime_ideal.b}, "
        f"{prime_ideal.c}), norm = {quadratic_ideal_norm(prime_ideal)}"
    )

print()
print(f"Constructed ideal norm: {quadratic_ideal_norm(ideal)}")

factors = quadratic_ideal_prime_factorisation(ideal)

expected = {
    q2: 1,
    q5: 1,
    q11: 2,
}
actual = dict(factors)

assert actual == expected
assert len(factors) == 3

reconstructed = unit_ideal
norm_product = 1

print()
print("Prime ideal factorisation:")
for prime_ideal, exponent in factors:
    prime_norm = quadratic_ideal_norm(prime_ideal)
    norm_product *= prime_norm**exponent

    print(
        f"  HNF = ({prime_ideal.a}, {prime_ideal.b}, "
        f"{prime_ideal.c}), exponent = {exponent}, "
        f"norm = {prime_norm}"
    )

    for _ in range(exponent):
        reconstructed = quadratic_ideal_product(
            reconstructed,
            prime_ideal,
        )

assert reconstructed == ideal
assert norm_product == quadratic_ideal_norm(ideal)
assert norm_product == 11**2 * 5 * 4

print()
print(f"Product of prime ideal norms: {norm_product}")
print("Reconstruction: passed")
print("Exponents: passed")
print("Norm multiplicativity: passed")
print()
print("All unique prime ideal factorisation checks passed.")
