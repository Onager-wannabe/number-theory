from fractions import Fraction
from math import isqrt

import pytest

from number_theory.arithmetic.quadratic_field import (
    is_squarefree,
    quadratic_field_discriminant,
    quadratic_field_fundamental_unit,
    quadratic_field_integral_basis,
    quadratic_field_is_integer,
    quadratic_field_to_integer_basis,
    quadratic_integer_norm,
    quadratic_integer_to_field_basis,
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


@pytest.mark.parametrize(
    ("element", "expected"),
    [((3, 2), (3, -2)), ((1, 0), (1, 0)), ((0, -4), (0, 4))],
)
def test_quadratic_field_conjugate(element, expected):
    from number_theory.arithmetic.quadratic_field import quadratic_field_conjugate

    assert quadratic_field_conjugate(2, element) == expected


@pytest.mark.parametrize(
    ("element", "expected"),
    [((3, 2), 6), ((1, 0), 2), ((0, -4), 0)],
)
def test_quadratic_field_trace(element, expected):
    from number_theory.arithmetic.quadratic_field import quadratic_field_trace

    assert quadratic_field_trace(2, element) == expected


@pytest.mark.parametrize(
    ("d", "element", "expected"),
    [(2, (3, 2), 1), (5, (1, 1), -4), (-1, (3, 2), 13)],
)
def test_quadratic_field_norm(d, element, expected):
    from number_theory.arithmetic.quadratic_field import quadratic_field_norm

    assert quadratic_field_norm(d, element) == expected


@pytest.mark.parametrize(
    "function",
    [
        "quadratic_field_conjugate",
        "quadratic_field_trace",
        "quadratic_field_norm",
    ],
)
def test_quadratic_field_operations_reject_invalid_elements(function):
    from number_theory.arithmetic import quadratic_field

    operation = getattr(quadratic_field, function)
    with pytest.raises(TypeError):
        operation(2, (1,))
    with pytest.raises(TypeError):
        operation(2, (1, True))


@pytest.mark.parametrize(
    ("function_name", "expected"),
    [
        ("quadratic_field_conjugate", (Fraction(1, 2), Fraction(-2, 3))),
        ("quadratic_field_trace", Fraction(1, 1)),
        ("quadratic_field_norm", Fraction(-23, 36)),
    ],
)
def test_quadratic_field_operations_support_exact_rationals(function_name, expected):
    from number_theory.arithmetic import quadratic_field

    operation = getattr(quadratic_field, function_name)
    assert operation(2, (Fraction(1, 2), Fraction(2, 3))) == expected


@pytest.mark.parametrize(
    "function_name",
    [
        "quadratic_field_conjugate",
        "quadratic_field_trace",
        "quadratic_field_norm",
    ],
)
def test_quadratic_field_operations_reject_floats(function_name):
    from number_theory.arithmetic import quadratic_field

    operation = getattr(quadratic_field, function_name)
    with pytest.raises(TypeError):
        operation(2, (1.0, 2))


def test_quadratic_integer_arithmetic():
    from number_theory import quadratic_integer_add, quadratic_integer_multiply

    assert quadratic_integer_add(5, (2, 3), (-1, 4)) == (1, 7)
    assert quadratic_integer_multiply(5, (2, 3), (-1, 4)) == (10, 17)
    assert quadratic_integer_add(-3, (2, 3), (-1, 4)) == (1, 7)
    assert quadratic_integer_multiply(-3, (2, 3), (-1, 4)) == (-14, 17)
    assert quadratic_integer_multiply(2, (2, 3), (-1, 4)) == (22, 5)


def test_quadratic_integer_conjugate_trace_and_norm():
    from number_theory import (
        quadratic_integer_conjugate,
        quadratic_integer_norm,
        quadratic_integer_trace,
    )

    for d, element, conjugate, trace, norm in (
        (5, (2, 3), (5, -3), 7, 1),
        (-2, (2, 3), (2, -3), 4, 22),
        (2, (2, 3), (2, -3), 4, -14),
    ):
        assert quadratic_integer_conjugate(d, element) == conjugate
        assert quadratic_integer_trace(d, element) == trace
        assert quadratic_integer_norm(d, element) == norm


def test_quadratic_integer_operations_reject_invalid_radicands():
    from number_theory import (
        quadratic_integer_add,
        quadratic_integer_conjugate,
        quadratic_integer_multiply,
        quadratic_integer_norm,
        quadratic_integer_trace,
    )

    unary = (
        quadratic_integer_conjugate,
        quadratic_integer_norm,
        quadratic_integer_trace,
    )
    binary = (quadratic_integer_add, quadratic_integer_multiply)

    for operation in unary:
        for d in (0, 1, 4, 8):
            with pytest.raises(ValueError):
                operation(d, (1, 2))

    for operation in binary:
        for d in (0, 1, 4, 8):
            with pytest.raises(ValueError):
                operation(d, (1, 2), (3, 4))

    for operation in (*unary, *binary):
        args = (True, (1, 2)) if operation in unary else (True, (1, 2), (3, 4))
        with pytest.raises(TypeError):
            operation(*args)


def test_quadratic_integer_operations_reject_invalid_coordinates():
    from number_theory import (
        quadratic_integer_add,
        quadratic_integer_conjugate,
        quadratic_integer_multiply,
        quadratic_integer_norm,
        quadratic_integer_trace,
    )

    unary = (
        quadratic_integer_conjugate,
        quadratic_integer_norm,
        quadratic_integer_trace,
    )
    binary = (quadratic_integer_add, quadratic_integer_multiply)

    for operation in unary:
        for element in ((1, True), (1, 2.0), [1, 2]):
            with pytest.raises(TypeError):
                operation(5, element)

    for operation in binary:
        for element in ((1, True), (1, 2.0), [1, 2]):
            with pytest.raises(TypeError):
                operation(5, element, (3, 4))


@pytest.mark.parametrize(
    ("d", "p", "expected"),
    [
        (2, 2, "ramified"),
        (2, 3, "inert"),
        (2, 7, "split"),
        (5, 2, "inert"),
        (5, 3, "inert"),
        (5, 11, "split"),
        (5, 5, "ramified"),
        (-1, 2, "ramified"),
        (-1, 5, "split"),
        (-1, 3, "inert"),
        (-3, 2, "inert"),
        (-3, 3, "ramified"),
        (-3, 7, "split"),
        (13, 2, "inert"),
        (13, 3, "split"),
        (13, 13, "ramified"),
    ],
)
def test_quadratic_field_prime_splitting(d, p, expected):
    from number_theory import quadratic_field_prime_splitting

    assert quadratic_field_prime_splitting(d, p) == expected


@pytest.mark.parametrize("d", [0, 1, 4, 8, 9, 12, -4, -8])
def test_quadratic_field_prime_splitting_rejects_invalid_radicands(d):
    from number_theory import quadratic_field_prime_splitting

    with pytest.raises(ValueError):
        quadratic_field_prime_splitting(d, 3)


@pytest.mark.parametrize("p", [0, 1, -2, -3, 4, 9, 15, 21])
def test_quadratic_field_prime_splitting_rejects_non_primes(p):
    from number_theory import quadratic_field_prime_splitting

    with pytest.raises(ValueError, match="p must be a positive prime"):
        quadratic_field_prime_splitting(5, p)


@pytest.mark.parametrize("value", [True, False, 2.5, "5", None])
def test_quadratic_field_prime_splitting_rejects_non_integer_arguments(value):
    from number_theory import quadratic_field_prime_splitting

    with pytest.raises(TypeError):
        quadratic_field_prime_splitting(value, 3)
    with pytest.raises(TypeError):
        quadratic_field_prime_splitting(5, value)


@pytest.mark.parametrize(
    ("d", "alpha", "beta", "expected_add", "expected_multiply"),
    [
        (2, (3, 2), (1, -1), (4, 1), (-1, -1)),
        (
            5,
            (Fraction(1, 2), Fraction(2, 3)),
            (2, 1),
            (Fraction(5, 2), Fraction(5, 3)),
            (Fraction(13, 3), Fraction(11, 6)),
        ),
        (-3, (1, 2), (3, -1), (4, 1), (9, 5)),
    ],
)
def test_quadratic_field_add_and_multiply(
    d, alpha, beta, expected_add, expected_multiply
):
    from number_theory import quadratic_field_add, quadratic_field_multiply

    assert quadratic_field_add(d, alpha, beta) == expected_add
    assert quadratic_field_multiply(d, alpha, beta) == expected_multiply


@pytest.mark.parametrize(
    ("d", "element", "expected"),
    [
        (2, (3, 2), (Fraction(3), Fraction(-2))),
        (5, (1, 1), (Fraction(-1, 4), Fraction(1, 4))),
        (-1, (3, 2), (Fraction(3, 13), Fraction(-2, 13))),
        (2, (Fraction(1, 2), Fraction(1, 3)), (Fraction(18, 1), Fraction(-12, 1))),
    ],
)
def test_quadratic_field_inverse(d, element, expected):
    from number_theory import quadratic_field_inverse, quadratic_field_multiply

    inverse = quadratic_field_inverse(d, element)
    assert inverse == expected
    assert quadratic_field_multiply(d, element, inverse) == (Fraction(1), Fraction(0))


def test_quadratic_field_inverse_rejects_zero():
    from number_theory import quadratic_field_inverse

    with pytest.raises(ValueError, match="zero element"):
        quadratic_field_inverse(2, (0, 0))


@pytest.mark.parametrize(
    "function_name",
    [
        "quadratic_field_add",
        "quadratic_field_multiply",
        "quadratic_field_inverse",
    ],
)
def test_new_quadratic_field_operations_validate_inputs(function_name):
    from number_theory.arithmetic import quadratic_field

    operation = getattr(quadratic_field, function_name)

    with pytest.raises(ValueError):
        if function_name == "quadratic_field_inverse":
            operation(4, (1, 2))
        else:
            operation(4, (1, 2), (3, 4))

    with pytest.raises(TypeError):
        if function_name == "quadratic_field_inverse":
            operation(2, (1, True))
        else:
            operation(2, (1, True), (3, 4))

    with pytest.raises(TypeError):
        if function_name == "quadratic_field_inverse":
            operation(2, (1.0, 2))
        else:
            operation(2, (1.0, 2), (3, 4))

    with pytest.raises(TypeError):
        if function_name == "quadratic_field_inverse":
            operation(2, [1, 2])
        else:
            operation(2, [1, 2], (3, 4))


@pytest.mark.parametrize(
    ("d", "element", "expected"),
    [
        (2, (0, 1), (Fraction(-2), Fraction(0), Fraction(1))),
        (3, (1, 2), (Fraction(-11), Fraction(-2), Fraction(1))),
        (
            5,
            (Fraction(1, 2), Fraction(1, 2)),
            (Fraction(-1), Fraction(-1), Fraction(1)),
        ),
        (7, (3, 0), (Fraction(-3), Fraction(1))),
        (-1, (0, 1), (Fraction(1), Fraction(0), Fraction(1))),
        (-1, (2, Fraction(3, 2)), (Fraction(25, 4), Fraction(-4), Fraction(1))),
    ],
)
def test_quadratic_field_minimal_polynomial(d, element, expected):
    from number_theory import quadratic_field_minimal_polynomial

    assert quadratic_field_minimal_polynomial(d, element) == expected


@pytest.mark.parametrize("element", [(0, 0), (Fraction(7, 3), 0)])
def test_quadratic_field_minimal_polynomial_of_rational_elements(element):
    from number_theory import quadratic_field_minimal_polynomial

    a = Fraction(element[0])
    assert quadratic_field_minimal_polynomial(2, element) == (
        -a,
        Fraction(1),
    )


def test_quadratic_field_minimal_polynomial_rejects_invalid_input():
    from number_theory import quadratic_field_minimal_polynomial

    with pytest.raises(ValueError):
        quadratic_field_minimal_polynomial(4, (1, 1))

    with pytest.raises(TypeError):
        quadratic_field_minimal_polynomial(2, (1, True))

    with pytest.raises(TypeError):
        quadratic_field_minimal_polynomial(2, (1.5, 1))


@pytest.mark.parametrize(
    ("d", "element", "expected"),
    [
        (5, (Fraction(1, 2), Fraction(1, 2)), True),
        (5, (Fraction(1, 3), Fraction(1, 3)), False),
        (5, (Fraction(1, 2), Fraction(0)), False),
        (2, (3, 2), True),
        (2, (Fraction(1, 2), 2), False),
        (-3, (Fraction(3, 2), Fraction(1, 2)), True),
        (-3, (Fraction(1, 2), Fraction(0)), False),
    ],
)
def test_quadratic_field_is_integer(d, element, expected):
    assert quadratic_field_is_integer(d, element) is expected


def test_quadratic_field_integral_basis_conversions():
    assert quadratic_field_to_integer_basis(5, (Fraction(1, 2), Fraction(1, 2))) == (
        0,
        1,
    )
    assert quadratic_integer_to_field_basis(5, (2, 3)) == (
        Fraction(7, 2),
        Fraction(3, 2),
    )
    assert quadratic_field_to_integer_basis(2, (3, 2)) == (3, 2)
    assert quadratic_integer_to_field_basis(-3, (2, -4)) == (
        Fraction(0),
        Fraction(-2),
    )


def test_quadratic_field_to_integer_basis_rejects_non_integers():
    with pytest.raises(ValueError):
        quadratic_field_to_integer_basis(5, (Fraction(1, 2), 0))
    with pytest.raises(TypeError):
        quadratic_field_to_integer_basis(5, (1.0, 0))
    with pytest.raises(ValueError):
        quadratic_field_to_integer_basis(4, (1, 0))


def test_quadratic_field_integer_conversions_reject_invalid_coordinates():
    with pytest.raises(TypeError):
        quadratic_integer_to_field_basis(5, (1, True))
    with pytest.raises(TypeError):
        quadratic_field_is_integer(5, (1.0, 0))
    with pytest.raises(ValueError):
        quadratic_field_is_integer(4, (1, 0))


@pytest.mark.parametrize(
    ("d", "expected", "expected_norm"),
    [
        (2, (1, 1), -1),
        (3, (2, 1), 1),
        (5, (0, 1), -1),
        (6, (5, 2), 1),
        (7, (8, 3), 1),
        (10, (3, 1), -1),
        (13, (1, 1), -1),
        (17, (3, 2), -1),
        (19, (170, 39), 1),
        (21, (2, 1), 1),
        (29, (2, 1), -1),
        (33, (19, 8), 1),
        (37, (5, 2), -1),
        (41, (27, 10), -1),
    ],
)
def test_quadratic_field_fundamental_unit(d, expected, expected_norm):
    unit = quadratic_field_fundamental_unit(d)
    assert unit == expected
    assert quadratic_integer_norm(d, unit) == expected_norm


def _sign_of_quadratic_surd(r, s, d):
    if s == 0:
        return (r > 0) - (r < 0)
    if r == 0:
        return (s > 0) - (s < 0)
    if (r > 0) == (s > 0):
        return 1 if r > 0 else -1
    comparison = r * r - d * s * s
    if comparison == 0:
        return 0
    return (1 if r > 0 else -1) if comparison > 0 else (1 if s > 0 else -1)


def _compare_integral_quadratic_elements(d, left, right):
    x, y = left
    a, b = right
    if d % 4 == 1:
        return _sign_of_quadratic_surd(2 * (x - a) + y - b, y - b, d)
    return _sign_of_quadratic_surd(x - a, y - b, d)


@pytest.mark.parametrize(
    ("d", "expected"),
    [
        (2, (1, 1)),
        (3, (2, 1)),
        (5, (0, 1)),
        (6, (5, 2)),
        (7, (8, 3)),
        (10, (3, 1)),
        (11, (10, 3)),
        (13, (1, 1)),
        (14, (15, 4)),
        (15, (4, 1)),
        (17, (3, 2)),
        (19, (170, 39)),
        (31, (1520, 273)),
        (43, (3482, 531)),
    ],
)
def test_quadratic_field_fundamental_unit_is_minimal(d, expected):
    unit = quadratic_field_fundamental_unit(d)
    assert unit == expected

    _, b = unit
    for y in range(1, b + 1):
        if d % 4 == 1:
            limit = isqrt(d * y * y + 4)
            candidates = (
                ((z - y) // 2, y) for z in range(-limit, limit + 1) if (z - y) % 2 == 0
            )
        else:
            limit = isqrt(d * y * y + 1)
            candidates = ((x, y) for x in range(-limit, limit + 1))

        for candidate in candidates:
            if quadratic_integer_norm(d, candidate) not in (-1, 1):
                continue
            if _compare_integral_quadratic_elements(d, candidate, (0, 0)) <= 0:
                continue
            if _compare_integral_quadratic_elements(d, candidate, (1, 0)) <= 0:
                continue
            assert _compare_integral_quadratic_elements(d, candidate, unit) >= 0, (
                d,
                unit,
                candidate,
            )


@pytest.mark.parametrize("d", [-2, -3, -5])
def test_quadratic_field_fundamental_unit_rejects_imaginary_fields(d):
    with pytest.raises(ValueError):
        quadratic_field_fundamental_unit(d)


@pytest.mark.parametrize("d", [0, 1, 4, 8, 9, 12])
def test_quadratic_field_fundamental_unit_rejects_invalid_radicands(d):
    with pytest.raises(ValueError):
        quadratic_field_fundamental_unit(d)


@pytest.mark.parametrize("value", [True, False, 2.5, "5", None])
def test_quadratic_field_fundamental_unit_rejects_non_integer_radicands(
    value,
):
    with pytest.raises(TypeError):
        quadratic_field_fundamental_unit(value)
