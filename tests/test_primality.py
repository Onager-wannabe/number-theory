import pytest

from number_theory.arithmetic.primality import is_prime, is_probable_prime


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


@pytest.mark.parametrize(
    "n",
    [
        561,
        1105,
        1729,
        2465,
        2821,
        6601,
        41041,
        825265,
    ],
)
def test_is_prime_rejects_carmichael_numbers(n):
    assert is_prime(n) is False


@pytest.mark.parametrize(
    "n",
    [
        2047,
        1373653,
        25326001,
        3215031751,
        341550071728321,
        3825123056546413051,
    ],
)
def test_is_prime_rejects_strong_pseudoprimes(n):
    assert is_prime(n) is False


@pytest.mark.parametrize(
    "n",
    [
        18446744073709551557,
    ],
)
def test_is_prime_accepts_large_64_bit_primes(n):
    assert is_prime(n) is True


@pytest.mark.parametrize(
    "n",
    [
        18446744073709551615,
        18446744073709551614,
    ],
)
def test_is_prime_rejects_large_64_bit_composites(n):
    assert is_prime(n) is False


@pytest.mark.parametrize(
    "n",
    [
        2,
        3,
        5,
        7,
        97,
        999983,
        170141183460469231731687303715884105727,
    ],
)
def test_is_probable_prime_accepts_primes(n):
    assert is_probable_prime(n) is True


@pytest.mark.parametrize(
    "n",
    [
        0,
        1,
        4,
        561,
        1105,
        1729,
        3215031751,
        18446744073709551615,
        340282366920938463463374607431768211455,
    ],
)
def test_is_probable_prime_rejects_composites(n):
    assert is_probable_prime(n) is False


@pytest.mark.parametrize("rounds", [0, -1])
def test_is_probable_prime_rejects_non_positive_rounds(rounds):
    with pytest.raises(ValueError, match="rounds must be a positive integer"):
        is_probable_prime(101, rounds)


@pytest.mark.parametrize("rounds", [True, False, 1.5, "10", None])
def test_is_probable_prime_rejects_invalid_rounds(rounds):
    with pytest.raises(TypeError, match="rounds must be an integer"):
        is_probable_prime(101, rounds)


@pytest.mark.parametrize("n", [True, False, 3.5, "7", None])
def test_is_probable_prime_rejects_non_integer_arguments(n):
    with pytest.raises(TypeError, match="n must be an integer"):
        is_probable_prime(n)


def test_is_probable_prime_accepts_custom_round_count():
    assert is_probable_prime(1009, rounds=1) is True
    assert is_probable_prime(1009, rounds=64) is True
