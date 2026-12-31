import pytest

from number_theory.arithmetic.real_quadratic_forms import (
    indefinite_quadratic_form_successor,
    reduced_indefinite_binary_quadratic_forms,
)


@pytest.mark.parametrize(
    ("discriminant", "expected"),
    [
        (5, ((-1, 1, 1), (1, 1, -1))),
        (8, ((-1, 2, 1), (1, 2, -1))),
        (
            12,
            (
                (-2, 2, 1),
                (-1, 2, 2),
                (1, 2, -2),
                (2, 2, -1),
            ),
        ),
        (13, ((-1, 3, 1), (1, 3, -1))),
        (
            24,
            (
                (-2, 4, 1),
                (-1, 4, 2),
                (1, 4, -2),
                (2, 4, -1),
            ),
        ),
    ],
)
def test_reduced_indefinite_binary_quadratic_forms(discriminant, expected):
    assert reduced_indefinite_binary_quadratic_forms(discriminant) == expected


@pytest.mark.parametrize("discriminant", [40, 56, 84])
def test_reduced_indefinite_forms_are_primitive_and_have_correct_discriminant(
    discriminant,
):
    from math import gcd

    forms = reduced_indefinite_binary_quadratic_forms(discriminant)

    assert forms
    for a, b, c in forms:
        assert b * b - 4 * a * c == discriminant
        assert gcd(abs(a), gcd(b, abs(c))) == 1
        assert b > 0
        assert b * b < discriminant


@pytest.mark.parametrize(
    ("discriminant", "expected_cycle_lengths"),
    [
        (5, (2,)),
        (8, (2,)),
        (12, (2, 2)),
        (13, (2,)),
        (24, (2, 2)),
        (40, (2, 6)),
        (56, (4, 4)),
        (84, (6, 6)),
    ],
)
def test_indefinite_form_successor_is_a_permutation(
    discriminant,
    expected_cycle_lengths,
):
    forms = reduced_indefinite_binary_quadratic_forms(discriminant)
    form_set = set(forms)
    successors = {form: indefinite_quadratic_form_successor(form) for form in forms}

    assert set(successors.values()) == form_set

    unseen = set(forms)
    cycle_lengths = []

    while unseen:
        start = min(unseen)
        current = start
        cycle = []

        while current not in cycle:
            assert current in form_set
            cycle.append(current)
            unseen.remove(current)
            current = successors[current]

        assert current == start
        cycle_lengths.append(len(cycle))

    assert tuple(sorted(cycle_lengths)) == expected_cycle_lengths


@pytest.mark.parametrize("value", [True, False, 2.5, "5", None])
def test_reduced_indefinite_forms_reject_non_integer_discriminants(value):
    with pytest.raises(TypeError):
        reduced_indefinite_binary_quadratic_forms(value)


@pytest.mark.parametrize("discriminant", [0, -5, 1, 4, 9, 16, 6, 7, 10])
def test_reduced_indefinite_forms_reject_invalid_discriminants(discriminant):
    with pytest.raises(ValueError):
        reduced_indefinite_binary_quadratic_forms(discriminant)


@pytest.mark.parametrize(
    "form",
    [
        [1, 1, -1],
        (1, True, -1),
        (1, 1),
        (1, 1, 1),
        (1, 1, -2),
        (2, 1, -1),
    ],
)
def test_indefinite_form_successor_rejects_invalid_forms(form):
    with pytest.raises((TypeError, ValueError)):
        indefinite_quadratic_form_successor(form)


@pytest.mark.parametrize("radicand", [2, 3, 5, 6, 10, 13, 14, 21, 30, 93])
def test_real_quadratic_form_to_ideal_recovers_every_reduced_form(radicand):
    from number_theory.arithmetic.ideals import QuadraticIdeal
    from number_theory.arithmetic.quadratic_field import (
        quadratic_field_discriminant,
        quadratic_integer_conjugate,
        quadratic_integer_multiply,
        quadratic_integer_norm,
        quadratic_integer_trace,
    )
    from number_theory.arithmetic.real_quadratic_forms import (
        real_quadratic_field_reduced_form_cycles,
        real_quadratic_form_to_ideal,
    )

    discriminant = quadratic_field_discriminant(radicand)
    trace_basis = 1 if radicand % 4 == 1 else 0
    count = 0

    for cycle in real_quadratic_field_reduced_form_cycles(radicand):
        for a, b, c in cycle:
            ideal = real_quadratic_form_to_ideal(radicand, (a, b, c))
            assert isinstance(ideal, QuadraticIdeal)

            beta = ((b - trace_basis) // 2, 1)
            if a > 0:
                scale = (1, 0)
            else:
                scale = (-trace_basis, 2)

            alpha = quadratic_integer_multiply(radicand, scale, (a, 0))
            gamma = quadratic_integer_multiply(radicand, scale, beta)

            cross = quadratic_integer_multiply(
                radicand,
                alpha,
                quadratic_integer_conjugate(radicand, gamma),
            )

            norm_ideal = ideal.norm

            assert ideal.contains(alpha)
            assert ideal.contains(gamma)

            lattice_index = abs(alpha[0] * gamma[1] - alpha[1] * gamma[0])
            assert lattice_index == norm_ideal

            recovered = (
                quadratic_integer_norm(radicand, alpha) // norm_ideal,
                quadratic_integer_trace(radicand, cross) // norm_ideal,
                quadratic_integer_norm(radicand, gamma) // norm_ideal,
            )

            assert recovered == (a, b, c)
            assert norm_ideal == abs(a * quadratic_integer_norm(radicand, scale))
            assert b * b - 4 * a * c == discriminant
            count += 1

    assert count > 0


@pytest.mark.parametrize("radicand", [True, False, 2.5, "5", None])
def test_real_quadratic_form_to_ideal_rejects_non_integer_radicands(radicand):
    from number_theory.arithmetic.real_quadratic_forms import (
        real_quadratic_form_to_ideal,
    )

    with pytest.raises(TypeError):
        real_quadratic_form_to_ideal(radicand, (1, 1, -1))


@pytest.mark.parametrize("radicand", [0, 1, -2, 4, 8, 12])
def test_real_quadratic_form_to_ideal_rejects_invalid_radicands(radicand):
    from number_theory.arithmetic.real_quadratic_forms import (
        real_quadratic_form_to_ideal,
    )

    with pytest.raises(ValueError):
        real_quadratic_form_to_ideal(radicand, (1, 1, -1))


@pytest.mark.parametrize(
    "form",
    [
        [1, 1, -1],
        (1, True, -1),
        (1, 1),
        (1, 1, -1.0),
        (0, 1, 0),
        (1, 1, 1),
        (1, 3, -1),
        (2, 2, -1),
    ],
)
def test_real_quadratic_form_to_ideal_rejects_invalid_forms(form):
    from number_theory.arithmetic.real_quadratic_forms import (
        real_quadratic_form_to_ideal,
    )

    with pytest.raises((TypeError, ValueError)):
        real_quadratic_form_to_ideal(2, form)


@pytest.mark.parametrize("radicand", [2, 3, 5, 6, 10, 13, 14, 21, 30, 93])
def test_real_quadratic_reduction_preserves_narrow_ideal_class(radicand):
    from number_theory.arithmetic.ideals import (
        FractionalQuadraticIdeal,
        quadratic_fractional_ideal_product,
        quadratic_principal_ideal,
    )
    from number_theory.arithmetic.quadratic_field import (
        quadratic_field_discriminant,
        quadratic_integer_multiply,
    )
    from number_theory.arithmetic.real_quadratic_forms import (
        indefinite_quadratic_form_successor,
        real_quadratic_field_reduced_form_cycles,
        real_quadratic_form_to_ideal,
    )

    discriminant = quadratic_field_discriminant(radicand)
    trace_basis = 1 if radicand % 4 == 1 else 0
    sqrt_discriminant = (-trace_basis, 2)

    for cycle in real_quadratic_field_reduced_form_cycles(radicand):
        for form in cycle:
            a, b, _ = form
            successor = indefinite_quadratic_form_successor(form)
            c = successor[0]

            assert a * c < 0

            beta_conjugate = ((b - trace_basis) // 2 + trace_basis, -1)
            numerator = quadratic_integer_multiply(
                radicand,
                sqrt_discriminant,
                beta_conjugate,
            )

            denominator = abs(a) * discriminant if a < 0 else a

            principal = quadratic_principal_ideal(radicand, numerator)
            scaling = FractionalQuadraticIdeal(principal, denominator)

            current_ideal = real_quadratic_form_to_ideal(radicand, form)
            next_ideal = real_quadratic_form_to_ideal(radicand, successor)

            scaled_current = quadratic_fractional_ideal_product(
                FractionalQuadraticIdeal(current_ideal, 1),
                scaling,
            )

            assert scaled_current == FractionalQuadraticIdeal(next_ideal, 1)
