# The Möbius Function

## Definition

The Möbius function $$\mu(n)$$ is an arithmetic function defined for
positive integers:

$$
\mu(n) =
\begin{cases}
1 & \text{if } n = 1,\\
0 & \text{if } n \text{ is divisible by the square of a prime},\\
(-1)^k & \text{if } n \text{ is a product of } k
\text{ distinct primes}.
\end{cases}
$$

An integer is called square-free if it is not divisible by the square
of any prime.

Equivalently, if the prime factorisation of $$n$$ is

$$
n = p_1^{a_1}p_2^{a_2}\cdots p_k^{a_k},
$$

then $$\mu(n)=0$$ if any exponent $$a_i$$ is greater than one.
Otherwise, $$\mu(n)=(-1)^k$$.

## Examples

| $$n$$ | Prime factorisation | $$\mu(n)$$ |
|---:|---|---:|
| 1 | — | 1 |
| 2 | $$2$$ | -1 |
| 6 | $$2\cdot3$$ | 1 |
| 10 | $$2\cdot5$$ | 1 |
| 12 | $$2^2\cdot3$$ | 0 |
| 30 | $$2\cdot3\cdot5$$ | -1 |
| 60 | $$2^2\cdot3\cdot5$$ | 0 |
| 210 | $$2\cdot3\cdot5\cdot7$$ | 1 |

## Mathematical Properties

### Multiplicativity

The Möbius function is multiplicative:

$$
\mu(ab)=\mu(a)\mu(b)
$$

whenever $$a$$ and $$b$$ are coprime.

### Divisor Sum Identity

For every positive integer $$n$$,

$$
\sum_{d\mid n}\mu(d)=
\begin{cases}
1 & \text{if } n=1,\\
0 & \text{if } n>1.
\end{cases}
$$

This identity is fundamental to Möbius inversion.

## API

```python
from number_theory import mobius

print(mobius(1))  # 1
print(mobius(6))  # 1
print(mobius(12))  # 0
print(mobius(30))  # -1
```

### Input Requirements

- The input must be a positive integer.
- The value `1` is valid and returns `1`.
- Zero and negative integers raise `ValueError`.
- Booleans and non-integer values raise `TypeError`.
- `ArithmeticError` may be raised if the underlying factorisation
  algorithm cannot find a factor within its configured attempt limit.

## Algorithm

The implementation reuses the library's prime factorisation
algorithm:

1. Factorise $$n$$ into its prime factors and their exponents.
2. If any exponent is greater than one, return zero.
3. Otherwise, return $$(-1)^k$$, where $$k$$ is the number of
   distinct prime factors.

For $$n=1$$, the factorisation is empty, so the result is
$$(-1)^0=1$$.

## Correctness

Let

$$
n = p_1^{a_1}p_2^{a_2}\cdots p_k^{a_k}
$$

be the prime factorisation of $$n$$.

The factorisation algorithm identifies every distinct prime factor
and its exponent.

If any exponent is greater than one, $$n$$ is divisible by the
square of a prime. The implementation therefore returns zero,
as required by the definition.

Otherwise, all exponents are one, so $$n$$ is a product of exactly
$$k$$ distinct primes. The implementation returns $$(-1)^k$$,
which is again the defining value of the Möbius function.

For $$n=1$$, there are no prime factors and the implementation
returns one.

Thus, the algorithm returns $$\mu(n)$$ for every positive integer
$$n$$.

## Complexity

The implementation reuses the library's hybrid prime factorisation
algorithm. Its strategy depends on the input size and the factors
encountered.

For inputs up to $$10^9$$, factorisation uses trial division, with
a worst-case time complexity of $$O(\sqrt{n})$$ under the usual
unit-cost arithmetic model.

For larger inputs, the algorithm combines small-prime trial
division, bounded Fermat factorisation and Pollard–Brent factor
search. Primality classification is deterministic, including
for candidates at least $$2^{64}$$. For such candidates, a 40-round
Miller–Rabin filter is applied before the exact primality test.
The filter affects practical performance but does not weaken the
exactness of the result.

In particular, classifying a large prime can be prohibitively
expensive. The hybrid strategy therefore has no single useful
worst-case time bound expressed solely in terms of $$n$$.

The Möbius calculation itself visits the distinct prime factors
once and performs work linear in their number.

The factorisation result requires at most $$O(\log n)$$ auxiliary
space, excluding the storage used internally by the factorisation
algorithms.

## References

- Apostol, T. M., *Introduction to Analytic Number Theory*.
- Hardy, G. H. and Wright, E. M., *An Introduction to the Theory
  of Numbers*.
