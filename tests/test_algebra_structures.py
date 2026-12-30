from fractions import Fraction

import pytest

from number_theory.algebra import (
    AdditiveGroup,
    AdditiveMagma,
    CommutativeRing,
    CyclotomicField,
    Field,
    QuadraticField,
    QuadraticIntegerRing,
)


def test_quadratic_field_operations():
    field = QuadraticField(2)
    alpha = (3, 2)
    inverse = field.inverse(alpha)

    assert field.zero == (0, 0)
    assert field.one == (1, 0)
    assert field.add(alpha, field.zero) == alpha
    assert field.add(alpha, field.negate(alpha)) == field.zero
    assert field.multiply(alpha, field.one) == alpha
    assert field.multiply(alpha, inverse) == field.one
    assert inverse == (Fraction(3), Fraction(-2))


def test_quadratic_field_inverse_rejects_zero():
    field = QuadraticField(2)

    with pytest.raises(ValueError, match="zero element"):
        field.inverse(field.zero)


def test_quadratic_field_rejects_invalid_radicand():
    with pytest.raises(ValueError):
        QuadraticField(1)


def test_quadratic_integer_ring_operations():
    ring = QuadraticIntegerRing(5)
    omega = (0, 1)

    assert ring.zero == (0, 0)
    assert ring.one == (1, 0)
    assert ring.add(omega, ring.negate(omega)) == ring.zero
    assert ring.multiply(omega, ring.one) == omega
    assert ring.multiply(omega, omega) == (1, 1)


def test_cyclotomic_field_operations():
    field = CyclotomicField(5)
    zeta = (Fraction(0), Fraction(1))
    inverse = field.inverse(zeta)

    assert field.zero == (Fraction(0),)
    assert field.one == (Fraction(1),)
    assert field.add(zeta, field.negate(zeta)) == field.zero
    assert field.multiply(zeta, field.one) == zeta
    assert field.multiply(zeta, inverse) == field.one


def test_cyclotomic_field_inverse_rejects_zero():
    field = CyclotomicField(5)

    with pytest.raises(ValueError, match="zero element"):
        field.inverse(field.zero)


def test_cyclotomic_field_rejects_invalid_index():
    with pytest.raises(ValueError):
        CyclotomicField(0)


def test_structures_are_immutable():
    field = QuadraticField(2)

    with pytest.raises(AttributeError):
        field.d = 3


def assert_commutative_ring_axioms[ElementT](
    ring: CommutativeRing[ElementT],
    elements: tuple[ElementT, ...],
) -> None:
    for a in elements:
        assert ring.add(a, ring.zero) == a
        assert ring.add(ring.zero, a) == a
        assert ring.add(a, ring.negate(a)) == ring.zero
        assert ring.add(ring.negate(a), a) == ring.zero
        assert ring.multiply(a, ring.one) == a
        assert ring.multiply(ring.one, a) == a
        assert ring.multiply(a, ring.zero) == ring.zero
        assert ring.multiply(ring.zero, a) == ring.zero

    for a in elements:
        for b in elements:
            assert ring.add(a, b) == ring.add(b, a)
            assert ring.multiply(a, b) == ring.multiply(b, a)

            for c in elements:
                assert ring.add(ring.add(a, b), c) == ring.add(a, ring.add(b, c))
                assert ring.multiply(ring.multiply(a, b), c) == ring.multiply(
                    a, ring.multiply(b, c)
                )
                assert ring.multiply(a, ring.add(b, c)) == ring.add(
                    ring.multiply(a, b), ring.multiply(a, c)
                )
                assert ring.multiply(ring.add(a, b), c) == ring.add(
                    ring.multiply(a, c), ring.multiply(b, c)
                )


def test_quadratic_field_satisfies_commutative_ring_axioms():
    field = QuadraticField(2)
    assert_commutative_ring_axioms(
        field,
        ((1, 1), (2, -1), (0, 2)),
    )


def test_quadratic_integer_ring_satisfies_commutative_ring_axioms():
    ring = QuadraticIntegerRing(5)
    assert_commutative_ring_axioms(
        ring,
        ((0, 1), (1, 1), (2, -1)),
    )


def test_cyclotomic_field_satisfies_commutative_ring_axioms():
    field = CyclotomicField(5)
    assert_commutative_ring_axioms(
        field,
        (
            (Fraction(0), Fraction(1)),
            (Fraction(1), Fraction(1)),
            (Fraction(2), Fraction(-1)),
        ),
    )


def assert_field_axioms[ElementT](
    field: Field[ElementT],
    nonzero_elements: tuple[ElementT, ...],
) -> None:
    assert_commutative_ring_axioms(field, nonzero_elements)

    for element in nonzero_elements:
        inverse = field.inverse(element)
        assert field.multiply(element, inverse) == field.one
        assert field.multiply(inverse, element) == field.one


def test_quadratic_field_satisfies_field_axioms():
    field = QuadraticField(2)
    assert_field_axioms(
        field,
        ((1, 1), (2, -1), (0, 2)),
    )


def test_cyclotomic_field_satisfies_field_axioms():
    field = CyclotomicField(5)
    assert_field_axioms(
        field,
        (
            (Fraction(0), Fraction(1)),
            (Fraction(1), Fraction(1)),
            (Fraction(2), Fraction(-1)),
        ),
    )


def test_quadratic_field_matches_algebraic_protocols():
    field = QuadraticField(2)

    assert isinstance(field, AdditiveMagma)
    assert isinstance(field, AdditiveGroup)
    assert isinstance(field, CommutativeRing)
    assert isinstance(field, Field)


def test_quadratic_integer_ring_matches_ring_protocols():
    ring = QuadraticIntegerRing(5)

    assert isinstance(ring, AdditiveMagma)
    assert isinstance(ring, AdditiveGroup)
    assert isinstance(ring, CommutativeRing)
    assert not isinstance(ring, Field)


def test_cyclotomic_field_matches_algebraic_protocols():
    field = CyclotomicField(5)

    assert isinstance(field, AdditiveMagma)
    assert isinstance(field, AdditiveGroup)
    assert isinstance(field, CommutativeRing)
    assert isinstance(field, Field)
