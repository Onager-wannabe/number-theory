"""Tests for bounded Fermat factorisation."""

import pytest

from number_theory.arithmetic.factorisation import _fermat_factorisation


@pytest.mark.parametrize(
    "n",
    [
        1_000_003 * 1_000_033,
        10_000_019 * 10_000_079,
        32_416_190_071 * 32_416_187_567,
    ],
)
def test_fermat_factorisation_finds_close_factors(n: int) -> None:
    """Close prime factors should be found within the default limit."""
    factor = _fermat_factorisation(n)

    assert factor is not None
    assert 1 < factor < n
    assert n % factor == 0


def test_fermat_factorisation_respects_iteration_limit() -> None:
    """The function should return None when the limit is insufficient."""
    n = 100_003 * 100_000_007

    assert _fermat_factorisation(n, max_iterations=10) is None


def test_fermat_factorisation_with_zero_iterations() -> None:
    """No search should be performed when the iteration limit is zero."""
    n = 1_000_003 * 1_000_033

    assert _fermat_factorisation(n, max_iterations=0) is None


def test_fermat_factorisation_even_number() -> None:
    """An even number should immediately yield the factor two."""
    assert _fermat_factorisation(100) == 2


def test_fermat_factorisation_returns_non_trivial_factor() -> None:
    """The returned factor must be non-trivial and divide the input."""
    n = 15
    factor = _fermat_factorisation(n)

    assert factor is not None
    assert 1 < factor < n
    assert n % factor == 0
