# Divisor-counting function

## Definition

The divisor-counting function, denoted by $$\tau(n)$$, counts the positive
divisors of a positive integer $$n$$:

$$
\tau(n)=\sum_{d\mid n}1.
$$

For example, the positive divisors of 12 are

$$
1,2,3,4,6,12,
$$

so $$\tau(12)=6$$.

## Formula from prime factorisation

Let the prime factorisation of $$n$$ be

$$
n=p_1^{a_1}p_2^{a_2}\cdots p_k^{a_k},
$$

where the $$p_i$$ are distinct primes and each $$a_i$$ is positive.

Every positive divisor $$d$$ of $$n$$ has a unique representation

$$
d=p_1^{b_1}p_2^{b_2}\cdots p_k^{b_k},
$$

where

$$
0\leq b_i\leq a_i.
$$

There are $$a_i+1$$ independent choices for each exponent $$b_i$$.
Consequently,

$$
\boxed{\tau(n)=\prod_{i=1}^{k}(a_i+1)}.
$$

For $$n=1$$, the empty product is 1, so $$\tau(1)=1$$.

### Example

Consider

$$
360=2^3\cdot3^2\cdot5.
$$

Then

$$
\tau(360)=(3+1)(2+1)(1+1)=24.
$$

## Properties

### Prime powers

For a prime $$p$$ and a non-negative integer $$a$$,

$$
\tau(p^a)=a+1.
$$

### Multiplicativity

If $$a$$ and $$b$$ are coprime positive integers, then

$$
\tau(ab)=\tau(a)\tau(b).
$$

This follows because the prime factorisations of coprime integers contain
disjoint sets of primes.

The function is multiplicative, but it is not completely multiplicative.
For example,

$$
\tau(4)=3\neq\tau(2)\tau(2)=4.
$$

### Bounds

For every positive integer $$n$$,

$$
1\leq\tau(n)\leq n.
$$

Equality on the left holds precisely when $$n=1$$, while equality on the
right holds precisely when $$n$$ is prime.

## API

```python
from number_theory import tau

print(tau(12))  # 6
print(tau(360))  # 24
print(tau(997))  # 2
```

The function is also available from `number_theory.arithmetic`.

### Input validation

- `n` must be a positive integer.
- `n = 1` returns 1.
- Zero and negative integers raise `ValueError`.
- Booleans and non-integer values raise `TypeError`.
- `ArithmeticError` may be raised if the underlying factorisation
  algorithm cannot find a factor within its configured attempt limit.

## Algorithm

The implementation reuses `prime_factorisation(n)` and multiplies
one more than each prime exponent:

```python
factors = prime_factorisation(n)

result = 1
for exponent in factors.values():
    result *= exponent + 1

return result
```

All calculations use exact integer arithmetic.

## Correctness

By unique prime factorisation, every positive divisor of $$n$$ is determined
by independently choosing an exponent $$b_i$$ between 0 and $$a_i$$ for
each prime $$p_i$$.

There are exactly $$a_i+1$$ choices for each exponent. The multiplication
principle therefore gives

$$
\tau(n)=\prod_{i=1}^{k}(a_i+1).
$$

The implementation computes precisely this product, and hence returns
the number of positive divisors of $$n$$.

## Complexity analysis

The implementation computes the prime factorisation using the
library's hybrid factorisation algorithm, combining trial division,
bounded Fermat factorisation, and Pollard-Brent. Primality
classification is deterministic, including for candidates at least
$$2^{64}$$. For such candidates, a 40-round Miller-Rabin filter is
applied before the exact primality test. The filter affects practical
performance but does not weaken the exactness of the result.

Its practical running time depends on the input and the factorisation
strategy; a single worst-case bound in terms of $$n$$ would not
accurately describe the current implementation.

Once the factorisation is available, multiplying the exponent terms
takes $$O(k)$$ arithmetic operations, where $$k$$ is the number of
distinct prime factors. The factorisation requires $$O(\log n)$$
auxiliary space.

Thus, excluding the cost of factorisation:

- **Arithmetic operations:** $$O(k)$$.
- **Auxiliary space:** $$O(\log n)$$.

## References

- Hardy, G. H. and Wright, E. M., *An Introduction to the Theory of Numbers*.
- Apostol, T. M., *Introduction to Analytic Number Theory*.
