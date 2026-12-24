import pytest

from number_theory.arithmetic.pell import (
    continued_fraction_sqrt,
    pell_fundamental_solution,
    pell_solutions,
)


@pytest.mark.parametrize(
    ("d", "expected"),
    [
        (2, (1, [2])),
        (3, (1, [1, 2])),
        (5, (2, [4])),
        (6, (2, [2, 4])),
        (7, (2, [1, 1, 1, 4])),
        (13, (3, [1, 1, 1, 1, 6])),
        (23, (4, [1, 3, 1, 8])),
    ],
)
def test_continued_fraction_sqrt(d, expected):
    assert continued_fraction_sqrt(d) == expected


@pytest.mark.parametrize(
    ("d", "expected"),
    [
        (2, (3, 2)),
        (3, (2, 1)),
        (5, (9, 4)),
        (6, (5, 2)),
        (7, (8, 3)),
        (13, (649, 180)),
        (23, (24, 5)),
        (61, (1766319049, 226153980)),
    ],
)
def test_pell_fundamental_solution(d, expected):
    x, y = pell_fundamental_solution(d)

    assert (x, y) == expected
    assert x * x - d * y * y == 1
    assert x > 0
    assert y > 0


@pytest.mark.parametrize(
    ("d", "expected"),
    [
        (2, [(3, 2), (17, 12), (99, 70), (577, 408)]),
        (3, [(2, 1), (7, 4), (26, 15), (97, 56)]),
        (5, [(9, 4), (161, 72), (2889, 1292)]),
    ],
)
def test_pell_solutions(d, expected):
    solutions = pell_solutions(d, len(expected))

    assert solutions == expected

    for x, y in solutions:
        assert x * x - d * y * y == 1


def test_pell_solutions_zero_count():
    assert pell_solutions(2, 0) == []


@pytest.mark.parametrize("d", [0, -1, 1, 4, 9, 16])
def test_rejects_non_positive_or_square_d(d):
    with pytest.raises(ValueError):
        continued_fraction_sqrt(d)

    with pytest.raises(ValueError):
        pell_fundamental_solution(d)

    with pytest.raises(ValueError):
        pell_solutions(d, 1)


@pytest.mark.parametrize("d", [True, False, 2.0, "2"])
def test_rejects_non_integer_d(d):
    with pytest.raises(TypeError):
        continued_fraction_sqrt(d)

    with pytest.raises(TypeError):
        pell_fundamental_solution(d)

    with pytest.raises(TypeError):
        pell_solutions(d, 1)


@pytest.mark.parametrize("count", [-1, -5])
def test_rejects_negative_count(count):
    with pytest.raises(ValueError):
        pell_solutions(2, count)


@pytest.mark.parametrize("count", [True, 1.0, "2"])
def test_rejects_non_integer_count(count):
    with pytest.raises(TypeError):
        pell_solutions(2, count)
