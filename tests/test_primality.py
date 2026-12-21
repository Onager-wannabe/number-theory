import pytest

from number_theory.arithmetic.primality import is_prime


@pytest.mark.parametrize(
    "n",
    [
        2,
        3,
        5,
        7,
        11,
        13,
        17,
        19,
        23,
        29,
        97,
        101,
        997,
    ],
)
def test_is_prime_returns_true_for_primes(n):
    assert is_prime(n) is True


@pytest.mark.parametrize(
    "n",
    [
        -10,
        -3,
        -1,
        0,
        1,
        4,
        6,
        8,
        9,
        10,
        15,
        25,
        49,
        100,
        999,
    ],
)
def test_is_prime_returns_false_for_non_primes(n):
    assert is_prime(n) is False


@pytest.mark.parametrize(
    "n",
    [
        True,
        False,
        3.5,
        "7",
        None,
    ],
)
def test_is_prime_rejects_non_integer_arguments(n):
    with pytest.raises(TypeError, match="n must be an integer"):
        is_prime(n)
