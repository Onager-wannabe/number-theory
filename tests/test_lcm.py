import math

import pytest

from number_theory.arithmetic.lcm import lcm


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (12, 18, 36),
        (4, 6, 12),
        (-4, 6, 12),
        (4, -6, 12),
        (-4, -6, 12),
        (1, 1, 1),
        (0, 0, 0),
        (42, 0, 0),
        (0, -7, 0),
        (1, 100, 100),
        (13, 17, 221),
    ],
)
def test_lcm(a: int, b: int, expected: int) -> None:
    assert lcm(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b"),
    [
        (12, 18),
        (-4, 6),
        (0, 15),
        (123, 456),
        (10**100, 10**50),
    ],
)
def test_lcm_matches_math(a: int, b: int) -> None:
    assert lcm(a, b) == math.lcm(a, b)


@pytest.mark.parametrize(
    ("a", "b"),
    [
        (12, 18),
        (-4, 6),
        (0, 15),
        (17, 19),
    ],
)
def test_lcm_is_divisible_by_both_arguments(a: int, b: int) -> None:
    result = lcm(a, b)

    if result != 0:
        assert result % a == 0
        assert result % b == 0


@pytest.mark.parametrize(
    ("a", "b"),
    [
        (1.5, 2),
        (2, 3.5),
        ("12", 18),
        (12, "18"),
        (None, 5),
        (5, None),
        (True, 5),
        (5, False),
    ],
)
def test_lcm_rejects_invalid_types(a: object, b: object) -> None:
    with pytest.raises(TypeError):
        lcm(a, b)  # type: ignore[arg-type]
