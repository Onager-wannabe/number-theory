from dataclasses import FrozenInstanceError

import pytest

from number_theory.arithmetic.ideals import (
    QuadraticIdeal,
    quadratic_ideal_contains,
    quadratic_ideal_norm,
    quadratic_ideal_product,
    quadratic_ideal_sum,
    quadratic_principal_ideal,
)


def test_quadratic_ideal_example_in_q_sqrt_5():
    ideal = QuadraticIdeal(5, 11, 7, 1)

    assert ideal.contains((11, 0))
    assert ideal.contains((-4, 1))
    assert ideal.contains((7, 1))
    assert not ideal.contains((1, 0))
    assert not ideal.contains((0, 1))
    assert ideal.norm == 11


def test_quadratic_ideal_public_functions():
    ideal = QuadraticIdeal(5, 11, 7, 1)

    assert quadratic_ideal_contains(ideal, (-4, 1))
    assert not quadratic_ideal_contains(ideal, (1, 0))
    assert quadratic_ideal_norm(ideal) == 11


@pytest.mark.parametrize(
    ("d", "a", "b", "c"),
    [
        (5, 2, 0, 2),
        (2, 2, 0, 2),
        (-3, 3, 0, 3),
        (-1, 1, 0, 1),
    ],
)
def test_valid_quadratic_ideals(d, a, b, c):
    ideal = QuadraticIdeal(d, a, b, c)
    assert ideal.norm == a * c
    assert ideal.contains((a, 0))
    assert ideal.contains((b, c))


@pytest.mark.parametrize(
    ("d", "a", "b", "c"),
    [
        (5, 0, 0, 1),
        (5, -1, 0, 1),
        (5, 2, 2, 1),
        (5, 2, -1, 1),
        (5, 2, 0, 0),
        (5, 2, 0, -1),
        (5, 3, 1, 2),
        (2, 2, 1, 2),
    ],
)
def test_rejects_invalid_hnf_or_non_ideal_lattice(d, a, b, c):
    with pytest.raises(ValueError):
        QuadraticIdeal(d, a, b, c)


@pytest.mark.parametrize("d", [0, 1, 4, 8, 9, -4])
def test_rejects_invalid_radicands(d):
    with pytest.raises(ValueError):
        QuadraticIdeal(d, 1, 0, 1)


@pytest.mark.parametrize("value", [True, False, 2.5, "5", None])
def test_rejects_non_integer_radicands(value):
    with pytest.raises(TypeError):
        QuadraticIdeal(value, 1, 0, 1)


@pytest.mark.parametrize("value", [True, False, 2.5, "2", None])
def test_rejects_non_integer_hnf_parameters(value):
    with pytest.raises(TypeError):
        QuadraticIdeal(5, value, 0, 1)


@pytest.mark.parametrize("element", [(1,), [1, 0], (1, True), (1, 2.0)])
def test_membership_rejects_invalid_coordinates(element):
    ideal = QuadraticIdeal(5, 11, 7, 1)
    with pytest.raises(TypeError):
        ideal.contains(element)


def test_ideal_is_immutable():
    ideal = QuadraticIdeal(5, 11, 7, 1)
    with pytest.raises(FrozenInstanceError):
        ideal.a = 13


def test_public_functions_reject_non_ideals():
    with pytest.raises(TypeError):
        quadratic_ideal_contains("not an ideal", (1, 0))
    with pytest.raises(TypeError):
        quadratic_ideal_norm("not an ideal")


def test_membership_is_closed_under_integer_linear_combinations():
    ideal = QuadraticIdeal(5, 11, 7, 1)

    for m in range(-4, 5):
        for n in range(-4, 5):
            element = (11 * m + 7 * n, n)
            assert ideal.contains(element)


@pytest.mark.parametrize("d", [-7, -3, -1, 2, 5, 13])
def test_ideal_closure_matches_direct_ring_condition(d):
    t, u = ((d - 1) // 4, 1) if d % 4 == 1 else (d, 0)

    def direct_membership(a, b, c, element):
        x, y = element
        return y % c == 0 and (x - (y // c) * b) % a == 0

    for a in range(1, 9):
        for c in range(1, 9):
            for b in range(a):
                generators = ((a, 0), (b, c))
                products = tuple((t * y, x + u * y) for x, y in generators)
                expected = all(
                    direct_membership(a, b, c, product) for product in products
                )

                try:
                    ideal = QuadraticIdeal(d, a, b, c)
                except ValueError:
                    assert not expected
                else:
                    assert expected
                    assert ideal.norm == a * c


@pytest.mark.parametrize("d", [-7, -3, -1, 2, 5, 13])
def test_ideal_membership_matches_direct_lattice_coordinates(d):
    ideal = QuadraticIdeal(d, 1, 0, 1)

    for x in range(-12, 13):
        for y in range(-12, 13):
            expected = y % 1 == 0 and x % 1 == 0
            assert ideal.contains((x, y)) is expected


@pytest.mark.parametrize(
    ("d", "element"),
    [
        (-7, (2, 1)),
        (-3, (3, -2)),
        (-1, (1, 2)),
        (2, (2, 1)),
        (5, (3, -1)),
        (13, (2, 2)),
    ],
)
def test_principal_ideal_norm_equals_absolute_element_norm(d, element):
    from number_theory import quadratic_integer_norm

    ideal = quadratic_principal_ideal(d, element)
    assert ideal.norm == abs(quadratic_integer_norm(d, element))
    assert ideal.contains(element)
    assert ideal.contains((0, 0))


@pytest.mark.parametrize("d", [-7, -3, -1, 2, 5, 13])
def test_principal_ideal_of_two(d):
    ideal = quadratic_principal_ideal(d, (2, 0))
    assert ideal == QuadraticIdeal(d, 2, 0, 2)
    assert ideal.norm == 4


def test_principal_ideal_rejects_zero_generator():
    with pytest.raises(ValueError):
        quadratic_principal_ideal(5, (0, 0))


@pytest.mark.parametrize("element", [(1,), [1, 0], (True, 1), (1, 2.0)])
def test_principal_ideal_rejects_invalid_generator(element):
    with pytest.raises(TypeError):
        quadratic_principal_ideal(5, element)


def test_ideal_sum_and_product_worked_example():
    ideal = QuadraticIdeal(5, 11, 7, 1)
    two = quadratic_principal_ideal(5, (2, 0))

    product = quadratic_ideal_product(two, ideal)
    sum_ideal = quadratic_ideal_sum(two, ideal)

    assert product == QuadraticIdeal(5, 22, 14, 2)
    assert product.norm == two.norm * ideal.norm == 44
    assert product.contains((22, 0))
    assert sum_ideal == QuadraticIdeal(5, 1, 0, 1)
    assert sum_ideal.norm == 1
    assert sum_ideal.contains((11, 0))
    assert sum_ideal.contains((2, 0))


@pytest.mark.parametrize("d", [-7, -3, -1, 2, 5, 13])
def test_ideal_sum_and_product_are_commutative(d):
    first = quadratic_principal_ideal(d, (2, 1))
    second = quadratic_principal_ideal(d, (3, -1))

    assert quadratic_ideal_sum(first, second) == quadratic_ideal_sum(second, first)
    assert quadratic_ideal_product(first, second) == quadratic_ideal_product(
        second, first
    )


@pytest.mark.parametrize("d", [-7, -3, -1, 2, 5, 13])
def test_ideal_product_is_associative(d):
    first = quadratic_principal_ideal(d, (2, 1))
    second = quadratic_principal_ideal(d, (3, -1))
    third = quadratic_principal_ideal(d, (1, 2))

    left = quadratic_ideal_product(quadratic_ideal_product(first, second), third)
    right = quadratic_ideal_product(first, quadratic_ideal_product(second, third))
    assert left == right


@pytest.mark.parametrize("d", [-7, -3, -1, 2, 5, 13])
def test_ideal_product_norm_is_multiplicative(d):
    first = quadratic_principal_ideal(d, (2, 1))
    second = quadratic_principal_ideal(d, (3, -1))
    product = quadratic_ideal_product(first, second)

    assert product.norm == first.norm * second.norm


@pytest.mark.parametrize("d", [-7, -3, -1, 2, 5, 13])
def test_ideal_sum_and_product_contain_expected_generators(d):
    first = quadratic_principal_ideal(d, (2, 1))
    second = quadratic_principal_ideal(d, (3, -1))
    summed = quadratic_ideal_sum(first, second)
    product = quadratic_ideal_product(first, second)

    for generator in ((first.a, 0), (first.b, first.c)):
        assert summed.contains(generator)
    for generator in ((second.a, 0), (second.b, second.c)):
        assert summed.contains(generator)

    for alpha in ((first.a, 0), (first.b, first.c)):
        for beta in ((second.a, 0), (second.b, second.c)):
            from number_theory import quadratic_integer_multiply

            assert product.contains(quadratic_integer_multiply(d, alpha, beta))


def test_ideal_arithmetic_rejects_different_fields():
    first = QuadraticIdeal(5, 1, 0, 1)
    second = QuadraticIdeal(2, 1, 0, 1)

    with pytest.raises(ValueError):
        quadratic_ideal_sum(first, second)
    with pytest.raises(ValueError):
        quadratic_ideal_product(first, second)


@pytest.mark.parametrize("operation", [quadratic_ideal_sum, quadratic_ideal_product])
def test_ideal_arithmetic_rejects_non_ideals(operation):
    ideal = QuadraticIdeal(5, 1, 0, 1)
    with pytest.raises(TypeError):
        operation(ideal, "not an ideal")
    with pytest.raises(TypeError):
        operation("not an ideal", ideal)


def test_public_ideal_arithmetic_exports():
    import number_theory
    from number_theory import arithmetic

    names = (
        "quadratic_principal_ideal",
        "quadratic_ideal_sum",
        "quadratic_ideal_product",
    )
    for name in names:
        top_level = getattr(number_theory, name)
        arithmetic_level = getattr(arithmetic, name)
        assert callable(top_level)
        assert top_level is arithmetic_level


# Fractional quadratic ideals and ideal inverses


def test_fractional_ideal_normalises_common_integer_factor():
    from number_theory.arithmetic.ideals import (
        FractionalQuadraticIdeal,
        QuadraticIdeal,
    )

    numerator = QuadraticIdeal(5, 2, 0, 2)
    ideal = FractionalQuadraticIdeal(numerator, 2)

    assert ideal.numerator == QuadraticIdeal(5, 1, 0, 1)
    assert ideal.denominator == 1


def test_fractional_ideal_rejects_invalid_arguments():
    import pytest

    from number_theory.arithmetic.ideals import (
        FractionalQuadraticIdeal,
        QuadraticIdeal,
    )

    numerator = QuadraticIdeal(5, 1, 0, 1)

    with pytest.raises(TypeError):
        FractionalQuadraticIdeal(object(), 1)

    with pytest.raises(TypeError):
        FractionalQuadraticIdeal(numerator, 1.5)

    with pytest.raises(ValueError):
        FractionalQuadraticIdeal(numerator, 0)


def test_fractional_ideal_membership_uses_exact_rational_arithmetic():
    from fractions import Fraction

    from number_theory.arithmetic.ideals import (
        FractionalQuadraticIdeal,
        QuadraticIdeal,
        quadratic_fractional_ideal_contains,
    )

    unit_ideal = QuadraticIdeal(5, 1, 0, 1)
    half_ring = FractionalQuadraticIdeal(unit_ideal, 2)

    assert half_ring.contains((Fraction(1, 2), Fraction(0)))
    assert half_ring.contains((Fraction(3, 2), Fraction(1, 2)))
    assert not half_ring.contains((Fraction(1, 3), Fraction(0)))
    assert quadratic_fractional_ideal_contains(half_ring, (Fraction(1, 2), Fraction(0)))


def test_fractional_ideal_membership_rejects_unsupported_coordinates():
    import pytest

    from number_theory.arithmetic.ideals import (
        FractionalQuadraticIdeal,
        QuadraticIdeal,
    )

    ideal = FractionalQuadraticIdeal(QuadraticIdeal(5, 1, 0, 1), 2)

    with pytest.raises(TypeError):
        ideal.contains((0.5, 0))

    with pytest.raises(TypeError):
        ideal.contains((1,))

    with pytest.raises(TypeError):
        ideal.contains((True, 0))


def test_fractional_ideal_norm():
    from fractions import Fraction

    from number_theory.arithmetic.ideals import (
        FractionalQuadraticIdeal,
        QuadraticIdeal,
    )

    ideal = FractionalQuadraticIdeal(QuadraticIdeal(5, 2, 0, 2), 3)

    assert ideal.norm == Fraction(4, 9)


def test_quadratic_ideal_inverse_for_principal_ideals():
    from fractions import Fraction

    from number_theory.arithmetic.ideals import (
        QuadraticIdeal,
        quadratic_ideal_inverse,
    )

    for d in (-7, -3, -1, 2, 5, 13):
        ideal = QuadraticIdeal(d, 2, 0, 2)
        inverse = quadratic_ideal_inverse(ideal)

        assert inverse.numerator == QuadraticIdeal(d, 1, 0, 1)
        assert inverse.denominator == 2
        assert inverse.norm == Fraction(1, 4)
        assert inverse.contains((1, 0))


def test_quadratic_ideal_inverse_for_nonprincipal_ideal():
    from fractions import Fraction

    from number_theory.arithmetic.ideals import (
        QuadraticIdeal,
        quadratic_ideal_inverse,
    )

    ideal = QuadraticIdeal(5, 11, 7, 1)
    inverse = quadratic_ideal_inverse(ideal)

    assert inverse.denominator == 11
    assert inverse.norm == Fraction(1, 11)
    assert inverse.contains((1, 0))
    assert not inverse.contains((Fraction(1, 11), 0))


def test_quadratic_ideal_inverse_identity():
    from number_theory.arithmetic.ideals import (
        FractionalQuadraticIdeal,
        QuadraticIdeal,
        quadratic_fractional_ideal_product,
        quadratic_ideal_inverse,
    )

    ideals = [
        QuadraticIdeal(5, 11, 7, 1),
        QuadraticIdeal(5, 2, 0, 2),
        QuadraticIdeal(-3, 3, 0, 3),
        QuadraticIdeal(13, 2, 0, 2),
    ]

    for ideal in ideals:
        inverse = quadratic_ideal_inverse(ideal)
        product = quadratic_fractional_ideal_product(
            FractionalQuadraticIdeal(ideal, 1),
            inverse,
        )
        unit_ideal = FractionalQuadraticIdeal(
            QuadraticIdeal(ideal.d, 1, 0, 1),
            1,
        )
        assert product == unit_ideal


def test_quadratic_ideal_inverse_rejects_invalid_argument():
    import pytest

    from number_theory.arithmetic.ideals import quadratic_ideal_inverse

    with pytest.raises(TypeError):
        quadratic_ideal_inverse(object())


@pytest.mark.parametrize(
    ("d", "p", "expected_exponents", "expected_norms"),
    [
        (5, 2, (1,), (4,)),
        (5, 11, (1, 1), (11, 11)),
        (5, 5, (2,), (5,)),
        (2, 2, (2,), (2,)),
        (2, 7, (1, 1), (7, 7)),
        (-1, 5, (1, 1), (5, 5)),
        (-3, 3, (2,), (3,)),
        (-7, 2, (1, 1), (2, 2)),
    ],
)
def test_quadratic_prime_ideal_factorisation(d, p, expected_exponents, expected_norms):
    from number_theory.arithmetic.ideals import (
        quadratic_prime_ideal_factorisation,
    )

    factors = quadratic_prime_ideal_factorisation(d, p)

    assert tuple(exponent for _, exponent in factors) == expected_exponents
    assert tuple(ideal.norm for ideal, _ in factors) == expected_norms

    product = QuadraticIdeal(d, 1, 0, 1)
    for ideal, exponent in factors:
        for _ in range(exponent):
            product = quadratic_ideal_product(product, ideal)

    assert product == QuadraticIdeal(d, p, 0, p)


def test_quadratic_prime_ideal_factorisation_public_exports():
    import number_theory
    from number_theory import arithmetic

    function = number_theory.quadratic_prime_ideal_factorisation
    assert callable(function)
    assert function is arithmetic.quadratic_prime_ideal_factorisation


@pytest.mark.parametrize(
    ("d", "p"),
    [
        (5, 11),
        (13, 17),
        (-7, 29),
        (2, 7),
        (-1, 5),
    ],
)
def test_tonelli_shanks_roots_are_correct(d, p):
    from number_theory.arithmetic.ideals import _modular_square_root

    discriminant = d if d % 4 == 1 else 4 * d
    root = _modular_square_root(discriminant, p)
    assert root * root % p == discriminant % p


def test_quadratic_ideal_prime_factorisation_of_unit_ideal():
    from number_theory.arithmetic.ideals import (
        quadratic_ideal_prime_factorisation,
    )

    unit_ideal = QuadraticIdeal(5, 1, 0, 1)
    assert quadratic_ideal_prime_factorisation(unit_ideal) == ()


def test_quadratic_ideal_prime_factorisation_of_nonprincipal_ideal():
    from number_theory.arithmetic.ideals import (
        quadratic_ideal_prime_factorisation,
    )

    ideal = QuadraticIdeal(5, 11, 7, 1)
    assert quadratic_ideal_prime_factorisation(ideal) == ((ideal, 1),)


@pytest.mark.parametrize(
    ("d", "p"),
    [
        (5, 2),
        (5, 11),
        (5, 5),
        (2, 2),
        (2, 7),
        (-1, 5),
        (-3, 3),
        (-7, 2),
    ],
)
def test_quadratic_ideal_prime_factorisation_of_rational_prime_ideal(d, p):
    from number_theory.arithmetic.ideals import (
        quadratic_ideal_prime_factorisation,
    )

    rational_ideal = QuadraticIdeal(d, p, 0, p)
    factors = quadratic_ideal_prime_factorisation(rational_ideal)

    reconstructed = QuadraticIdeal(d, 1, 0, 1)
    for prime_ideal, exponent in factors:
        assert exponent > 0
        for _ in range(exponent):
            reconstructed = quadratic_ideal_product(reconstructed, prime_ideal)

    assert reconstructed == rational_ideal


def test_quadratic_ideal_prime_factorisation_of_mixed_product():
    from number_theory.arithmetic.ideals import (
        quadratic_ideal_prime_factorisation,
        quadratic_prime_ideal_factorisation,
    )

    unit_ideal = QuadraticIdeal(5, 1, 0, 1)
    split_prime = quadratic_prime_ideal_factorisation(5, 11)[0][0]
    ramified_prime = quadratic_prime_ideal_factorisation(5, 5)[0][0]
    inert_prime = quadratic_prime_ideal_factorisation(5, 2)[0][0]

    ideal = unit_ideal
    for prime_ideal, exponent in (
        (split_prime, 2),
        (ramified_prime, 1),
        (inert_prime, 1),
    ):
        for _ in range(exponent):
            ideal = quadratic_ideal_product(ideal, prime_ideal)

    factors = quadratic_ideal_prime_factorisation(ideal)
    reconstructed = unit_ideal
    for prime_ideal, exponent in factors:
        for _ in range(exponent):
            reconstructed = quadratic_ideal_product(reconstructed, prime_ideal)

    assert reconstructed == ideal
    assert dict((prime_ideal, exponent) for prime_ideal, exponent in factors) == {
        split_prime: 2,
        ramified_prime: 1,
        inert_prime: 1,
    }


def test_quadratic_ideal_prime_factorisation_rejects_invalid_argument():
    from number_theory.arithmetic.ideals import (
        quadratic_ideal_prime_factorisation,
    )

    with pytest.raises(TypeError):
        quadratic_ideal_prime_factorisation(object())


def test_quadratic_ideal_prime_factorisation_public_exports():
    import number_theory
    from number_theory import arithmetic

    function = number_theory.quadratic_ideal_prime_factorisation
    assert callable(function)
    assert function is arithmetic.quadratic_ideal_prime_factorisation
