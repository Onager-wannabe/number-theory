import pytest

from number_theory.arithmetic.quadratic_field import (
    is_squarefree,
    quadratic_field_discriminant,
    quadratic_field_integral_basis,
)


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, True),
        (-1, True),
        (2, True),
        (3, True),
        (5, True),
        (6, True),
        (10, True),
        (30, True),
        (0, False),
        (4, False),
        (8, False),
        (12, False),
        (18, False),
        (-4, False),
        (-12, False),
    ],
)
def test_is_squarefree(n, expected):
    assert is_squarefree(n) is expected


@pytest.mark.parametrize(
    ("d", "expected"),
    [
        (5, 5),
        (13, 13),
        (17, 17),
        (-3, -3),
        (-7, -7),
        (2, 8),
        (3, 12),
        (6, 24),
        (-1, -4),
        (-2, -8),
        (-5, -20),
    ],
)
def test_quadratic_field_discriminant(d, expected):
    assert quadratic_field_discriminant(d) == expected


@pytest.mark.parametrize(
    ("d", "expected"),
    [
        (5, ("1", "(1 + sqrt(d)) / 2")),
        (13, ("1", "(1 + sqrt(d)) / 2")),
        (-3, ("1", "(1 + sqrt(d)) / 2")),
        (2, ("1", "sqrt(d)")),
        (3, ("1", "sqrt(d)")),
        (-1, ("1", "sqrt(d)")),
    ],
)
def test_quadratic_field_integral_basis(d, expected):
    assert quadratic_field_integral_basis(d) == expected


@pytest.mark.parametrize("d", [0, 1, 4, 8, 9, 12, -4, -8, -12])
def test_quadratic_field_rejects_invalid_radicands(d):
    with pytest.raises(ValueError):
        quadratic_field_discriminant(d)


@pytest.mark.parametrize("d", [0, 1, 4, 8, 9, 12, -4, -8, -12])
def test_integral_basis_rejects_invalid_radicands(d):
    with pytest.raises(ValueError):
        quadratic_field_integral_basis(d)


@pytest.mark.parametrize("value", [True, False, 2.5, "5", None])
def test_is_squarefree_rejects_non_integers(value):
    with pytest.raises(TypeError):
        is_squarefree(value)


@pytest.mark.parametrize("value", [True, False, 2.5, "5", None])
def test_discriminant_rejects_non_integer_radicands(value):
    with pytest.raises(TypeError):
        quadratic_field_discriminant(value)


@pytest.mark.parametrize("value", [True, False, 2.5, "5", None])
def test_integral_basis_rejects_non_integer_radicands(value):
    with pytest.raises(TypeError):
        quadratic_field_integral_basis(value)
