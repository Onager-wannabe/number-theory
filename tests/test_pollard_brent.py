"""Tests for Pollard-Brent factorisation."""

import pytest

from number_theory.arithmetic.factorisation import _pollard_brent


@pytest.mark.parametrize(
    "n",
    [
        1_000_003 * 1_000_033,
        10_000_019 * 10_000_079,
        100_003 * 100_000_007,
        32_416_190_071 * 32_416_187_567,
    ],
)
def test_pollard_brent_finds_non_trivial_factor(n: int) -> None:
    """The algorithm should return a non-trivial divisor."""
    factor = _pollard_brent(n)

    assert 1 < factor < n
    assert n % factor == 0


@pytest.mark.parametrize("n", [100, 105, 999])
def test_pollard_brent_handles_small_factors(n: int) -> None:
    """Even numbers and multiples of three are handled directly."""
    factor = _pollard_brent(n)

    assert 1 < factor < n
    assert n % factor == 0


def test_pollard_brent_raises_after_maximum_attempts() -> None:
    """The algorithm should stop when all attempts are exhausted."""
    with pytest.raises(ArithmeticError, match="failed to find a factor"):
        _pollard_brent(
            1_000_003 * 1_000_033,
            max_steps=1,
            max_attempts=1,
        )


@pytest.mark.parametrize(
    ("parameter", "value"),
    [
        ("n", 1.5),
        ("block_size", 1.5),
        ("max_steps", 1.5),
        ("max_attempts", 1.5),
        ("n", True),
        ("block_size", True),
        ("max_steps", True),
        ("max_attempts", True),
    ],
)
def test_pollard_brent_rejects_non_integer_parameters(
    parameter: str,
    value: object,
) -> None:
    """Non-integer parameters should raise TypeError."""
    kwargs = {parameter: value}
    n = kwargs.pop("n", 15)

    with pytest.raises(TypeError, match=f"{parameter} must be an integer"):
        _pollard_brent(n, **kwargs)


@pytest.mark.parametrize(
    ("parameter", "value"),
    [
        ("n", 1),
        ("n", 0),
        ("n", -15),
        ("block_size", 0),
        ("block_size", -1),
        ("max_steps", 0),
        ("max_steps", -1),
        ("max_attempts", 0),
        ("max_attempts", -1),
    ],
)
def test_pollard_brent_rejects_invalid_values(
    parameter: str,
    value: int,
) -> None:
    """Parameters outside their valid range should raise ValueError."""
    kwargs = {parameter: value}
    n = kwargs.pop("n", 15)

    with pytest.raises(ValueError):
        _pollard_brent(n, **kwargs)
