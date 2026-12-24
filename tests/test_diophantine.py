import pytest

from number_theory.arithmetic.diophantine import solve_linear_diophantine


@pytest.mark.parametrize(
    ("a", "b", "c", "expected"),
    [
        (15, 25, 5, (2, -1)),
        (15, 25, 7, None),
        (-15, 25, 5, (-2, -1)),
        (15, -25, 5, (2, 1)),
        (0, 7, 21, (0, 3)),
        (7, 0, 21, (3, 0)),
        (0, 0, 0, (0, 0)),
        (0, 0, 1, None),
        (0, 7, -21, (0, -3)),
        (-7, 0, -21, (3, 0)),
        (6, 9, 0, (0, 0)),
        (6, 9, 3, (-1, 1)),
    ],
)
def test_solve_linear_diophantine(a, b, c, expected):
    result = solve_linear_diophantine(a, b, c)

    assert result == expected

    if result is not None:
        x, y = result
        assert a * x + b * y == c


@pytest.mark.parametrize(
    ("a", "b", "c"),
    [
        (6, 9, 3),
        (15, 25, 5),
        (-15, 25, 5),
        (15, -25, 5),
        (7, 0, 21),
        (0, 7, 21),
    ],
)
def test_general_solution_parameterisation(a, b, c):
    solution = solve_linear_diophantine(a, b, c)
    assert solution is not None

    x0, y0 = solution
    from math import gcd

    g = gcd(a, b)

    for t in range(-10, 11):
        x = x0 + (b // g) * t
        y = y0 - (a // g) * t
        assert a * x + b * y == c


@pytest.mark.parametrize(
    ("a", "b", "c"),
    [
        (True, 1, 1),
        (1, False, 1),
        (1, 1, True),
        (1.0, 1, 1),
        (1, 1.0, 1),
        (1, 1, 1.0),
        ("1", 1, 1),
    ],
)
def test_rejects_non_integer_arguments(a, b, c):
    with pytest.raises(TypeError):
        solve_linear_diophantine(a, b, c)
