from fractions import Fraction

from number_theory import (
    IntegerMatrix,
    LinearSystemSolution,
    NumberField,
    NumberFieldElement,
    RationalMatrix,
    chinese_remainder_theorem,
    extended_gcd,
    gcd_euclidean,
    gcd_recursive,
    is_carmichael_number,
    is_prime,
    is_probable_prime,
    is_probable_prime_solovay_strassen,
    matrix_determinant,
    matrix_hermite_normal_form,
    matrix_identity,
    matrix_inverse,
    matrix_kernel,
    matrix_rank,
    matrix_rref,
    matrix_solve,
    modular_pow,
    polynomial_discriminant,
    solve_linear_diophantine,
)
from number_theory.arithmetic import NumberField as ArithmeticNumberField
from number_theory.arithmetic import (
    NumberFieldElement as ArithmeticNumberFieldElement,
)
from number_theory.arithmetic import (
    chinese_remainder_theorem as arithmetic_chinese_remainder_theorem,
)
from number_theory.arithmetic import (
    extended_gcd as arithmetic_extended_gcd,
)
from number_theory.arithmetic import (
    gcd_euclidean as arithmetic_gcd_euclidean,
)
from number_theory.arithmetic import (
    gcd_recursive as arithmetic_gcd_recursive,
)
from number_theory.arithmetic import (
    is_carmichael_number as arithmetic_is_carmichael_number,
)
from number_theory.arithmetic import (
    is_prime as arithmetic_is_prime,
)
from number_theory.arithmetic import is_probable_prime as arithmetic_is_probable_prime
from number_theory.arithmetic import (
    is_probable_prime_solovay_strassen as arithmetic_solovay_strassen,
)
from number_theory.arithmetic import (
    modular_pow as arithmetic_modular_pow,
)
from number_theory.arithmetic import (
    polynomial_discriminant as arithmetic_polynomial_discriminant,
)
from number_theory.arithmetic import (
    solve_linear_diophantine as arithmetic_solve_linear_diophantine,
)
from number_theory.linear_algebra import LinearSystemSolution as LinearAlgebraSolution
from number_theory.linear_algebra import RationalMatrix as LinearAlgebraMatrix
from number_theory.linear_algebra import (
    matrix_determinant as linear_algebra_determinant,
)


def test_number_field_public_api():
    assert ArithmeticNumberField is NumberField
    assert ArithmeticNumberFieldElement is NumberFieldElement

    field = NumberField((-2, 0, 1), irreducibility_prime=3)
    assert isinstance(field.generator, NumberFieldElement)


def test_top_level_exports():
    assert gcd_euclidean(252, 105) == 21
    assert gcd_recursive(252, 105) == 21
    assert extended_gcd(252, 105) == (21, -2, 5)
    assert modular_pow(2, 10, 1000) == 24
    assert polynomial_discriminant((-1, 0, 1)) == 4
    assert solve_linear_diophantine(15, 25, 5) == (2, -1)
    assert is_prime(97) is True
    assert is_prime(100) is False
    assert is_carmichael_number(561) is True
    assert is_probable_prime(97) is True
    assert is_probable_prime(100) is False
    assert is_probable_prime_solovay_strassen(97) is True


def test_arithmetic_exports():
    assert arithmetic_gcd_euclidean(252, 105) == 21
    assert arithmetic_gcd_recursive(252, 105) == 21
    assert arithmetic_extended_gcd(252, 105) == (21, -2, 5)
    assert arithmetic_modular_pow(2, 10, 1000) == 24
    assert arithmetic_polynomial_discriminant((-1, 0, 1)) == 4
    assert arithmetic_solve_linear_diophantine(15, 25, 5) == (2, -1)
    assert arithmetic_is_prime(97) is True
    assert arithmetic_is_prime(100) is False
    assert arithmetic_is_carmichael_number(561) is True
    assert arithmetic_is_probable_prime(97) is True
    assert arithmetic_is_probable_prime(100) is False
    assert arithmetic_solovay_strassen(97) is True


def test_top_level_all():
    from number_theory import __all__

    assert set(__all__) == {
        "IntegerMatrix",
        "LinearSystemSolution",
        "RationalMatrix",
        "matrix_determinant",
        "matrix_inverse",
        "matrix_identity",
        "matrix_hermite_normal_form",
        "matrix_kernel",
        "matrix_rank",
        "matrix_rref",
        "matrix_solve",
        "binomial_valuation",
        "carmichael_lambda",
        "chinese_remainder_theorem",
        "cyclotomic_polynomial",
        "cyclotomic_field_add",
        "cyclotomic_field_inverse",
        "cyclotomic_field_conjugates",
        "cyclotomic_field_norm",
        "cyclotomic_field_trace",
        "cyclotomic_field_degree",
        "cyclotomic_field_is_integer",
        "cyclotomic_field_multiply",
        "cyclotomic_field_minimal_polynomial",
        "cyclotomic_field_reduce",
        "euler_totient",
        "format_polynomial",
        "polynomial_discriminant",
        "polynomial_resultant",
        "factorial_valuation",
        "extended_gcd",
        "gcd_euclidean",
        "gcd_recursive",
        "is_prime",
        "is_carmichael_number",
        "is_squarefree",
        "is_primitive_root",
        "multiplicative_order",
        "primitive_roots",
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
        "p_adic_valuation",
        "continued_fraction_sqrt",
        "pell_fundamental_solution",
        "pell_solutions",
        "FractionalQuadraticIdeal",
        "QuadraticIdeal",
        "quadratic_fractional_ideal_contains",
        "quadratic_fractional_ideal_product",
        "quadratic_ideal_inverse",
        "quadratic_ideal_contains",
        "quadratic_ideal_norm",
        "quadratic_principal_ideal",
        "quadratic_prime_ideal_factorisation",
        "quadratic_ideal_prime_factorisation",
        "quadratic_ideal_sum",
        "quadratic_ideal_product",
        "quadratic_field_discriminant",
        "quadratic_field_fundamental_unit",
        "quadratic_field_is_integer",
        "quadratic_field_to_integer_basis",
        "quadratic_integer_to_field_basis",
        "quadratic_field_integral_basis",
        "quadratic_field_add",
        "quadratic_field_conjugate",
        "quadratic_field_inverse",
        "quadratic_field_multiply",
        "quadratic_field_norm",
        "quadratic_field_minimal_polynomial",
        "quadratic_field_class_group_invariants",
        "quadratic_field_class_number",
        "quadratic_form_compose",
        "quadratic_form_to_ideal",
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
        "quadratic_integer_multiply",
        "quadratic_integer_conjugate",
        "quadratic_integer_norm",
        "quadratic_integer_trace",
    }


def test_arithmetic_all():
    from number_theory.arithmetic import __all__

    assert set(__all__) == {
        "binomial_valuation",
        "carmichael_lambda",
        "chinese_remainder_theorem",
        "cyclotomic_polynomial",
        "cyclotomic_field_add",
        "cyclotomic_field_inverse",
        "cyclotomic_field_conjugates",
        "cyclotomic_field_norm",
        "cyclotomic_field_trace",
        "cyclotomic_field_degree",
        "cyclotomic_field_is_integer",
        "cyclotomic_field_multiply",
        "cyclotomic_field_minimal_polynomial",
        "cyclotomic_field_reduce",
        "euler_totient",
        "format_polynomial",
        "polynomial_discriminant",
        "polynomial_resultant",
        "factorial_valuation",
        "extended_gcd",
        "gcd_euclidean",
        "gcd_recursive",
        "is_prime",
        "is_carmichael_number",
        "is_squarefree",
        "is_primitive_root",
        "multiplicative_order",
        "primitive_roots",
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
        "p_adic_valuation",
        "continued_fraction_sqrt",
        "pell_fundamental_solution",
        "pell_solutions",
        "FractionalQuadraticIdeal",
        "QuadraticIdeal",
        "quadratic_fractional_ideal_contains",
        "quadratic_fractional_ideal_product",
        "quadratic_ideal_inverse",
        "quadratic_ideal_contains",
        "quadratic_ideal_norm",
        "quadratic_principal_ideal",
        "quadratic_prime_ideal_factorisation",
        "quadratic_ideal_prime_factorisation",
        "quadratic_ideal_sum",
        "quadratic_ideal_product",
        "quadratic_field_discriminant",
        "quadratic_field_fundamental_unit",
        "quadratic_field_is_integer",
        "quadratic_field_to_integer_basis",
        "quadratic_integer_to_field_basis",
        "quadratic_field_integral_basis",
        "quadratic_field_add",
        "quadratic_field_conjugate",
        "quadratic_field_inverse",
        "quadratic_field_multiply",
        "quadratic_field_norm",
        "quadratic_field_minimal_polynomial",
        "quadratic_form_compose",
        "quadratic_field_class_group_invariants",
        "quadratic_field_class_number",
        "quadratic_form_to_ideal",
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
        "quadratic_integer_multiply",
        "quadratic_integer_conjugate",
        "quadratic_integer_norm",
        "quadratic_integer_trace",
    }


def test_sieve_of_eratosthenes_public_api():
    from number_theory import __all__ as top_level_all
    from number_theory import sieve_of_eratosthenes
    from number_theory.arithmetic import __all__ as arithmetic_all
    from number_theory.arithmetic import sieve_of_eratosthenes as arithmetic_sieve

    expected = [2, 3, 5, 7]

    assert sieve_of_eratosthenes(10) == expected
    assert arithmetic_sieve(10) == expected
    assert "sieve_of_eratosthenes" in top_level_all
    assert "sieve_of_eratosthenes" in arithmetic_all


def test_prime_factorisation_public_api() -> None:
    from number_theory import __all__ as top_level_all
    from number_theory import prime_factorisation
    from number_theory.arithmetic import __all__ as arithmetic_all
    from number_theory.arithmetic import prime_factorisation as arithmetic_factorisation

    expected = {2: 3, 3: 2, 5: 1}

    assert prime_factorisation(360) == expected
    assert arithmetic_factorisation(360) == expected
    assert "prime_factorisation" in top_level_all
    assert "prime_factorisation" in arithmetic_all


def test_euler_totient_public_api():
    from number_theory import euler_totient
    from number_theory.arithmetic import euler_totient as arithmetic_euler_totient

    assert euler_totient(12) == 4
    assert arithmetic_euler_totient(12) == 4


def test_mobius_public_api() -> None:
    from number_theory import mobius as top_level_mobius
    from number_theory.arithmetic import mobius as arithmetic_mobius

    assert top_level_mobius is arithmetic_mobius
    assert top_level_mobius(1) == 1
    assert top_level_mobius(6) == 1
    assert top_level_mobius(12) == 0


def test_sigma_public_api() -> None:
    from number_theory import sigma as top_level_sigma
    from number_theory.arithmetic import sigma as arithmetic_sigma

    assert top_level_sigma is arithmetic_sigma
    assert top_level_sigma(1) == 1
    assert top_level_sigma(12) == 28
    assert top_level_sigma(28) == 56


def test_tau_public_api() -> None:
    from number_theory import tau as top_level_tau
    from number_theory.arithmetic import tau as arithmetic_tau

    assert top_level_tau is arithmetic_tau
    assert top_level_tau(1) == 1
    assert top_level_tau(12) == 6
    assert top_level_tau(360) == 24


def test_carmichael_lambda_public_api() -> None:
    from number_theory import carmichael_lambda as top_level_lambda
    from number_theory.arithmetic import carmichael_lambda as arithmetic_lambda

    assert top_level_lambda is arithmetic_lambda
    assert top_level_lambda(1) == 1
    assert top_level_lambda(8) == 2
    assert top_level_lambda(360) == 12


def test_jacobi_symbol_public_api() -> None:
    from number_theory import jacobi_symbol as top_level_jacobi
    from number_theory.arithmetic import jacobi_symbol as arithmetic_jacobi

    assert top_level_jacobi is arithmetic_jacobi
    assert top_level_jacobi(2, 15) == 1
    assert top_level_jacobi(11, 15) == -1
    assert top_level_jacobi(3, 15) == 0


def test_is_probable_prime_public_api() -> None:
    from number_theory import is_probable_prime as top_level
    from number_theory.arithmetic import is_probable_prime as arithmetic

    assert top_level is arithmetic
    assert top_level(97) is True
    assert top_level(91) is False


def test_solovay_strassen_public_api() -> None:
    from number_theory import (
        is_probable_prime_solovay_strassen as top_level,
    )
    from number_theory.arithmetic import (
        is_probable_prime_solovay_strassen as arithmetic,
    )

    assert top_level is arithmetic
    assert top_level(97) is True
    assert top_level(91) is False


def test_chinese_remainder_theorem_public_api():
    expected = (8, 15)

    assert chinese_remainder_theorem([2, 3], [3, 5]) == expected
    assert arithmetic_chinese_remainder_theorem([2, 3], [3, 5]) == expected
    assert chinese_remainder_theorem is arithmetic_chinese_remainder_theorem


def test_solve_linear_diophantine_public_api():
    from number_theory import solve_linear_diophantine as top_level
    from number_theory.arithmetic import (
        solve_linear_diophantine as arithmetic,
    )

    assert top_level is arithmetic
    assert top_level(15, 25, 5) == (2, -1)
    assert top_level(15, 25, 7) is None


def test_pell_public_api() -> None:
    from number_theory import continued_fraction_sqrt as top_level_cf
    from number_theory import pell_fundamental_solution as top_level_fundamental
    from number_theory import pell_solutions as top_level_solutions
    from number_theory.arithmetic import continued_fraction_sqrt as arithmetic_cf
    from number_theory.arithmetic import (
        pell_fundamental_solution as arithmetic_fundamental,
    )
    from number_theory.arithmetic import pell_solutions as arithmetic_solutions

    assert top_level_cf is arithmetic_cf
    assert top_level_fundamental is arithmetic_fundamental
    assert top_level_solutions is arithmetic_solutions

    assert top_level_cf(2) == (1, [2])
    assert top_level_fundamental(2) == (3, 2)
    assert top_level_solutions(2, 3) == [(3, 2), (17, 12), (99, 70)]


def test_quadratic_field_public_api() -> None:
    from number_theory import is_squarefree as top_level_squarefree
    from number_theory import quadratic_field_discriminant as top_level_discriminant
    from number_theory import quadratic_field_integral_basis as top_level_basis
    from number_theory.arithmetic import is_squarefree as arithmetic_squarefree
    from number_theory.arithmetic import (
        quadratic_field_discriminant as arithmetic_discriminant,
    )
    from number_theory.arithmetic import (
        quadratic_field_integral_basis as arithmetic_basis,
    )

    assert top_level_squarefree is arithmetic_squarefree
    assert top_level_discriminant is arithmetic_discriminant
    assert top_level_basis is arithmetic_basis

    assert top_level_squarefree(30) is True
    assert top_level_squarefree(12) is False
    assert top_level_discriminant(5) == 5
    assert top_level_discriminant(2) == 8
    assert top_level_discriminant(-3) == -3
    assert top_level_basis(5) == ("1", "(1 + sqrt(d)) / 2")
    assert top_level_basis(2) == ("1", "sqrt(d)")


def test_quadratic_field_operations_public_api() -> None:
    from number_theory import (
        quadratic_field_conjugate,
        quadratic_field_norm,
        quadratic_field_trace,
    )
    from number_theory.arithmetic import (
        quadratic_field_conjugate as arithmetic_conjugate,
    )
    from number_theory.arithmetic import quadratic_field_norm as arithmetic_norm
    from number_theory.arithmetic import quadratic_field_trace as arithmetic_trace

    assert quadratic_field_conjugate is arithmetic_conjugate
    assert quadratic_field_norm is arithmetic_norm
    assert quadratic_field_trace is arithmetic_trace
    assert quadratic_field_conjugate(2, (3, 2)) == (3, -2)
    assert quadratic_field_trace(2, (3, 2)) == 6
    assert quadratic_field_norm(2, (3, 2)) == 1


def test_quadratic_field_arithmetic_public_api() -> None:
    from number_theory import (
        quadratic_field_add,
        quadratic_field_inverse,
        quadratic_field_multiply,
    )
    from number_theory.arithmetic import quadratic_field_add as arithmetic_add
    from number_theory.arithmetic import quadratic_field_inverse as arithmetic_inverse
    from number_theory.arithmetic import quadratic_field_multiply as arithmetic_multiply

    assert quadratic_field_add is arithmetic_add
    assert quadratic_field_inverse is arithmetic_inverse
    assert quadratic_field_multiply is arithmetic_multiply
    assert quadratic_field_add(2, (1, 2), (3, 4)) == (4, 6)
    assert quadratic_field_multiply(2, (1, 2), (3, 4)) == (19, 10)
    assert quadratic_field_inverse(2, (3, 2)) == (Fraction(3), Fraction(-2))


def test_quadratic_ideal_public_api() -> None:
    from number_theory import (
        QuadraticIdeal,
        quadratic_ideal_contains,
        quadratic_ideal_norm,
    )
    from number_theory.arithmetic import (
        QuadraticIdeal as ArithmeticQuadraticIdeal,
    )
    from number_theory.arithmetic import (
        quadratic_ideal_contains as arithmetic_contains,
    )
    from number_theory.arithmetic import (
        quadratic_ideal_norm as arithmetic_norm,
    )

    assert QuadraticIdeal is ArithmeticQuadraticIdeal
    assert quadratic_ideal_contains is arithmetic_contains
    assert quadratic_ideal_norm is arithmetic_norm

    ideal = QuadraticIdeal(5, 11, 7, 1)
    assert quadratic_ideal_contains(ideal, (-4, 1))
    assert not quadratic_ideal_contains(ideal, (1, 0))
    assert quadratic_ideal_norm(ideal) == 11


def test_polynomial_resultant_public_api():
    from number_theory import polynomial_resultant as top_level
    from number_theory.arithmetic import polynomial_resultant as arithmetic

    assert top_level is arithmetic
    assert top_level((1, 1), (2, 1)) == Fraction(1)
    assert "polynomial_resultant" in __import__("number_theory").__all__
    assert (
        "polynomial_resultant"
        in __import__("number_theory.arithmetic", fromlist=["__all__"]).__all__
    )


def test_fractional_ideal_public_api_exports():
    import number_theory

    for name in (
        "FractionalQuadraticIdeal",
        "quadratic_ideal_inverse",
        "quadratic_fractional_ideal_contains",
    ):
        assert hasattr(number_theory, name)
        assert name in number_theory.__all__


def test_quadratic_forms_public_api():
    from number_theory import (
        quadratic_field_class_group_invariants,
        quadratic_field_class_number,
        quadratic_field_reduced_forms,
        reduced_positive_definite_binary_quadratic_forms,
    )
    from number_theory.arithmetic import (
        quadratic_field_class_group_invariants as arithmetic_class_group_invariants,
    )
    from number_theory.arithmetic import (
        quadratic_field_class_number as arithmetic_class_number,
    )
    from number_theory.arithmetic import (
        quadratic_field_reduced_forms as arithmetic_reduced_forms,
    )
    from number_theory.arithmetic import (
        reduced_positive_definite_binary_quadratic_forms as arithmetic_forms,
    )

    assert quadratic_field_class_group_invariants is arithmetic_class_group_invariants
    assert quadratic_field_class_group_invariants(-21) == (2, 2)
    assert quadratic_field_class_group_invariants(-23) == (3,)
    assert quadratic_field_class_number is arithmetic_class_number
    assert quadratic_field_reduced_forms is arithmetic_reduced_forms
    assert reduced_positive_definite_binary_quadratic_forms is arithmetic_forms
    assert quadratic_field_class_number(-5) == 2
    assert quadratic_field_reduced_forms(-5) == ((1, 0, 5), (2, 2, 3))
    assert reduced_positive_definite_binary_quadratic_forms(-23) == (
        (1, 1, 6),
        (2, -1, 3),
        (2, 1, 3),
    )


def test_quadratic_form_compose_public_api():
    from number_theory import quadratic_form_compose
    from number_theory.arithmetic import (
        quadratic_form_compose as arithmetic_compose,
    )

    assert quadratic_form_compose is arithmetic_compose
    assert quadratic_form_compose((2, -1, 3), (2, -1, 3)) == (2, 1, 3)
    assert quadratic_form_compose((1, 1, 6), (2, -1, 3)) == (2, -1, 3)


def test_quadratic_field_fundamental_unit_public_api():
    from number_theory import (
        quadratic_field_fundamental_unit as top_level,
    )
    from number_theory.arithmetic import (
        quadratic_field_fundamental_unit as arithmetic,
    )

    assert top_level is arithmetic
    assert top_level(2) == (1, 1)
    assert top_level(5) == (0, 1)
    assert top_level(19) == (170, 39)


def test_real_quadratic_class_group_public_api():
    from number_theory import __all__ as top_level_all
    from number_theory import indefinite_quadratic_form_successor as top_successor
    from number_theory import real_quadratic_field_class_number as top_class_number
    from number_theory import (
        real_quadratic_field_narrow_class_number as top_narrow_class_number,
    )
    from number_theory import real_quadratic_field_reduced_form_cycles as top_cycles
    from number_theory import real_quadratic_form_to_ideal as top_form_to_ideal
    from number_theory import (
        reduced_indefinite_binary_quadratic_forms as top_reduced_forms,
    )
    from number_theory.arithmetic import __all__ as arithmetic_all
    from number_theory.arithmetic import (
        indefinite_quadratic_form_successor as arithmetic_successor,
    )
    from number_theory.arithmetic import (
        real_quadratic_field_class_number as arithmetic_class_number,
    )
    from number_theory.arithmetic import (
        real_quadratic_field_narrow_class_number as arithmetic_narrow_class_number,
    )
    from number_theory.arithmetic import (
        real_quadratic_field_reduced_form_cycles as arithmetic_cycles,
    )
    from number_theory.arithmetic import (
        real_quadratic_form_to_ideal as arithmetic_form_to_ideal,
    )
    from number_theory.arithmetic import (
        reduced_indefinite_binary_quadratic_forms as arithmetic_reduced_forms,
    )

    names = {
        "indefinite_quadratic_form_successor",
        "reduced_indefinite_binary_quadratic_forms",
        "real_quadratic_field_class_number",
        "real_quadratic_field_narrow_class_number",
        "real_quadratic_field_reduced_form_cycles",
        "real_quadratic_form_to_ideal",
    }

    assert names <= set(top_level_all)
    assert names <= set(arithmetic_all)

    assert top_successor is arithmetic_successor
    assert top_reduced_forms is arithmetic_reduced_forms
    assert top_class_number is arithmetic_class_number
    assert top_narrow_class_number is arithmetic_narrow_class_number
    assert top_cycles is arithmetic_cycles
    assert top_form_to_ideal is arithmetic_form_to_ideal

    assert top_reduced_forms(5) == ((-1, 1, 1), (1, 1, -1))
    assert top_successor((1, 1, -1)) == (-1, 1, 1)
    assert top_cycles(2) == (((-1, 2, 1), (1, 2, -1)),)
    assert top_narrow_class_number(2) == 1
    assert top_class_number(2) == 1


def test_linear_algebra_public_api():
    matrix = RationalMatrix(((1, 2), (3, 4)))
    integer_matrix = IntegerMatrix(((1, 2), (3, 4)))

    assert integer_matrix.T == IntegerMatrix(((1, 3), (2, 4)))
    assert matrix_hermite_normal_form(IntegerMatrix(((2, 0), (0, 3)))) == IntegerMatrix(
        ((2, 0), (0, 3))
    )
    assert LinearAlgebraMatrix is RationalMatrix
    assert LinearAlgebraSolution is LinearSystemSolution
    assert linear_algebra_determinant is matrix_determinant
    assert matrix_determinant(matrix) == -2
    assert matrix_inverse(matrix) == RationalMatrix(
        ((-2, 1), (Fraction(3, 2), Fraction(-1, 2)))
    )
    assert matrix_identity(2) == RationalMatrix(((1, 0), (0, 1)))
    assert matrix_rank(matrix) == 2
    assert matrix_rref(matrix)[1] == (0, 1)
    assert matrix_kernel(matrix) == ()
    assert matrix_solve(matrix, (5, 11)) == LinearSystemSolution(
        particular=(Fraction(1), Fraction(2)),
        kernel_basis=(),
    )


def test_linear_algebra_top_level_all():
    from number_theory import __all__

    assert {
        "IntegerMatrix",
        "LinearSystemSolution",
        "RationalMatrix",
        "matrix_determinant",
        "matrix_inverse",
        "matrix_identity",
        "matrix_hermite_normal_form",
        "matrix_kernel",
        "matrix_rank",
        "matrix_rref",
        "matrix_solve",
    }.issubset(set(__all__))
