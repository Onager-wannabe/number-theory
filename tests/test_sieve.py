import pytest

from number_theory.arithmetic.sieve import sieve_of_eratosthenes


@pytest.mark.parametrize(
    ("limit", "expected"),
    [
        (2, [2]),
        (3, [2, 3]),
        (10, [2, 3, 5, 7]),
        (30, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]),
        (49, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]),
    ],
)
def test_sieve_of_eratosthenes_returns_primes(limit, expected):
    assert sieve_of_eratosthenes(limit) == expected


@pytest.mark.parametrize("limit", [-10, -1, 0, 1])
def test_sieve_of_eratosthenes_returns_empty_list_below_two(limit):
    assert sieve_of_eratosthenes(limit) == []


@pytest.mark.parametrize("limit", [True, False, 3.5, "10", None])
def test_sieve_of_eratosthenes_rejects_non_integer_arguments(limit):
    with pytest.raises(TypeError, match="limit must be an integer"):
        sieve_of_eratosthenes(limit)
