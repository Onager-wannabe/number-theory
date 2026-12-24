# Prime-Adic Valuations

## Overview

This module provides three functions:

- `p_adic_valuation(n, p)`: Return the exponent of the prime `p` in `n`.
- `factorial_valuation(n, p)`: Return the exponent of `p` in `n!`.
- `binomial_valuation(n, k, p)`: Return the exponent of `p` in the binomial coefficient.

All three functions use exact integer arithmetic.

## Prime-Adic Valuation

For a non-zero integer `n` and a prime `p`, the p-adic valuation is

$$
v_p(n)=\max\lbracek\geq 0:p^k\mid n\rbrace.
$$

The sign of `n` does not affect the result.

For example,

$$
72=2^3\cdot 3^2,
$$

so

$$
v_2(72)=3,\qquad v_3(72)=2.
$$

The function accepts positive and negative integers. Zero is not
supported because every power of `p` divides zero.

## Factorial Valuation

The function `factorial_valuation(n, p)` uses Legendre's formula:

$$
v_p(n!)=
\sum_{j=1}^{\infty}
\left\lfloor\frac{n}{p^j}\right\rfloor.
$$

Only finitely many terms are non-zero.

For example,

$$
v_2(10!)=
\left\lfloor\frac{10}{2}\right\rfloor+
\left\lfloor\frac{10}{4}\right\rfloor+
\left\lfloor\frac{10}{8}\right\rfloor
=8.
$$

The implementation repeatedly divides `n` by `p` and accumulates
the quotients. It performs O(log_p n) integer-division steps; the bit complexity also depends on the sizes of the operands.

## Binomial Coefficient Valuation

For integers satisfying $$0\leq k\leq n$$,

$$
\binom{n}{k}=\frac{n!}{k!(n-k)!}.
$$

Taking p-adic valuations gives

$$
v_p\binom{n}{k}
=
v_p(n!)-v_p(k!)-v_p((n-k)!).
$$

The function `binomial_valuation(n, k, p)` evaluates this identity
without constructing the factorials or the binomial coefficient.

Kummer's theorem gives a useful interpretation. The valuation equals
the number of carries when adding `k` and `n-k` in base `p`.
Consequently, the binomial coefficient is not divisible by `p` if
and only if this addition produces no carries.

For example,

$$
\binom{10}{5}=252=2^2\cdot 3^2\cdot 7,
$$

hence

$$
v_2\binom{10}{5}=2.
$$

## Input Validation

The functions reject booleans and non-integer arguments with
`TypeError`.

The following conditions raise `ValueError`:

- `p_adic_valuation`: `n` is zero or `p` is not prime.
- `factorial_valuation`: `n` is negative or `p` is not prime.
- `binomial_valuation`: `n` is negative, `k` is outside the interval
  $$[0,n]$$, or `p` is not prime.

## Example

    from number_theory import (
        binomial_valuation,
        factorial_valuation,
        p_adic_valuation,
    )

    print(p_adic_valuation(72, 2))       # 3
    print(factorial_valuation(10, 2))    # 8
    print(binomial_valuation(10, 5, 2))  # 2

## Related Documentation

- [Mathematical foundations](mathematical_foundations.md)
- [Prime factorisation](factorisation.md)
