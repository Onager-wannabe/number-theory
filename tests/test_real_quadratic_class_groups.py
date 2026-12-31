import pytest

from number_theory.arithmetic.real_quadratic_forms import (
    indefinite_quadratic_form_successor,
    real_quadratic_field_class_number,
    real_quadratic_field_narrow_class_number,
    real_quadratic_field_reduced_form_cycles,
)


@pytest.mark.parametrize(
    ("radicand", "expected_cycle_lengths"),
    [
        (2, (2,)),
        (3, (2, 2)),
        (5, (2,)),
        (6, (2, 2)),
        (10, (2, 6)),
        (13, (2,)),
        (14, (4, 4)),
        (21, (2, 2)),
    ],
)
def test_real_quadratic_field_reduced_form_cycles(
    radicand,
    expected_cycle_lengths,
):
    cycles = real_quadratic_field_reduced_form_cycles(radicand)

    assert tuple(sorted(map(len, cycles))) == expected_cycle_lengths

    forms = [form for cycle in cycles for form in cycle]
    assert len(forms) == len(set(forms))

    for cycle in cycles:
        for index, form in enumerate(cycle):
            assert (
                indefinite_quadratic_form_successor(form)
                == cycle[(index + 1) % len(cycle)]
            )


@pytest.mark.parametrize(
    ("radicand", "expected"),
    [
        (2, 1),
        (3, 2),
        (5, 1),
        (6, 2),
        (10, 2),
        (13, 1),
        (14, 2),
        (21, 2),
        (29, 1),
        (30, 4),
        (31, 2),
        (33, 2),
        (34, 4),
        (37, 1),
        (41, 1),
        (46, 2),
        (53, 1),
        (57, 2),
        (65, 2),
        (69, 2),
        (73, 1),
        (85, 2),
        (93, 2),
    ],
)
def test_real_quadratic_field_narrow_class_number(radicand, expected):
    assert real_quadratic_field_narrow_class_number(radicand) == expected


@pytest.mark.parametrize(
    ("radicand", "expected"),
    [
        (2, 1),
        (3, 1),
        (5, 1),
        (6, 1),
        (10, 2),
        (13, 1),
        (14, 1),
        (21, 1),
        (29, 1),
        (30, 2),
        (31, 1),
        (33, 1),
        (34, 2),
        (37, 1),
        (41, 1),
        (46, 1),
        (53, 1),
        (57, 1),
        (65, 2),
        (69, 1),
        (73, 1),
        (85, 2),
        (93, 1),
    ],
)
def test_real_quadratic_field_class_number(radicand, expected):
    assert real_quadratic_field_class_number(radicand) == expected


@pytest.mark.parametrize("value", [True, False, 2.5, "5", None])
def test_real_quadratic_field_cycles_reject_non_integer_radicands(value):
    with pytest.raises(TypeError):
        real_quadratic_field_reduced_form_cycles(value)


@pytest.mark.parametrize("radicand", [-5, -1, 0, 1, 4, 8, 9, 12])
def test_real_quadratic_field_cycles_reject_invalid_radicands(radicand):
    with pytest.raises(ValueError):
        real_quadratic_field_reduced_form_cycles(radicand)


@pytest.mark.parametrize("radicand", [True, 2.5, "5", None, -5, 0, 1, 4, 8])
def test_real_quadratic_field_class_numbers_reject_invalid_radicands(radicand):
    with pytest.raises((TypeError, ValueError)):
        real_quadratic_field_class_number(radicand)
    with pytest.raises((TypeError, ValueError)):
        real_quadratic_field_narrow_class_number(radicand)
