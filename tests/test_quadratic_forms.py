import pytest

from number_theory.arithmetic.quadratic_forms import (
    quadratic_field_class_number,
    quadratic_field_reduced_forms,
    reduced_positive_definite_binary_quadratic_forms,
)


@pytest.mark.parametrize(
    ("discriminant", "expected"),
    [
        (-3, ((1, 1, 1),)),
        (-4, ((1, 0, 1),)),
        (-20, ((1, 0, 5), (2, 2, 3))),
        (-23, ((1, 1, 6), (2, -1, 3), (2, 1, 3))),
        (-24, ((1, 0, 6), (2, 0, 3))),
        (-163, ((1, 1, 41),)),
    ],
)
def test_reduced_positive_definite_binary_quadratic_forms(discriminant, expected):
    assert reduced_positive_definite_binary_quadratic_forms(discriminant) == expected


@pytest.mark.parametrize(
    ("radicand", "expected"),
    [
        (-3, 1),
        (-1, 1),
        (-5, 2),
        (-23, 3),
        (-6, 2),
        (-163, 1),
    ],
)
def test_quadratic_field_class_number(radicand, expected):
    assert quadratic_field_class_number(radicand) == expected


def test_quadratic_field_reduced_forms():
    assert quadratic_field_reduced_forms(-5) == (
        (1, 0, 5),
        (2, 2, 3),
    )


@pytest.mark.parametrize("value", [True, False, 2.5, "-23", None])
def test_reduced_forms_reject_non_integer_discriminants(value):
    with pytest.raises(TypeError):
        reduced_positive_definite_binary_quadratic_forms(value)


@pytest.mark.parametrize("discriminant", [0, 1, 4, 5, -2, -6, -10])
def test_reduced_forms_reject_invalid_discriminants(discriminant):
    with pytest.raises(ValueError):
        reduced_positive_definite_binary_quadratic_forms(discriminant)


@pytest.mark.parametrize("radicand", [0, 1, 2, 5, -4, -8])
def test_quadratic_field_class_number_rejects_invalid_radicands(radicand):
    with pytest.raises(ValueError):
        quadratic_field_class_number(radicand)


def test_quadratic_form_to_ideal():
    from number_theory.arithmetic.quadratic_forms import quadratic_form_to_ideal

    cases = (
        (-3, (1, 1, 1), (1, 0, 1)),
        (-1, (1, 0, 1), (1, 0, 1)),
        (-5, (2, 2, 3), (2, 1, 1)),
        (-23, (1, 1, 6), (1, 0, 1)),
        (-23, (2, -1, 3), (2, 1, 1)),
        (-23, (2, 1, 3), (2, 0, 1)),
        (-6, (2, 0, 3), (2, 0, 1)),
    )

    for radicand, form, expected_hnf in cases:
        ideal = quadratic_form_to_ideal(radicand, form)
        assert (ideal.a, ideal.b, ideal.c) == expected_hnf
        assert ideal.norm == form[0]


def test_quadratic_form_to_ideal_rejects_invalid_forms():
    import pytest

    from number_theory.arithmetic.quadratic_forms import quadratic_form_to_ideal

    with pytest.raises(TypeError):
        quadratic_form_to_ideal(-23, [1, 1, 6])

    with pytest.raises(TypeError):
        quadratic_form_to_ideal(-23, (1, True, 6))

    with pytest.raises(ValueError):
        quadratic_form_to_ideal(-23, (1, 1, 5))

    with pytest.raises(ValueError):
        quadratic_form_to_ideal(-23, (2, 0, 3))

    with pytest.raises(ValueError):
        quadratic_form_to_ideal(-23, (2, -1, 4))

    with pytest.raises(ValueError):
        quadratic_form_to_ideal(5, (1, 1, 1))


def test_quadratic_form_to_ideal_public_api():
    from number_theory import quadratic_form_to_ideal as top_level
    from number_theory.arithmetic import quadratic_form_to_ideal as arithmetic

    assert top_level is arithmetic
    assert top_level(-5, (2, 2, 3)).norm == 2


@pytest.mark.parametrize(
    ("form", "matrix", "expected"),
    [
        ((2, 1, 3), ((1, 1), (0, 1)), (2, 5, 6)),
        ((2, 1, 3), ((0, -1), (1, 0)), (3, -1, 2)),
        ((1, 1, 6), ((1, 2), (0, 1)), (1, 5, 12)),
    ],
)
def test_quadratic_form_transform(form, matrix, expected):
    from number_theory.arithmetic.quadratic_forms import quadratic_form_transform

    transformed = quadratic_form_transform(form, matrix)
    assert transformed == expected
    assert transformed[1] ** 2 - 4 * transformed[0] * transformed[2] == (
        form[1] ** 2 - 4 * form[0] * form[2]
    )


def test_quadratic_form_transform_rejects_invalid_matrix():
    from number_theory.arithmetic.quadratic_forms import quadratic_form_transform

    with pytest.raises(ValueError, match="determinant one"):
        quadratic_form_transform((2, 1, 3), ((1, 0), (0, 2)))

    with pytest.raises(TypeError, match="matrix"):
        quadratic_form_transform((2, 1, 3), ((1, 0),))


@pytest.mark.parametrize(
    ("form", "expected"),
    [
        ((2, 5, 6), (2, 1, 3)),
        ((3, -1, 2), (2, 1, 3)),
        ((6, 5, 2), (2, -1, 3)),
        ((2, -1, 3), (2, -1, 3)),
        ((1, -1, 6), (1, 1, 6)),
        ((3, 3, 2), (2, 1, 2)),
    ],
)
def test_quadratic_form_reduce(form, expected):
    from number_theory.arithmetic.quadratic_forms import quadratic_form_reduce

    reduced = quadratic_form_reduce(form)
    assert reduced == expected
    assert reduced[1] ** 2 - 4 * reduced[0] * reduced[2] == (
        form[1] ** 2 - 4 * form[0] * form[2]
    )
    assert abs(reduced[1]) <= reduced[0] <= reduced[2]
    assert not (
        (abs(reduced[1]) == reduced[0] or reduced[0] == reduced[2]) and reduced[1] < 0
    )


def test_quadratic_form_reduce_rejects_invalid_forms():
    from number_theory.arithmetic.quadratic_forms import quadratic_form_reduce

    with pytest.raises(TypeError):
        quadratic_form_reduce([2, 1, 3])

    with pytest.raises(TypeError):
        quadratic_form_reduce((2, True, 3))

    with pytest.raises(ValueError, match="positive definite"):
        quadratic_form_reduce((1, 2, 1))

    with pytest.raises(ValueError, match="primitive"):
        quadratic_form_reduce((2, 0, 2))


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ((2, -1, 3), (2, -1, 3), (2, 1, 3)),
        ((2, 1, 3), (2, -1, 3), (1, 1, 6)),
        ((2, 2, 3), (2, 2, 3), (1, 0, 5)),
        ((1, 1, 6), (2, -1, 3), (2, -1, 3)),
    ],
)
def test_quadratic_form_compose(first, second, expected):
    from number_theory.arithmetic.quadratic_forms import quadratic_form_compose

    assert quadratic_form_compose(first, second) == expected


def test_quadratic_form_compose_rejects_different_discriminants():
    from number_theory.arithmetic.quadratic_forms import quadratic_form_compose

    with pytest.raises(ValueError, match="same discriminant"):
        quadratic_form_compose((1, 0, 5), (1, 1, 6))


def test_quadratic_form_compose_rejects_nonprimitive_form():
    from number_theory.arithmetic.quadratic_forms import quadratic_form_compose

    with pytest.raises(ValueError, match="primitive"):
        quadratic_form_compose((2, 0, 2), (1, 0, 1))


def test_quadratic_form_compose_rejects_invalid_types():
    from number_theory.arithmetic.quadratic_forms import quadratic_form_compose

    with pytest.raises(TypeError, match="tuples"):
        quadratic_form_compose([1, 0, 5], (1, 0, 5))

    with pytest.raises(TypeError, match="integers"):
        quadratic_form_compose((1, False, 5), (1, 0, 5))


@pytest.mark.parametrize(
    "discriminant",
    [-3, -4, -7, -8, -15, -20, -23, -24, -31, -40, -47, -163],
)
def test_quadratic_form_composition_class_group_axioms(discriminant):
    from number_theory.arithmetic.quadratic_forms import (
        quadratic_form_compose,
        quadratic_form_reduce,
        reduced_positive_definite_binary_quadratic_forms,
    )

    forms = reduced_positive_definite_binary_quadratic_forms(discriminant)
    identity_b = discriminant % 2
    identity = (1, identity_b, (identity_b * identity_b - discriminant) // 4)

    assert identity in forms

    products = {}
    for first in forms:
        inverse = quadratic_form_reduce((first[0], -first[1], first[2]))
        assert inverse in forms
        assert quadratic_form_compose(first, inverse) == identity

        for second in forms:
            product = quadratic_form_compose(first, second)
            assert product in forms
            assert product == quadratic_form_compose(second, first)
            products[first, second] = product

    for first in forms:
        for second in forms:
            for third in forms:
                assert quadratic_form_compose(
                    products[first, second], third
                ) == quadratic_form_compose(first, products[second, third])


def _quadratic_ideal_principal_generator(ideal):
    from math import isqrt

    from number_theory.arithmetic.ideals import quadratic_principal_ideal
    from number_theory.arithmetic.quadratic_field import quadratic_integer_norm

    d = ideal.d
    target_norm = ideal.norm

    if d % 4 == 1:
        y_limit = isqrt(4 * target_norm // abs(d)) + 1
    else:
        y_limit = isqrt(target_norm // abs(d)) + 1

    x_limit = isqrt(target_norm) + y_limit + 1

    for y in range(-y_limit, y_limit + 1):
        for x in range(-x_limit, x_limit + 1):
            if quadratic_integer_norm(d, (x, y)) != target_norm:
                continue
            if quadratic_principal_ideal(d, (x, y)) == ideal:
                return x, y

    return None


@pytest.mark.parametrize(
    "discriminant",
    [-3, -4, -7, -8, -15, -20, -23, -24, -31, -40, -47, -163],
)
def test_quadratic_form_composition_agrees_with_ideal_class_multiplication(
    discriminant,
):
    from number_theory.arithmetic.ideals import (
        quadratic_ideal_inverse,
        quadratic_ideal_product,
    )
    from number_theory.arithmetic.quadratic_forms import (
        quadratic_form_compose,
        quadratic_form_to_ideal,
        reduced_positive_definite_binary_quadratic_forms,
    )

    radicand = discriminant if discriminant % 4 == 1 else discriminant // 4
    forms = reduced_positive_definite_binary_quadratic_forms(discriminant)
    ideals = {form: quadratic_form_to_ideal(radicand, form) for form in forms}

    for first in forms:
        for second in forms:
            composed = quadratic_form_compose(first, second)
            first_ideal = ideals[first]
            second_ideal = ideals[second]
            composed_ideal = ideals[composed]

            product = quadratic_ideal_product(first_ideal, second_ideal)
            conjugate = quadratic_ideal_inverse(composed_ideal).numerator
            comparison = quadratic_ideal_product(product, conjugate)

            generator = _quadratic_ideal_principal_generator(comparison)
            assert generator is not None, (
                f"Form composition disagrees with ideal classes for "
                f"D={discriminant}: {first} * {second} = {composed}; "
                f"comparison ideal={comparison}"
            )


@pytest.mark.parametrize(
    ("discriminant", "expected_class_number"),
    [
        (-3, 1),
        (-4, 1),
        (-7, 1),
        (-8, 1),
        (-15, 2),
        (-20, 2),
        (-23, 3),
        (-24, 2),
        (-31, 3),
        (-40, 2),
        (-47, 5),
        (-163, 1),
    ],
)
def test_quadratic_form_class_group_orders_and_element_orders(
    discriminant,
    expected_class_number,
):
    from number_theory.arithmetic.quadratic_forms import (
        quadratic_form_compose,
        reduced_positive_definite_binary_quadratic_forms,
    )

    forms = reduced_positive_definite_binary_quadratic_forms(discriminant)
    assert len(forms) == expected_class_number

    identity = next(form for form in forms if form[0] == 1)

    for form in forms:
        power = identity
        for _order in range(1, expected_class_number + 1):
            power = quadratic_form_compose(power, form)
            if power == identity:
                break
        else:
            pytest.fail(
                f"Element {form} has order greater than the class number "
                f"{expected_class_number} for D={discriminant}"
            )

        assert expected_class_number % _order == 0


@pytest.mark.parametrize(
    ("discriminant", "expected_class_number", "expected_exponent"),
    [
        (-3, 1, 1),
        (-4, 1, 1),
        (-15, 2, 2),
        (-23, 3, 3),
        (-47, 5, 5),
        (-84, 4, 2),
        (-163, 1, 1),
    ],
)
def test_quadratic_form_class_group_exponent(
    discriminant,
    expected_class_number,
    expected_exponent,
):
    from number_theory.arithmetic.quadratic_forms import (
        quadratic_form_compose,
        reduced_positive_definite_binary_quadratic_forms,
    )

    forms = reduced_positive_definite_binary_quadratic_forms(discriminant)
    assert len(forms) == expected_class_number

    identity = next(form for form in forms if form[0] == 1)
    _element_orders = []

    for form in forms:
        power = identity
        for _element_order in range(1, expected_class_number + 1):
            power = quadratic_form_compose(power, form)
            if power == identity:
                break
        else:
            pytest.fail(f"Element order exceeds class number for D={discriminant}")

        assert expected_class_number % _element_order == 0
        _element_orders.append(_element_order)

    assert max(_element_orders) == expected_exponent


@pytest.mark.parametrize(
    ("radicand", "expected_invariants"),
    [
        (-1, ()),
        (-2, ()),
        (-3, ()),
        (-5, (2,)),
        (-6, (2,)),
        (-15, (2,)),
        (-23, (3,)),
        (-21, (2, 2)),
        (-65, (2, 4)),
        (-47, (5,)),
        (-163, ()),
    ],
)
def test_quadratic_field_class_group_invariants(
    radicand,
    expected_invariants,
):
    from number_theory.arithmetic.quadratic_forms import (
        quadratic_field_class_group_invariants,
    )

    invariants = quadratic_field_class_group_invariants(radicand)

    assert invariants == expected_invariants
    assert all(
        invariants[index + 1] % invariants[index] == 0
        for index in range(len(invariants) - 1)
    )
