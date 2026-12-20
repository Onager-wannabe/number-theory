import math

import pytest

from number_theory import mod_inverse


@pytest.mark.parametrize(
    ("a", "modulus", "expected"),
    [
        (3, 11, 4),
        (7, 26, 15),
        (-3, 11, 7),
        (10, 17, 12),
        (1, 1, 0),
        (0, 1, 0),
        (1, 7, 1),
        (6, 7, 6),
        (17, 43, 38),
    ],
)
def test_mod_inverse(a, modulus, expected):
    assert mod_inverse(a, modulus) == expected


@pytest.mark.parametrize(
    ("a", "modulus"),
    [
        (2, 4),
        (6, 9),
        (0, 5),
        (12, 18),
        (100, 250),
    ],
)
def test_mod_inverse_does_not_exist(a, modulus):
    with pytest.raises(ValueError, match="does not exist"):
        mod_inverse(a, modulus)


@pytest.mark.parametrize("modulus", [0, -1, -10])
def test_mod_inverse_requires_positive_modulus(modulus):
    with pytest.raises(ValueError, match="must be positive"):
        mod_inverse(3, modulus)


@pytest.mark.parametrize(
    ("a", "modulus"),
    [
        (3.0, 11),
        ("3", 11),
        (None, 11),
        (True, 11),
        (3, 11.0),
        (3, "11"),
        (3, None),
        (3, True),
    ],
)
def test_mod_inverse_rejects_invalid_types(a, modulus):
    with pytest.raises(TypeError):
        mod_inverse(a, modulus)


def test_mod_inverse_large_integers():
    a = 10**100 + 3
    modulus = 10**80 + 7

    assert math.gcd(a, modulus) == 1

    result = mod_inverse(a, modulus)

    assert 0 <= result < modulus
    assert (a * result) % modulus == 1


@pytest.mark.parametrize(
    ("a", "modulus"),
    [
        (3, 11),
        (7, 26),
        (-3, 11),
        (10, 17),
        (17, 43),
    ],
)
def test_mod_inverse_identity(a, modulus):
    result = mod_inverse(a, modulus)

    assert (a * result) % modulus == 1
    assert 0 <= result < modulus


def test_mod_inverse_matches_builtin_pow():
    cases = [
        (3, 11),
        (7, 26),
        (-3, 11),
        (10, 17),
        (17, 43),
    ]

    for a, modulus in cases:
        assert mod_inverse(a, modulus) == pow(a, -1, modulus)
