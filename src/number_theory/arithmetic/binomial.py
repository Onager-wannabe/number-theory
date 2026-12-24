"""Number-theoretic functions related to binomial coefficients."""

from __future__ import annotations

from number_theory.arithmetic.factorial import factorial_valuation


def binomial_valuation(n: int, k: int, p: int) -> int:
    """Return the exponent of the prime p in the binomial coefficient C(n, k).

    The result is computed using Legendre's formula, without constructing
    the binomial coefficient or any factorial.

    Args:
        n: A non-negative integer.
        k: An integer satisfying 0 <= k <= n.
        p: A prime number.

    Raises:
        TypeError: If an argument is not an integer or is a boolean.
        ValueError: If n is negative, k is outside the interval [0, n],
            or p is not prime.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")

    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k must be an integer")

    if n < 0:
        raise ValueError("n must be non-negative")

    if not 0 <= k <= n:
        raise ValueError("k must satisfy 0 <= k <= n")

    return (
        factorial_valuation(n, p)
        - factorial_valuation(k, p)
        - factorial_valuation(n - k, p)
    )
