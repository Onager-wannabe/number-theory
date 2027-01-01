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
v_p(n)=\max\{k\geq 0 : p^k\mid n\}.
$$

The sign of `n` does not affect the result. The function accepts positive and negative integers.

### Basic properties

For non-zero integers `a` and `b`, the p-adic valuation satisfies
$v_p(ab)=v_p(a)+v_p(b)$.

To see this, write $a=p^r u$ and $b=p^s v$, where neither `u` nor `v` is divisible by `p`. Then $ab=p^{r+s}uv$, and `uv` is not divisible by `p`. Thus the valuation of the product is exactly $r+s$.

The valuation also satisfies
$v_p(a+b)\geq\min(v_p(a),v_p(b))$,
provided `a+b` is non-zero. If the two valuations are different, equality holds.

For the proof, assume without loss of generality that $v_p(a)=r$ and $v_p(b)=s$, with $r<s$. Write $a=p^r u$ and $b=p^s v$, where neither `u` nor `v` is divisible by `p`. Then

$$
a+b=p^r\left(u+p^{s-r}v\right).
$$

The expression in parentheses is not divisible by `p`, because its first term is not divisible by `p` and its second term is. Hence $v_p(a+b)=r=\min(v_p(a),v_p(b))$.

When the valuations are equal, factoring out their common power of `p` shows that the sum is divisible by at least that power. This proves the inequality.

In the mathematical theory it is conventional to define $v_p(0)=+\infty$. With this convention the inequality also covers the case `a+b = 0`. The library API deliberately rejects zero as an input to `p_adic_valuation`, since its return value is intended to be a finite integer.

For example, $72=2^3\cdot 3^2$, so $v_2(72)=3$ and $v_3(72)=2$. Zero is not supported because every power of `p` divides zero.

## Factorial Valuation

The function `factorial_valuation(n, p)` uses Legendre's formula:

$$
v_p(n!)=\sum_{j=1}^{\infty}\left\lfloor\frac{n}{p^j}\right\rfloor.
$$

Only finitely many terms are non-zero.

### Proof of Legendre's formula

Among the integers from `1` to `n`, exactly $\lfloor n/p\rfloor$ are divisible by `p`. Each contributes at least one factor of `p` to `n!`.

Among these, exactly $\lfloor n/p^2\rfloor$ are divisible by $p^2$, and each contributes one additional factor. More generally, the multiples of $p^j$ contribute one additional factor of `p` each. Summing these contributions over all positive integers `j` gives Legendre's formula.

### Digit-sum formula

Write the base-`p` expansion of `n` as $n=a_0+a_1p+\cdots+a_mp^m$, where $0\leq a_i<p$. Define the base-`p` digit sum by $s_p(n)=a_0+a_1+\cdots+a_m$.

Using the base-`p` expansion in Legendre's formula gives

$$
\begin{aligned}
v_p(n!)
&=\sum_{j=1}^{m}\left\lfloor\frac{n}{p^j}\right\rfloor\\
&=\sum_{i=1}^{m}a_i(1+p+\cdots+p^{i-1})\\
&=\sum_{i=1}^{m}a_i\frac{p^i-1}{p-1}\\
&=\frac{n-s_p(n)}{p-1}.
\end{aligned}
$$

For example, $v_2(10!)=\lfloor10/2\rfloor+\lfloor10/4\rfloor+\lfloor10/8\rfloor=8$.

The implementation repeatedly divides `n` by `p` and accumulates the quotients. It performs $O(\log_p n)$ integer-division steps; the bit complexity also depends on the sizes of the operands.

## Binomial Coefficient Valuation

For integers satisfying $0\leq k\leq n$, the binomial coefficient is

$$
\binom{n}{k}=\frac{n!}{k!(n-k)!}.
$$

Taking p-adic valuations gives

$$
v_p\binom{n}{k}
=
v_p(n!)-v_p(k!)-v_p((n-k)!).
$$

The function `binomial_valuation(n, k, p)` evaluates this identity without constructing the factorials or the binomial coefficient.

Applying the digit-sum formula for factorial valuations gives

$$
v_p\binom{n}{k}=\frac{s_p(k)+s_p(n-k)-s_p(n)}{p-1}.
$$

This identity connects divisibility by `p` with the base-`p` representations of the three integers.

Kummer's theorem gives a useful interpretation: the valuation equals the number of carries when adding `k` and `n-k` in base `p`. Consequently, the binomial coefficient is not divisible by `p` if and only if this addition produces no carries.

### Proof of Kummer's theorem

Consider the base-`p` addition of `k` and `n-k`. Let $c_i$ denote the carry from digit position `i` to position `i+1`, with $c_{-1}=0$. Let $a_i$, $b_i$ and $d_i$ be the digits of `k`, `n-k` and `n`, respectively. The digit-by-digit addition rule is

$$
a_i+b_i+c_{i-1}=d_i+pc_i.
$$

Summing over all digit positions, including enough leading zero positions that the final carry is zero, gives

$$
s_p(k)+s_p(n-k)+\sum_i c_{i-1}
=
s_p(n)+p\sum_i c_i.
$$

Because the initial and final carries are zero, shifting the index in the first carry sum does not change the total. Thus

$$
s_p(k)+s_p(n-k)-s_p(n)
=
(p-1)\sum_i c_i.
$$

Each carry is either zero or one, so $\sum_i c_i$ counts the number of carries. Combining this identity with the digit-sum formula for the binomial valuation yields

$$
v_p\binom{n}{k}=\sum_i c_i.
$$

Thus the valuation is exactly the number of carries in the base-`p` addition of `k` and `n-k`, which proves Kummer's theorem.

For example, $\binom{10}{5}=252=2^2\cdot 3^2\cdot 7$, hence $v_2\binom{10}{5}=2$.

## Input Validation

The functions reject booleans and non-integer arguments with `TypeError`.

The following conditions raise `ValueError`:

- `p_adic_valuation`: `n` is zero or `p` is not prime.
- `factorial_valuation`: `n` is negative or `p` is not prime.
- `binomial_valuation`: `n` is negative, `k` is outside the interval $0\leq k\leq n$, or `p` is not prime.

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
