import pytest

from number_theory.arithmetic.modular_exponentiation import modular_pow


@pytest.mark.parametrize(
    ("base", "exponent", "modulus", "expected"),
    [
        (2, 10, 1000, 24),
        (3, 0, 11, 1),
        (0, 0, 7, 1),
        (0, 10, 7, 0),
        (1, 100, 13, 1),
        (2, 10, 1, 0),
        (-2, 5, 13, 7),
        (-3, 4, 11, 4),
        (7, 2, 5, 4),
        (10, 3, 7, 6),
        (123, 45, 67, 62),
    ],
)
def test_modular_pow(base, exponent, modulus, expected):
    assert modular_pow(base, exponent, modulus) == expected


@pytest.mark.parametrize(
    ("base", "exponent", "modulus"),
    [
        (2, -1, 5),
        (3, -10, 11),
        (0, -1, 7),
    ],
)
def test_modular_pow_rejects_negative_exponents(base, exponent, modulus):
    with pytest.raises(ValueError, match="non-negative"):
        modular_pow(base, exponent, modulus)


@pytest.mark.parametrize("modulus", [0, -1, -10])
def test_modular_pow_requires_positive_modulus(modulus):
    with pytest.raises(ValueError, match="must be positive"):
        modular_pow(2, 10, modulus)


@pytest.mark.parametrize(
    ("base", "exponent", "modulus"),
    [
        (2.0, 10, 7),
        ("2", 10, 7),
        (None, 10, 7),
        (True, 10, 7),
        (2, 10.0, 7),
        (2, "10", 7),
        (2, None, 7),
        (2, True, 7),
        (2, 10, 7.0),
        (2, 10, "7"),
        (2, 10, None),
        (2, 10, True),
    ],
)
def test_modular_pow_rejects_invalid_types(base, exponent, modulus):
    with pytest.raises(TypeError):
        modular_pow(base, exponent, modulus)


def test_modular_pow_large_exponent():
    base = 123456789
    exponent = 10**100
    modulus = 10**50 + 151

    result = modular_pow(base, exponent, modulus)

    assert 0 <= result < modulus


def test_modular_pow_matches_builtin_pow():
    cases = [
        (2, 10, 1000),
        (3, 0, 11),
        (0, 0, 7),
        (-2, 5, 13),
        (123, 456, 789),
        (10**100 + 3, 10**50 + 7, 10**40 + 87),
    ]

    for base, exponent, modulus in cases:
        assert modular_pow(base, exponent, modulus) == pow(base, exponent, modulus)


def test_modular_pow_result_is_normalised():
    cases = [
        (-10, 3, 7),
        (10, 20, 13),
        (-123, 456, 97),
    ]

    for base, exponent, modulus in cases:
        result = modular_pow(base, exponent, modulus)

        assert 0 <= result < modulus


def test_modular_pow_repeated_squaring_identity():
    base = 7
    exponent = 123
    modulus = 101

    left = modular_pow(base, 2 * exponent, modulus)
    right = modular_pow(
        modular_pow(base, exponent, modulus),
        2,
        modulus,
    )

    assert left == right
