"""Tests for exact arithmetic in cyclotomic fields."""

from fractions import Fraction

import pytest

from number_theory import (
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


@pytest.mark.parametrize(
    ("n", "expected"),
    [(1, 1), (2, 1), (3, 2), (4, 2), (5, 4), (6, 2), (8, 4), (12, 4)],
)
def test_cyclotomic_field_degree(n: int, expected: int) -> None:
    assert cyclotomic_field_degree(n) == expected


@pytest.mark.parametrize("n", [0, -1])
def test_cyclotomic_field_degree_rejects_non_positive_indices(n: int) -> None:
    with pytest.raises(ValueError):
        cyclotomic_field_degree(n)


@pytest.mark.parametrize("n", [True, 1.5, "5"])
def test_cyclotomic_field_degree_rejects_non_integer_indices(n: object) -> None:
    with pytest.raises(TypeError):
        cyclotomic_field_degree(n)  # type: ignore[arg-type]


def test_reduction_preserves_polynomials_below_field_degree() -> None:
    polynomial = (1, Fraction(1, 2), 3, Fraction(-2, 3))
    assert cyclotomic_field_reduce(5, polynomial) == tuple(
        Fraction(value) for value in polynomial
    )


def test_reduction_uses_cyclotomic_relation() -> None:
    # Phi_5(x) = 1 + x + x^2 + x^3 + x^4.
    assert cyclotomic_field_reduce(5, (1, 1, 1, 1, 1)) == (Fraction(0),)


def test_reduction_of_x_to_the_n_is_one() -> None:
    for n in range(1, 16):
        polynomial = (0,) * n + (1,)
        assert cyclotomic_field_reduce(n, polynomial) == (Fraction(1),)


def test_reduction_accepts_zero_polynomial() -> None:
    assert cyclotomic_field_reduce(5, ()) == (Fraction(0),)
    assert cyclotomic_field_reduce(5, (0, 0, 0)) == (Fraction(0),)


@pytest.mark.parametrize("coefficients", [(1.5,), (True,), ("1",), [1, 2]])
def test_reduction_rejects_invalid_coefficients(coefficients: object) -> None:
    with pytest.raises(TypeError):
        cyclotomic_field_reduce(5, coefficients)  # type: ignore[arg-type]


def test_reduction_rejects_invalid_index() -> None:
    with pytest.raises(ValueError):
        cyclotomic_field_reduce(0, (1,))


def test_addition_and_multiplication_in_fifth_cyclotomic_field() -> None:
    one = (1,)
    zeta = (0, 1)
    assert cyclotomic_field_add(5, one, zeta) == (
        Fraction(1),
        Fraction(1),
    )
    assert cyclotomic_field_multiply(5, zeta, zeta) == (
        Fraction(0),
        Fraction(0),
        Fraction(1),
    )


def test_fifth_root_of_unity_has_order_five() -> None:
    zeta = (0, 1)
    power = (1,)
    for _ in range(5):
        power = cyclotomic_field_multiply(5, power, zeta)
    assert power == (Fraction(1),)


def test_multiplication_respects_cyclotomic_relation() -> None:
    # In Q(zeta_5), zeta_5^4 = -(1 + zeta_5 + zeta_5^2 + zeta_5^3).
    zeta = (0, 1)
    power = (1,)
    for _ in range(4):
        power = cyclotomic_field_multiply(5, power, zeta)
    expected = (Fraction(-1),) * 4
    assert power == expected


def test_addition_is_associative() -> None:
    a = (1, 2)
    b = (Fraction(1, 2), 0, 1)
    c = (3, Fraction(-1, 3))
    left = cyclotomic_field_add(7, cyclotomic_field_add(7, a, b), c)
    right = cyclotomic_field_add(7, a, cyclotomic_field_add(7, b, c))
    assert left == right


def test_multiplication_is_associative() -> None:
    a = (1, 2)
    b = (Fraction(1, 2), 0, 1)
    c = (3, Fraction(-1, 3))
    left = cyclotomic_field_multiply(7, cyclotomic_field_multiply(7, a, b), c)
    right = cyclotomic_field_multiply(7, a, cyclotomic_field_multiply(7, b, c))
    assert left == right


def test_multiplication_is_distributive() -> None:
    a = (1, 2)
    b = (Fraction(1, 2), 0, 1)
    c = (3, Fraction(-1, 3))
    left = cyclotomic_field_multiply(7, a, cyclotomic_field_add(7, b, c))
    right = cyclotomic_field_add(
        7,
        cyclotomic_field_multiply(7, a, b),
        cyclotomic_field_multiply(7, a, c),
    )
    assert left == right


def test_zero_and_one_are_multiplicative_identity_elements() -> None:
    zero = (0,)
    one = (1,)
    alpha = (Fraction(2, 3), 1, Fraction(-4, 5))
    assert cyclotomic_field_add(5, alpha, zero) == tuple(
        Fraction(value) for value in alpha
    )
    assert cyclotomic_field_multiply(5, alpha, one) == tuple(
        Fraction(value) for value in alpha
    )
    assert cyclotomic_field_multiply(5, alpha, zero) == (Fraction(0),)


def test_addition_is_commutative() -> None:
    alpha = (1, Fraction(2, 3), -4)
    beta = (Fraction(-1, 2), 3, 2)
    assert cyclotomic_field_add(7, alpha, beta) == cyclotomic_field_add(7, beta, alpha)


def test_multiplication_is_commutative() -> None:
    alpha = (1, Fraction(2, 3), -4)
    beta = (Fraction(-1, 2), 3, 2)
    assert cyclotomic_field_multiply(7, alpha, beta) == (
        cyclotomic_field_multiply(7, beta, alpha)
    )


def test_first_cyclotomic_field_is_rational_field() -> None:
    assert cyclotomic_field_degree(1) == 1
    assert cyclotomic_field_reduce(1, (0, 1)) == (Fraction(1),)
    assert cyclotomic_field_add(1, (Fraction(1, 2),), (Fraction(1, 3),)) == (
        Fraction(5, 6),
    )
    assert cyclotomic_field_multiply(1, (2, 3), (4, 5)) == (Fraction(45),)


def test_fifth_cyclotomic_field_conjugates_of_root_of_unity() -> None:
    zeta = (0, 1)
    expected = (
        (Fraction(0), Fraction(1)),
        (Fraction(0), Fraction(0), Fraction(1)),
        (Fraction(0), Fraction(0), Fraction(0), Fraction(1)),
        (Fraction(-1), Fraction(-1), Fraction(-1), Fraction(-1)),
    )
    assert cyclotomic_field_conjugates(5, zeta) == expected


def test_cyclotomic_field_conjugates_retain_repetitions() -> None:
    assert cyclotomic_field_conjugates(5, (2,)) == ((Fraction(2),),) * 4


def test_first_cyclotomic_field_has_one_conjugate() -> None:
    assert cyclotomic_field_conjugates(1, (3, 2)) == ((Fraction(5),),)


def test_fifth_cyclotomic_field_trace_and_norm_of_root_of_unity() -> None:
    zeta = (0, 1)
    assert cyclotomic_field_trace(5, zeta) == Fraction(-1)
    assert cyclotomic_field_norm(5, zeta) == Fraction(1)


def test_eighth_cyclotomic_field_trace_and_norm_of_root_of_unity() -> None:
    zeta = (0, 1)
    assert cyclotomic_field_trace(8, zeta) == Fraction(0)
    assert cyclotomic_field_norm(8, zeta) == Fraction(1)


def test_trace_and_norm_of_rational_element() -> None:
    alpha = (Fraction(3, 2),)
    assert cyclotomic_field_trace(5, alpha) == Fraction(6)
    assert cyclotomic_field_norm(5, alpha) == Fraction(81, 16)


def test_trace_and_norm_in_first_cyclotomic_field() -> None:
    alpha = (Fraction(7, 3),)
    assert cyclotomic_field_trace(1, alpha) == Fraction(7, 3)
    assert cyclotomic_field_norm(1, alpha) == Fraction(7, 3)


@pytest.mark.parametrize("n", [0, -1, -5])
def test_cyclotomic_field_conjugates_reject_non_positive_indices(
    n: int,
) -> None:
    with pytest.raises(ValueError):
        cyclotomic_field_conjugates(n, (1,))


@pytest.mark.parametrize("n", [True, 1.5, "5"])
def test_cyclotomic_field_conjugates_reject_non_integer_indices(
    n: object,
) -> None:
    with pytest.raises(TypeError):
        cyclotomic_field_conjugates(n, (1,))  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "function",
    [
        cyclotomic_field_conjugates,
        cyclotomic_field_trace,
        cyclotomic_field_norm,
    ],
)
def test_new_cyclotomic_field_functions_reject_invalid_coefficients(
    function,
) -> None:
    with pytest.raises(TypeError):
        function(5, (1.5,))


def test_trace_and_norm_of_one_minus_fifth_root_of_unity() -> None:
    alpha = (1, -1)
    assert cyclotomic_field_trace(5, alpha) == Fraction(5)
    assert cyclotomic_field_norm(5, alpha) == Fraction(5)


def test_trace_and_norm_of_zero_element() -> None:
    zero = (0,)
    assert cyclotomic_field_trace(5, zero) == Fraction(0)
    assert cyclotomic_field_norm(5, zero) == Fraction(0)


@pytest.mark.parametrize(
    ("n", "alpha"),
    [
        (1, (2,)),
        (1, (Fraction(3, 7),)),
        (2, (0, 1)),
        (3, (0, 1)),
        (5, (0, 1)),
        (5, (1, -1)),
        (5, (2, 1, 3)),
        (8, (1, 0, 1)),
        (12, (Fraction(2, 3), 1, -1)),
    ],
)
def test_cyclotomic_field_inverse_multiplies_to_one(
    n: int,
    alpha: tuple[int | Fraction, ...],
) -> None:
    inverse = cyclotomic_field_inverse(n, alpha)
    assert cyclotomic_field_multiply(n, alpha, inverse) == (Fraction(1),)
    assert len(inverse) <= cyclotomic_field_degree(n)
    assert len(inverse) == 1 or inverse[-1] != 0


@pytest.mark.parametrize("n", [1, 2, 3, 5, 8, 12])
@pytest.mark.parametrize("zero", [(0,), (0, 0, 0), ()])
def test_cyclotomic_field_inverse_rejects_zero(
    n: int,
    zero: tuple[int, ...],
) -> None:
    with pytest.raises(ValueError, match="zero"):
        cyclotomic_field_inverse(n, zero)


@pytest.mark.parametrize("n", [0, -1])
def test_cyclotomic_field_inverse_rejects_non_positive_indices(
    n: int,
) -> None:
    with pytest.raises(ValueError):
        cyclotomic_field_inverse(n, (1,))


@pytest.mark.parametrize("n", [True, 1.5, "5"])
def test_cyclotomic_field_inverse_rejects_non_integer_indices(
    n: object,
) -> None:
    with pytest.raises(TypeError):
        cyclotomic_field_inverse(n, (1,))  # type: ignore[arg-type]


@pytest.mark.parametrize("alpha", [(1.5,), (True,), ("1",), [1, 2]])
def test_cyclotomic_field_inverse_rejects_invalid_coefficients(
    alpha: object,
) -> None:
    with pytest.raises(TypeError):
        cyclotomic_field_inverse(5, alpha)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("n", "alpha", "expected"),
    [
        (1, (3, 2), (Fraction(-5), Fraction(1))),
        (3, (0, 1), (Fraction(1), Fraction(1), Fraction(1))),
        (5, (0, 1), (Fraction(1),) * 5),
        (5, (-1, 0, -1, -1), (Fraction(-1), Fraction(1), Fraction(1))),
        (8, (0, 1), (Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(1))),
        (8, (0, 1, 0, -1), (Fraction(-2), Fraction(0), Fraction(1))),
        (12, (0, 2, 0, -1), (Fraction(-3), Fraction(0), Fraction(1))),
        (
            15,
            (0, 1),
            (
                Fraction(1),
                Fraction(-1),
                Fraction(0),
                Fraction(1),
                Fraction(-1),
                Fraction(1),
                Fraction(0),
                Fraction(-1),
                Fraction(1),
            ),
        ),
    ],
)
def test_cyclotomic_field_minimal_polynomial(n, alpha, expected):
    assert cyclotomic_field_minimal_polynomial(n, alpha) == expected


@pytest.mark.parametrize(
    ("n", "alpha", "expected"),
    [
        (1, (Fraction(7, 3),), (Fraction(-7, 3), Fraction(1))),
        (5, (2,), (Fraction(-2), Fraction(1))),
        (8, (Fraction(0),), (Fraction(0), Fraction(1))),
    ],
)
def test_cyclotomic_field_minimal_polynomial_of_rational_elements(n, alpha, expected):
    assert cyclotomic_field_minimal_polynomial(n, alpha) == expected


@pytest.mark.parametrize("n", [0, -1])
def test_cyclotomic_field_minimal_polynomial_rejects_invalid_index(n):
    with pytest.raises(ValueError):
        cyclotomic_field_minimal_polynomial(n, (0, 1))


@pytest.mark.parametrize("alpha", [(1.5,), (True,), [1, 2]])
def test_cyclotomic_field_minimal_polynomial_rejects_invalid_coefficients(alpha):
    with pytest.raises(TypeError):
        cyclotomic_field_minimal_polynomial(5, alpha)


@pytest.mark.parametrize(
    ("n", "alpha", "expected"),
    [
        (5, (1, 2, 3, 4), True),
        (5, (Fraction(1, 2), 2), False),
        (5, (1, 1, 1, 1, 1), True),
        (
            5,
            (
                Fraction(1, 5),
                Fraction(1, 5),
                Fraction(1, 5),
                Fraction(1, 5),
                Fraction(1, 5),
            ),
            True,
        ),
        (8, (0, 1), True),
        (8, (Fraction(1, 2), Fraction(1, 2)), False),
        (1, (Fraction(3, 2),), False),
        (5, (), True),
    ],
)
def test_cyclotomic_field_is_integer(n, alpha, expected):
    assert cyclotomic_field_is_integer(n, alpha) is expected


def test_cyclotomic_field_is_integer_rejects_invalid_inputs():
    with pytest.raises(ValueError):
        cyclotomic_field_is_integer(0, (1,))
    with pytest.raises(TypeError):
        cyclotomic_field_is_integer(5, (1.0,))
    with pytest.raises(TypeError):
        cyclotomic_field_is_integer(5, (True,))
