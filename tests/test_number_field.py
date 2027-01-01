from fractions import Fraction

import pytest

from number_theory.arithmetic.number_field import (
    NumberField,
    NumberFieldElement,
    _is_irreducible_mod_prime,
)


@pytest.fixture
def quadratic_field():
    return NumberField((-2, 0, 1), irreducibility_prime=3)


@pytest.fixture
def cubic_field():
    return NumberField((-2, 0, 0, 1), irreducibility_prime=7)


def test_quadratic_field_definition(quadratic_field):
    field = quadratic_field

    assert field.degree == 2
    assert field.defining_polynomial == (-2, 0, 1)
    assert field.irreducibility_prime == 3
    assert field.zero == 0
    assert field.one == 1
    assert field.generator**2 == 2


def test_polynomial_normalisation():
    field = NumberField(
        (Fraction(-1), 0, Fraction(1, 2)),
        irreducibility_prime=3,
    )

    assert field.defining_polynomial == (-2, 0, 1)
    assert field == NumberField((-4, 0, 2), irreducibility_prime=3)


def test_field_equality_ignores_certificate_prime():
    first = NumberField((-2, 0, 1), irreducibility_prime=3)
    second = NumberField((-2, 0, 1), irreducibility_prime=5)

    assert first == second
    assert hash(first) == hash(second)
    assert first.generator == second.generator


def test_element_reduction(quadratic_field):
    alpha = quadratic_field.generator

    assert quadratic_field.element((0, 0, 1)) == 2
    assert quadratic_field.element((1, 2, 3)) == 7 + 2 * alpha
    assert quadratic_field.element(()) == 0


def test_quadratic_arithmetic(quadratic_field):
    alpha = quadratic_field.generator
    beta = 1 + alpha

    assert alpha + beta == 1 + 2 * alpha
    assert beta - alpha == 1
    assert -alpha == quadratic_field.element((0, -1))
    assert alpha * alpha == 2
    assert beta * beta == 3 + 2 * alpha
    assert beta / alpha == Fraction(1, 2) * alpha + 1
    assert alpha / alpha == 1


def test_rational_scalar_arithmetic(quadratic_field):
    alpha = quadratic_field.generator

    assert alpha + Fraction(1, 2) == Fraction(1, 2) + alpha
    assert alpha - 2 == alpha + (-2)
    assert 2 - alpha == 2 + (-alpha)
    assert 3 * alpha == alpha * 3
    assert alpha / 2 == Fraction(1, 2) * alpha
    assert 2 / alpha == alpha


def test_powers(quadratic_field):
    alpha = quadratic_field.generator

    assert alpha**0 == 1
    assert alpha**1 == alpha
    assert alpha**2 == 2
    assert alpha**5 == 4 * alpha
    assert alpha**-1 == Fraction(1, 2) * alpha
    assert alpha**-2 == Fraction(1, 2)


def test_cubic_field_arithmetic(cubic_field):
    alpha = cubic_field.generator

    assert cubic_field.degree == 3
    assert alpha**3 == 2
    assert alpha**4 == 2 * alpha
    assert (1 + alpha) * (1 - alpha) == 1 - alpha**2
    assert (1 + alpha) / (1 + alpha) == 1


def test_inverse_of_nonzero_element(quadratic_field):
    alpha = quadratic_field.generator
    element = 3 + 2 * alpha
    inverse = element.inverse()

    assert element * inverse == 1
    assert inverse * element == 1


def test_zero_has_no_inverse(quadratic_field):
    with pytest.raises(ValueError, match="zero element"):
        quadratic_field.zero.inverse()

    with pytest.raises(ValueError, match="zero element"):
        quadratic_field.one / quadratic_field.zero


def test_elements_from_different_fields_cannot_be_combined():
    first = NumberField((-2, 0, 1), irreducibility_prime=3)
    second = NumberField((-3, 0, 1), irreducibility_prime=5)

    with pytest.raises(TypeError, match="different number fields"):
        _ = first.generator + second.generator


def test_irreducibility_certificate():
    assert _is_irreducible_mod_prime((-2, 0, 1), 3)
    assert _is_irreducible_mod_prime((-2, 0, 0, 1), 7)
    assert not _is_irreducible_mod_prime((-1, 0, 1), 3)


@pytest.mark.parametrize(
    ("polynomial", "prime"),
    [
        ((-1, 0, 1), 3),
        ((-2, 0, 1), 2),
        ((-2, 0, 1), 7),
    ],
)
def test_reducible_or_invalid_modular_reduction_is_rejected(polynomial, prime):
    with pytest.raises(ValueError):
        NumberField(polynomial, irreducibility_prime=prime)


@pytest.mark.parametrize("prime", [0, 1, -3, 4, 9])
def test_irreducibility_prime_must_be_prime(prime):
    with pytest.raises(ValueError, match="must be prime"):
        NumberField((-2, 0, 1), irreducibility_prime=prime)


def test_invalid_irreducibility_prime_type():
    with pytest.raises(TypeError, match="must be an integer"):
        NumberField((-2, 0, 1), irreducibility_prime=True)


@pytest.mark.parametrize(
    "polynomial",
    [
        (),
        (1,),
        (0, 0, 0),
    ],
)
def test_defining_polynomial_must_have_positive_degree(polynomial):
    with pytest.raises(ValueError, match="positive degree"):
        NumberField(polynomial, irreducibility_prime=3)


def test_invalid_polynomial_coefficient_type():
    with pytest.raises(TypeError, match="coefficients"):
        NumberField((-2, 0.0, 1), irreducibility_prime=3)


def test_defining_polynomial_must_be_a_tuple():
    with pytest.raises(TypeError, match="must be a tuple"):
        NumberField([-2, 0, 1], irreducibility_prime=3)


def test_element_coefficients_must_be_a_tuple(quadratic_field):
    with pytest.raises(TypeError, match="must be a tuple"):
        quadratic_field.element([1, 2])


def test_invalid_element_coefficient_type(quadratic_field):
    with pytest.raises(TypeError, match="coefficients"):
        quadratic_field.element((1, 2.0))


def test_power_exponent_must_be_an_integer(quadratic_field):
    with pytest.raises(TypeError, match="exponent must be an integer"):
        quadratic_field.generator**True


def test_element_type_and_representation(quadratic_field):
    element = quadratic_field.element((1, 2))

    assert isinstance(element, NumberFieldElement)
    assert element.coefficients == (Fraction(1), Fraction(2))
    assert "α" in str(element)
    assert repr(element).startswith("NumberFieldElement(")


def test_element_is_immutable_through_public_interface(quadratic_field):
    element = quadratic_field.generator

    with pytest.raises(AttributeError):
        element.coefficients = (Fraction(1),)

    with pytest.raises(AttributeError):
        element.field = NumberField((-3, 0, 1), irreducibility_prime=5)


def test_direct_element_construction_normalises_and_reduces(quadratic_field):
    element = NumberFieldElement(quadratic_field, (0, 0, 1))

    assert element == 2
    assert element.coefficients == (Fraction(2),)


def test_direct_element_construction_accepts_empty_tuple(quadratic_field):
    element = NumberFieldElement(quadratic_field, ())

    assert element == 0
    assert element.coefficients == (Fraction(0),)


def test_direct_element_construction_validates_coefficients(quadratic_field):
    with pytest.raises(TypeError, match="must be a tuple"):
        NumberFieldElement(quadratic_field, [1, 2])

    with pytest.raises(TypeError, match="coefficients"):
        NumberFieldElement(quadratic_field, (1, 2.0))

    with pytest.raises(TypeError, match="coefficients"):
        NumberFieldElement(quadratic_field, (True,))


def test_direct_element_construction_validates_field():
    with pytest.raises(TypeError, match="field must be a NumberField"):
        NumberFieldElement(None, (1,))


def test_reverse_division_returns_not_implemented_for_unsupported_type(
    quadratic_field,
):
    element = quadratic_field.generator

    assert element.__rtruediv__(1.5) is NotImplemented
