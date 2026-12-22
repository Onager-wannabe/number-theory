"""Tests for the Chinese Remainder Theorem algorithms."""

import pytest

from number_theory.arithmetic.chinese_remainder import (
    chinese_remainder_theorem,
)


@pytest.mark.parametrize(
    ("remainders", "moduli", "expected"),
    [
        ([2, 3], [3, 5], (8, 15)),
        ([2, 5], [6, 9], (14, 18)),
        ([1, 3], [4, 6], (9, 12)),
        ([0, 0], [3, 5], (0, 15)),
        ([1, 2, 3], [2, 3, 5], (23, 30)),
        ([2, 2], [4, 4], (2, 4)),
        ([-1, 3], [5, 7], (24, 35)),
        ([1], [7], (1, 7)),
        ([0, 0], [1, 1], (0, 1)),
        ([5, 5], [1, 5], (0, 5)),
    ],
)
def test_chinese_remainder_theorem(remainders, moduli, expected):
    assert chinese_remainder_theorem(remainders, moduli) == expected


@pytest.mark.parametrize(
    ("remainders", "moduli"),
    [
        ([1, 2], [4, 6]),
        ([0, 1], [2, 4]),
        ([1, 2, 3], [3, 6, 9]),
        ([1, 2], [5, 5]),
    ],
)
def test_inconsistent_system_raises_value_error(remainders, moduli):
    with pytest.raises(ValueError, match="no solution"):
        chinese_remainder_theorem(remainders, moduli)


@pytest.mark.parametrize(
    ("remainders", "moduli"),
    [
        ([], []),
        ([1], []),
        ([], [2]),
    ],
)
def test_empty_sequences_raise_value_error(remainders, moduli):
    with pytest.raises(ValueError, match="must not be empty"):
        chinese_remainder_theorem(remainders, moduli)


def test_different_sequence_lengths_raise_value_error():
    with pytest.raises(ValueError, match="same length"):
        chinese_remainder_theorem([1, 2], [3])


@pytest.mark.parametrize(
    ("remainders", "moduli"),
    [
        ([1, True], [3, 5]),
        ([1, 2.0], [3, 5]),
        ([1, "2"], [3, 5]),
        ([1, 2], [3, True]),
        ([1, 2], [3, 5.0]),
        ([1, 2], [3, "5"]),
    ],
)
def test_non_integer_values_raise_type_error(remainders, moduli):
    with pytest.raises(TypeError):
        chinese_remainder_theorem(remainders, moduli)


@pytest.mark.parametrize("moduli", [[3, 0], [3, -5]])
def test_non_positive_moduli_raise_value_error(moduli):
    with pytest.raises(ValueError, match="positive"):
        chinese_remainder_theorem([1, 2], moduli)


@pytest.mark.parametrize(
    ("remainders", "moduli"),
    [
        ("12", [3, 5]),
        ([1, 2], "35"),
        (None, [3, 5]),
        ([1, 2], None),
    ],
)
def test_invalid_sequence_arguments_raise_type_error(remainders, moduli):
    with pytest.raises(TypeError):
        chinese_remainder_theorem(remainders, moduli)


def test_large_integers():
    moduli = [1000000007, 1000000009, 1000000033]
    remainders = [123456789, 987654321, 456789012]

    solution, combined_modulus = chinese_remainder_theorem(remainders, moduli)

    assert 0 <= solution < combined_modulus
    assert combined_modulus == 1000000007 * 1000000009 * 1000000033

    for remainder, modulus in zip(remainders, moduli, strict=True):
        assert solution % modulus == remainder


def test_solution_satisfies_all_congruences():
    remainders = [2, 5, 8, 11]
    moduli = [6, 9, 12, 15]

    solution, combined_modulus = chinese_remainder_theorem(remainders, moduli)

    assert combined_modulus == 180
    for remainder, modulus in zip(remainders, moduli, strict=True):
        assert solution % modulus == remainder
