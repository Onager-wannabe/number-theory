# Euler's Totient Function

## Overview

Euler's totient function, denoted by $$\varphi(n)$$, counts the
positive integers up to $$n$$ that are relatively prime to $$n$$.

It is defined for positive integers:

$$
\varphi(n)
=
\left|\{k\in\mathbb{Z}:1\leq k\leq n,\ \gcd(k,n)=1\}\right|.
$$

For example, the positive integers not exceeding 12 that are
relatively prime to 12 are 1, 5, 7 and 11. Therefore,

$$
\varphi(12)=4.
$$

## Mathematical Properties

For a prime number $$p$$,

$$
\varphi(p)=p-1.
$$

For a prime power $$p^k$$,

$$
\varphi(p^k)=p^k-p^{k-1}
=p^k\left(1-\frac{1}{p}\right).
$$

More generally, if the distinct prime divisors of $$n$$ are
$$p_1,p_2,\ldots,p_r$$, then

$$
\boxed{
\varphi(n)
=
n\prod_{i=1}^{r}\left(1-\frac{1}{p_i}\right)
}
$$

This formula follows from the inclusion-exclusion principle.

Euler's totient function is multiplicative for coprime
positive integers:

$$
\gcd(a,b)=1
\quad\Longrightarrow\quad
\varphi(ab)=\varphi(a)\varphi(b).
$$

## API

```python
from number_theory import euler_totient

print(euler_totient(12))  # 4
print(euler_totient(360))  # 96
print(euler_totient(997))  # 996
```

### Input and output

- `n`: A positive integer.
- Returns: The number of positive integers not exceeding `n`
  that are relatively prime to `n`.

The function raises:

- `TypeError` if `n` is not an integer or is a boolean.
- `ValueError` if `n` is not positive.
- `ArithmeticError` if the underlying factorisation algorithm cannot
  find a factor within its configured attempt limit.

By convention, $$\varphi(1)=1$$.

## Algorithm

The implementation reuses the library's prime factorisation
algorithm.

Given the distinct prime divisors of $$n$$, it evaluates

$$
\varphi(n)
=
n\prod_{p\mid n}\left(1-\frac{1}{p}\right)
$$

using integer arithmetic. Each factor is applied as

$$
result \leftarrow result-\frac{result}{p}.
$$

Since each prime divisor divides the current result at that
stage, integer division gives the exact result.

## Correctness

Let the distinct prime divisors of $$n$$ be
$$p_1,\ldots,p_r$$.

An integer is relatively prime to $$n$$ precisely when it is
not divisible by any of these primes.

By the inclusion-exclusion principle, the number of integers
from 1 to $$n$$ not divisible by any $$p_i$$ is

$$
n\prod_{i=1}^{r}\left(1-\frac{1}{p_i}\right).
$$

The prime factorisation routine returns every distinct prime
divisor exactly once as a dictionary key. The implementation
applies the corresponding factor for each key. Consequently,
the returned value is exactly $$\varphi(n)$$.

For $$n=1$$, there are no prime divisors. The empty product is
1, so the algorithm correctly returns $$\varphi(1)=1$$.

## Complexity

Let $$n$$ be the input integer.

The implementation first computes the prime factorisation using
the library's hybrid algorithm. For inputs up to $$10^9$$, this
uses trial division, with a worst-case time complexity of
$$O(\sqrt{n})$$ under the usual unit-cost arithmetic model.

For larger inputs, factorisation combines small-prime trial
division, bounded Fermat factorisation and Pollard–Brent factor
search. Primality classification is deterministic, including
for candidates at least $$2^{64}$$. For such candidates, a 40-round
Miller–Rabin filter is applied before the exact primality test.
The filter affects practical performance but does not weaken the
exactness of the result.

Classifying a large prime can therefore be prohibitively expensive,
and the hybrid strategy has no single useful worst-case time bound
expressed solely in terms of $$n$$.

After factorisation, the totient calculation visits each distinct
prime factor once. This additional work is linear in the number
of distinct prime factors.

The factorisation result requires at most $$O(\log n)$$ auxiliary
space, excluding storage used internally by the factorisation
algorithms. The bit complexity of arithmetic operations is not
included in the unit-cost analysis.
