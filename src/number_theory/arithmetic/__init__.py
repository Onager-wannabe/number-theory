"""Elementary arithmetic algorithms."""

from number_theory.arithmetic.binomial import binomial_valuation
from number_theory.arithmetic.carmichael import carmichael_lambda
from number_theory.arithmetic.carmichael_number import is_carmichael_number
from number_theory.arithmetic.chinese_remainder import chinese_remainder_theorem
from number_theory.arithmetic.cyclotomic import cyclotomic_polynomial
from number_theory.arithmetic.cyclotomic_field import (
    cyclotomic_field_add,
    cyclotomic_field_conjugates,
    cyclotomic_field_degree,
    cyclotomic_field_inverse,
    cyclotomic_field_is_integer,
    cyclotomic_field_minimal_polynomial,
    cyclotomic_field_multiply,
    cyclotomic_field_norm,
    cyclotomic_field_reduce,
    cyclotomic_field_trace,
)
from number_theory.arithmetic.diophantine import solve_linear_diophantine
from number_theory.arithmetic.divisor_count import tau
from number_theory.arithmetic.divisor_sum import sigma
from number_theory.arithmetic.factorial import factorial_valuation
from number_theory.arithmetic.factorisation import prime_factorisation
from number_theory.arithmetic.gcd import (
    extended_gcd,
    gcd_euclidean,
    gcd_recursive,
)
from number_theory.arithmetic.ideals import (
    FractionalQuadraticIdeal,
    QuadraticIdeal,
    quadratic_fractional_ideal_contains,
    quadratic_fractional_ideal_product,
    quadratic_ideal_contains,
    quadratic_ideal_inverse,
    quadratic_ideal_norm,
    quadratic_ideal_prime_factorisation,
    quadratic_ideal_product,
    quadratic_ideal_sum,
    quadratic_prime_ideal_factorisation,
    quadratic_principal_ideal,
)
from number_theory.arithmetic.jacobi import jacobi_symbol
from number_theory.arithmetic.lcm import lcm
from number_theory.arithmetic.legendre import legendre_symbol
from number_theory.arithmetic.mobius import mobius
from number_theory.arithmetic.modular import mod_inverse
from number_theory.arithmetic.modular_exponentiation import modular_pow
from number_theory.arithmetic.multiplicative_order import (
    is_primitive_root,
    multiplicative_order,
    primitive_roots,
)
from number_theory.arithmetic.number_field import (
    NumberField,
    NumberFieldElement,
)
from number_theory.arithmetic.pell import (
    continued_fraction_sqrt,
    pell_fundamental_solution,
    pell_solutions,
)
from number_theory.arithmetic.polynomial import format_polynomial
from number_theory.arithmetic.polynomial_invariants import (
    polynomial_discriminant,
    polynomial_resultant,
)
from number_theory.arithmetic.primality import (
    is_prime,
    is_probable_prime,
    is_probable_prime_solovay_strassen,
)
from number_theory.arithmetic.quadratic_field import (
    is_squarefree,
    quadratic_field_add,
    quadratic_field_conjugate,
    quadratic_field_discriminant,
    quadratic_field_fundamental_unit,
    quadratic_field_integral_basis,
    quadratic_field_inverse,
    quadratic_field_is_integer,
    quadratic_field_minimal_polynomial,
    quadratic_field_multiply,
    quadratic_field_norm,
    quadratic_field_prime_splitting,
    quadratic_field_to_integer_basis,
    quadratic_field_trace,
    quadratic_integer_add,
    quadratic_integer_conjugate,
    quadratic_integer_multiply,
    quadratic_integer_norm,
    quadratic_integer_to_field_basis,
    quadratic_integer_trace,
)
from number_theory.arithmetic.quadratic_forms import (
    quadratic_field_class_group_invariants,
    quadratic_field_class_number,
    quadratic_field_reduced_forms,
    quadratic_form_compose,
    quadratic_form_to_ideal,
    reduced_positive_definite_binary_quadratic_forms,
)
from number_theory.arithmetic.real_quadratic_forms import (
    indefinite_quadratic_form_successor,
    real_quadratic_field_class_number,
    real_quadratic_field_narrow_class_number,
    real_quadratic_field_reduced_form_cycles,
    real_quadratic_form_to_ideal,
    reduced_indefinite_binary_quadratic_forms,
)
from number_theory.arithmetic.sieve import sieve_of_eratosthenes
from number_theory.arithmetic.totient import euler_totient
from number_theory.arithmetic.valuation import p_adic_valuation

__all__ = [
    "binomial_valuation",
    "carmichael_lambda",
    "continued_fraction_sqrt",
    "is_carmichael_number",
    "is_squarefree",
    "chinese_remainder_theorem",
    "cyclotomic_polynomial",
    "cyclotomic_field_reduce",
    "cyclotomic_field_multiply",
    "cyclotomic_field_minimal_polynomial",
    "cyclotomic_field_degree",
    "cyclotomic_field_inverse",
    "cyclotomic_field_is_integer",
    "cyclotomic_field_add",
    "cyclotomic_field_conjugates",
    "cyclotomic_field_norm",
    "cyclotomic_field_trace",
    "euler_totient",
    "format_polynomial",
    "polynomial_discriminant",
    "polynomial_resultant",
    "factorial_valuation",
    "extended_gcd",
    "gcd_euclidean",
    "gcd_recursive",
    "is_prime",
    "is_primitive_root",
    "is_probable_prime",
    "is_probable_prime_solovay_strassen",
    "jacobi_symbol",
    "legendre_symbol",
    "prime_factorisation",
    "sieve_of_eratosthenes",
    "sigma",
    "solve_linear_diophantine",
    "tau",
    "lcm",
    "mobius",
    "NumberField",
    "NumberFieldElement",
    "mod_inverse",
    "modular_pow",
    "multiplicative_order",
    "primitive_roots",
    "p_adic_valuation",
    "pell_fundamental_solution",
    "pell_solutions",
    "FractionalQuadraticIdeal",
    "QuadraticIdeal",
    "quadratic_fractional_ideal_contains",
    "quadratic_fractional_ideal_product",
    "quadratic_ideal_inverse",
    "quadratic_ideal_contains",
    "quadratic_ideal_norm",
    "quadratic_ideal_product",
    "quadratic_ideal_prime_factorisation",
    "quadratic_ideal_sum",
    "quadratic_principal_ideal",
    "quadratic_prime_ideal_factorisation",
    "quadratic_field_add",
    "quadratic_field_conjugate",
    "quadratic_field_inverse",
    "quadratic_field_multiply",
    "quadratic_field_discriminant",
    "quadratic_field_fundamental_unit",
    "quadratic_field_integral_basis",
    "quadratic_field_is_integer",
    "quadratic_field_to_integer_basis",
    "quadratic_field_minimal_polynomial",
    "quadratic_field_norm",
    "quadratic_form_compose",
    "quadratic_form_to_ideal",
    "quadratic_field_class_group_invariants",
    "quadratic_field_class_number",
    "quadratic_field_reduced_forms",
    "reduced_positive_definite_binary_quadratic_forms",
    "indefinite_quadratic_form_successor",
    "reduced_indefinite_binary_quadratic_forms",
    "real_quadratic_field_class_number",
    "real_quadratic_field_narrow_class_number",
    "real_quadratic_field_reduced_form_cycles",
    "real_quadratic_form_to_ideal",
    "quadratic_field_prime_splitting",
    "quadratic_field_trace",
    "quadratic_integer_add",
    "quadratic_integer_conjugate",
    "quadratic_integer_multiply",
    "quadratic_integer_norm",
    "quadratic_integer_trace",
    "quadratic_integer_to_field_basis",
]
