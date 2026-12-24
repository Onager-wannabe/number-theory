# Sum-of-Divisors Function

## Definition

The sum-of-divisors function, denoted by $$\sigma(n)$$, returns the
sum of all positive divisors of a positive integer $$n$$:

$$
\sigma(n)=\sum_{d\mid n}d.
$$

For example, the positive divisors of 12 are
$$1,2,3,4,6,12$$, so

$$
\sigma(12)=1+2+3+4+6+12=28.
$$

## Prime Factorisation Formula

Let the prime factorisation of $$n$$ be

$$
n=p_1^{a_1}p_2^{a_2}\cdots p_k^{a_k}.
$$

Every divisor of $$n$$ has the form

$$
d=p_1^{b_1}p_2^{b_2}\cdots p_k^{b_k},
\qquad 0\leq b_i\leq a_i.
$$

Summing over all possible exponent choices gives

$$
\sigma(n)
=
\prod_{i=1}^{k}
\left(1+p_i+p_i^2+\cdots+p_i^{a_i}\right).
$$

Using the finite geometric series formula,

$$
\boxed{
\sigma(n)=
\prod_{i=1}^{k}
\frac{p_i^{a_i+1}-1}{p_i-1}
}
$$

For $$n=1$$, the empty product is defined as 1.

## Examples

| $$n$$ | Prime factorisation | $$\sigma(n)$$ |
|---:|---|---:|
| 1 | — | 1 |
| 2 | $$2$$ | 3 |
| 4 | $$2^2$$ | 7 |
| 6 | $$2\cdot3$$ | 12 |
| 12 | $$2^2\cdot3$$ | 28 |
| 28 | $$2^2\cdot7$$ | 56 |
| 36 | $$2^2\cdot3^2$$ | 91 |
| 60 | $$2^2\cdot3\cdot5$$ | 168 |
| 100 | $$2^2\cdot5^2$$ | 217 |

## Mathematical Properties

### Multiplicativity

The sum-of-divisors function is multiplicative:

$$
\sigma(ab)=\sigma(a)\sigma(b)
$$

whenever $$a$$ and $$b$$ are coprime.

This follows from the fact that each divisor of $$ab$$ is uniquely
the product of a divisor of $$a$$ and a divisor of $$b$$ when
$$\gcd(a,b)=1$$.

### Prime Powers

For a prime power $$p^a$$,

$$
\sigma(p^a)=1+p+p^2+\cdots+p^a
=\frac{p^{a+1}-1}{p-1}.
$$

### Lower Bound

For every positive integer $$n$$,

$$
\sigma(n)\geq n,
$$

since $$n$$ itself is one of its positive divisors.

Equality holds only for $$n=1$$.

### Parity

The sum $$\sigma(n)$$ is odd if and only if $$n$$ is a square
or twice a square.

This follows from pairing each divisor $$d$$ with $$n/d$$.
Unpaired divisors occur precisely when $$d=\sqrt n$$, and the
prime factorisation formula gives the equivalent characterisation.

## API

```python
from number_theory import sigma

print(sigma(1))  # 1
print(sigma(6))  # 12
print(sigma(12))  # 28
print(sigma(28))  # 56
print(sigma(100))  # 217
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
algorithm.

For each prime power $$p^a$$ in the factorisation:

1. Calculate the geometric sum
   $$(p^{a+1}-1)/(p-1)$$.
2. Multiply this value into the running result.
3. Return the final product.

All calculations use integer arithmetic. The division is exact.

## Correctness

Let

$$
n=\prod_{i=1}^{k}p_i^{a_i}
$$

be the prime factorisation of $$n$$.

By uniqueness of prime factorisation, every positive divisor of
$$n$$ corresponds to exactly one choice of exponents
$$b_i$$ satisfying $$0\leq b_i\leq a_i$$.

Therefore, summing all divisors is equivalent to summing over
all such exponent choices:

$$
\sigma(n)=
\sum_{b_1=0}^{a_1}\cdots\sum_{b_k=0}^{a_k}
\prod_{i=1}^{k}p_i^{b_i}.
$$

By distributivity, this multiple sum factors into

$$
\sigma(n)=
\prod_{i=1}^{k}
\left(\sum_{b_i=0}^{a_i}p_i^{b_i}\right).
$$

Each factor is a finite geometric series, giving precisely the
formula implemented by the algorithm.

Thus, the algorithm returns the sum of all positive divisors
of $$n$$.

## Complexity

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

Once the factorisation is available, evaluating the geometric-series
contributions requires $$O(k)$$ arithmetic operations, where $$k$$ is
the number of distinct prime factors. The factorisation requires
$$O(\log n)$$ auxiliary space.

Thus, excluding the cost of factorisation:

| Resource | Complexity |
|---|---|
| Arithmetic operations | $$O(k)$$ |
| Auxiliary space | $$O(\log n)$$ |

## References

- Apostol, T. M., *Introduction to Analytic Number Theory*.
- Hardy, G. H. and Wright, E. M., *An Introduction to the Theory
  of Numbers*.
