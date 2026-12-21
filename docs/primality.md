# Primality Testing

## Overview

A prime number is an integer greater than one whose only positive
divisors are one and itself.

An integer greater than one that is not prime is called composite.

The numbers zero and one are neither prime nor composite. Negative
integers are not prime.

This module provides three primality-testing functions:

- `is_prime(n)` determines primality exactly.
- `is_probable_prime(n, rounds=40)` provides a probabilistic Miller-Rabin test.
- `is_probable_prime_solovay_strassen(n, rounds=40)` provides a probabilistic
  Solovay-Strassen test.

## Exact primality testing

### `is_prime(n)`

The function returns `True` if `n` is prime and `False` otherwise.

The implementation uses small-prime checks followed by one of two
algorithms:

1. For integers smaller than $$2^{64}$$, deterministic
   Miller-Rabin testing is used.
2. For integers greater than or equal to $$2^{64}$$, exact trial
   division is used.

The Miller-Rabin implementation uses a proven set of seven bases
that makes the test deterministic for all integers smaller than
$$2^{64}$$.

### Trial division

For an integer $$n > 1$$, it is sufficient to test divisors up to
the square root.

If $$n$$ is composite, it can be written as

$$
n=ab
$$

where $$1<a\leq b<n$$. Consequently,

$$
a\leq\sqrt n.
$$

Thus, every composite integer has at least one divisor not greater
than its square root.

The implementation avoids calculating the square root directly.
Instead, it uses the condition

$$
d^2\leq n
$$

for the current divisor $$d$$.

## Probabilistic primality testing

### `is_probable_prime(n, rounds=40)`

This function uses the Miller-Rabin primality test with randomly
selected bases.

Each round tests whether the input passes a strong probable-prime
test for a randomly selected base.

A composite number can pass an individual round, but the probability
of this happening is at most $$1/4$$ for an odd composite integer
under the standard Miller-Rabin assumptions.

With independent, uniformly selected bases, the probability of a
composite integer passing all rounds is at most

$$
\left(\frac{1}{4}\right)^r=4^{-r},
$$

where $$r$$ is the number of rounds.

The default is 40 rounds, giving an upper bound of

$$
4^{-40}=2^{-80}.
$$

A `False` result establishes that the input is composite. A `True`
result means that the input is probably prime, not that primality
has been proved.

The function uses Python's `secrets` module to select bases.

The `rounds` argument must be a positive integer. Boolean values are
not accepted.

## Complexity

Let $$n$$ be the input integer and $$r$$ the number of Miller-Rabin
rounds.

| Algorithm | Time complexity | Auxiliary space |
|---|---|---|
| Small-prime checks | $$O(1)$$ | $$O(1)$$ |
| Deterministic Miller-Rabin | $$O(\log n)$$ modular multiplications | $$O(1)$$ |
| Probabilistic Miller-Rabin | $$O(r\log n)$$ modular multiplications | $$O(r)$$ |
| Trial division | $$O(\sqrt n)$$ divisions | $$O(1)$$ |

The Miller-Rabin bounds count modular exponentiation in terms of
modular multiplications. The bit complexity of arbitrary-precision
arithmetic is not included.

Trial division is exact but becomes impractical for sufficiently
large integers. For such inputs, `is_probable_prime` is generally
the more practical choice.

## Input validation

All three functions require an integer argument.

Boolean values are explicitly rejected, even though Python's `bool`
is a subclass of `int`.

Invalid argument types raise `TypeError`.

The `rounds` argument of both probabilistic functions must be a
positive integer. Invalid types raise `TypeError`, while zero or
negative values raise `ValueError`.

## Examples

```python
from number_theory import is_prime, is_probable_prime

# Exact primality testing
print(is_prime(2))
# True

print(is_prime(17))
# True

print(is_prime(100))
# False

print(is_prime(1))
# False

print(is_prime(-7))
# False

# Probabilistic primality testing
print(is_probable_prime(97))
# True

print(is_probable_prime(100))
# False

# Increase the number of rounds for a lower error probability
print(is_probable_prime(2**127 - 1, rounds=64))
# True (with overwhelming probability)
```

## Choosing a function

| Requirement | Recommended function |
|---|---|
| Exact result for integers smaller than $$2^{64}$$ | `is_prime` |
| Exact result for arbitrary-size integers | `is_prime` |
| Practical testing of very large integers | `is_probable_prime` |
| A configurable probabilistic error bound | `is_probable_prime` |

Although `is_prime` is exact for arbitrary-size integers, its
trial-division fallback can take an impractical amount of time for
large inputs.

## Benchmarking

The benchmark compares the exact and probabilistic implementations
with `sympy.isprime`.

The exact benchmark uses five repetitions and reports the median
execution time per call. The probabilistic benchmark uses 40
Miller-Rabin rounds.

Run the benchmark using:

```bash
python benchmarks/benchmark_primality.py
```

### Exact primality testing

Execution time in microseconds per call:

| Input | Our algorithm | SymPy | Relative slowdown |
|---|---:|---:|---:|
| Small prime | 4.4399 | 0.9759 | 4.55x |
| Small composite | 0.4522 | 0.3467 | 1.30x |
| Medium prime | 7.4731 | 3.5155 | 2.13x |
| Medium composite | 1.8549 | 3.7899 | 0.49x |
| Large prime | 11.7949 | 3.9044 | 3.02x |
| Large composite | 0.3949 | 0.3073 | 1.29x |

The deterministic Miller-Rabin implementation is substantially faster
than the previous trial-division implementation for prime inputs.
It is also faster than SymPy for the tested medium composite input.

### Probabilistic primality testing

Execution time in microseconds per call, using 40 rounds:

| Input | Our algorithm | SymPy | Relative slowdown |
|---|---:|---:|---:|
| 127-bit prime | 1,313.9347 | 55.0128 | 23.88x |
| Large composite | 44.4534 | 18.4032 | 2.42x |

The probabilistic implementation performs 40 independently sampled
Miller-Rabin rounds. Its main purpose is to provide a straightforward
probabilistic test for large integers, rather than to outperform
SymPy's highly optimised primality-testing implementation.

### Observations

- Deterministic Miller-Rabin removes the main performance limitation
  of trial division for integers smaller than $$2^{64}$$.
- The exact implementation remains competitive for the tested inputs,
  although SymPy is faster in most cases.
- The probabilistic implementation has a configurable error bound
  determined by the number of rounds.
- More rounds increase execution time while reducing the probability
  of a composite integer being classified as probably prime.

These results are specific to the tested environment and should not
be treated as universal performance guarantees.


## Solovay–Strassen primality test

The Solovay–Strassen test is a probabilistic primality test based on
Euler's criterion and the Jacobi symbol. Like Miller–Rabin, it uses
modular arithmetic to construct compositeness witnesses, but it
compares the modular power with the Jacobi symbol.

### Mathematical background

For an odd prime $$p$$ and an integer $$a$$ coprime to $$p$$,
Euler's criterion states that

$$
a^{(p-1)/2} \equiv \left(\frac{a}{p}\right) \pmod p,
$$

where the right-hand side is the Legendre symbol.

For an odd integer $$n$$, the Jacobi symbol generalises the Legendre
symbol. If $$n$$ is composite, the corresponding congruence

$$
a^{(n-1)/2} \equiv \left(\frac{a}{n}\right) \pmod n
$$

does not necessarily hold.

A base $$a$$ for which the congruence fails is a compositeness witness.
If the congruence holds, the test has not proved that $$n$$ is prime.

### Algorithm

For an integer candidate $$n$$ and a positive round count:

1. Validate the arguments and handle small primes and even numbers.
2. Select a base $$a$$ uniformly from the integers in the interval
   $$[2,n-1]$$.
3. Calculate $$\gcd(a,n)$$. If it is greater than one, return
   `False`: a non-trivial factor has been found.
4. Calculate the Jacobi symbol $$\left(\frac{a}{n}\right)$$.
5. Calculate the modular power $$a^{(n-1)/2} \bmod n$$.
6. If the two values differ modulo $$n$$, return `False`.
7. Repeat for the requested number of rounds. If every round passes,
   return `True`.

A `False` result proves that the candidate is composite. A `True`
result means only that it is probably prime.

### Error probability

For an odd composite integer, at most half of the admissible bases
can pass a Solovay–Strassen round.

With independent, uniformly selected bases, the probability that a
composite number passes all $$k$$ rounds is therefore bounded by

$$
P(\text{false positive}) \leq 2^{-k}.
$$

The default implementation uses 40 rounds, giving the bound

$$
2^{-40} \approx 9.09 \times 10^{-13}.
$$

Increasing the number of rounds reduces the probability of a false
positive, at the cost of additional computation.

### Complexity

Each round requires a greatest common divisor, a Jacobi-symbol
calculation and modular exponentiation. The modular exponentiation
takes logarithmically many modular multiplications in the exponent.
The overall cost therefore grows with the number of rounds and the
bit length of the candidate.

### Python interface

The library exposes the test as
`is_probable_prime_solovay_strassen(n, rounds=40)`.

For example, `is_probable_prime_solovay_strassen(1009)` returns
`True`, whereas `is_probable_prime_solovay_strassen(91)` returns
`False`.

The implementation reuses the library's `gcd_euclidean` and
`jacobi_symbol` functions. It is provided as a separate algorithm;
the Miller–Rabin implementation remains the default
`is_probable_prime` test.


### Benchmark results

The separate benchmark compares Miller-Rabin and Solovay-Strassen
using 40 rounds. It also includes SymPy's `isprime` as an external
reference. The median execution times below are in microseconds
per call:

| Input | Miller-Rabin | Solovay-Strassen | SymPy |
|---|---:|---:|---:|
| 127-bit prime | 1,304.7426 | 2,111.5013 | 55.8417 |
| Large composite | 45.5892 | 34.1541 | 17.8341 |

In this run, Solovay-Strassen was slower for the prime input but
faster for the composite input. SymPy was faster in both cases.
SymPy uses its own optimised primality-testing strategy, so this is
not a direct comparison of identical algorithms.

Run this benchmark with:

```bash
python benchmarks/benchmark_solovay_strassen.py
```

The measurements depend on the execution environment and are not
universal performance guarantees.
