from number_theory.arithmetic.ideals import (
    quadratic_ideal_norm,
    quadratic_principal_ideal,
)
from number_theory.arithmetic.quadratic_field import (
    quadratic_field_fundamental_unit,
    quadratic_integer_multiply,
    quadratic_integer_norm,
)

D = 5

alpha = (2, 1)  # 2 + ω
unit = quadratic_field_fundamental_unit(D)
unit_inverse = (-1, 1)  # ω - 1

assert unit == (0, 1)
assert quadratic_integer_norm(D, unit) == -1
assert quadratic_integer_multiply(D, unit, unit_inverse) == (1, 0)

associate = quadratic_integer_multiply(D, unit, alpha)
assert associate == (1, 3)  # 1 + 3*ω

alpha_norm = quadratic_integer_norm(D, alpha)
associate_norm = quadratic_integer_norm(D, associate)

alpha_ideal = quadratic_principal_ideal(D, alpha)
associate_ideal = quadratic_principal_ideal(D, associate)

alpha_hnf = (alpha_ideal.a, alpha_ideal.b, alpha_ideal.c)
associate_hnf = (
    associate_ideal.a,
    associate_ideal.b,
    associate_ideal.c,
)

print("Field: Q(√5)")
print("Integral basis: (1, ω)")
print(f"Fundamental unit coordinates: {unit}")
print(f"Unit inverse coordinates: {unit_inverse}")
print(f"Product with inverse: {quadratic_integer_multiply(D, unit, unit_inverse)}")

print("\nOriginal generator:")
print(f"  Coordinates: {alpha}")
print(f"  Algebraic norm: {alpha_norm}")
print(f"  Ideal HNF: {alpha_hnf}")
print(f"  Ideal norm: {quadratic_ideal_norm(alpha_ideal)}")

print("\nAssociate generator:")
print(f"  Coordinates: {associate}")
print(f"  Algebraic norm: {associate_norm}")
print(f"  Ideal HNF: {associate_hnf}")
print(f"  Ideal norm: {quadratic_ideal_norm(associate_ideal)}")

assert alpha_norm == 5
assert associate_norm == -5
assert alpha_hnf == associate_hnf
assert quadratic_ideal_norm(alpha_ideal) == 5
assert quadratic_ideal_norm(associate_ideal) == 5

print("\nUnit inverse: passed")
print("Associate relation: passed")
print("Principal ideal equality: passed")
print("Absolute norm identity: passed")
print("\nAll unit and associate checks passed.")
