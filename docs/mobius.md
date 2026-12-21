# The Möbius Function

## Definition

The Möbius function \(\mu(n)\) is an arithmetic function defined for
positive integers:

\[
\mu(n) =
\begin{cases}
1 & \text{if } n = 1,\\
0 & \text{if } n \text{ is divisible by the square of a prime},\\
(-1)^k & \text{if } n \text{ is a product of } k
\text{ distinct primes}.
\end{cases}
\]

An integer is called square-free if it is not divisible by the square
of any prime.

Equivalently, if the prime factorisation of \(n\) is

\[
n = p_1^{a_1}p_2^{a_2}\cdots p_k^{a_k},
\]

then \(\mu(n)=0\) if any exponent \(a_i\) is greater than one.
Otherwise, \(\mu(n)=(-1)^k\).

## Examples

| \(n\) | Prime factorisation | \(\mu(n)\) |
|---:|---|---:|
| 1 | — | 1 |
| 2 | \(2\) | -1 |
| 6 | \(2\cdot3\) | 1 |
| 10 | \(2\cdot5\) | 1 |
| 12 | \(2^2\cdot3\) | 0 |
| 30 | \(2\cdot3\cdot5\) | -1 |
| 60 | \(2^2\cdot3\cdot5\) | 0 |
| 210 | \(2\cdot3\cdot5\cdot7\) | 1 |

## Mathematical Properties

### Multiplicativity

The Möbius function is multiplicative:

\[
\mu(ab)=\mu(a)\mu(b)
\]

whenever \(a\) and \(b\) are coprime.

### Divisor Sum Identity

For every positive integer \(n\),

\[
\sum_{d\mid n}\mu(d)=
\begin{cases}
1 & \text{if } n=1,\\
0 & \text{if } n>1.
\end{cases}
\]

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

## Algorithm

The implementation reuses the library's prime factorisation
algorithm:

1. Factorise \(n\) into its prime factors and their exponents.
2. If any exponent is greater than one, return zero.
3. Otherwise, return \((-1)^k\), where \(k\) is the number of
   distinct prime factors.

For \(n=1\), the factorisation is empty, so the result is
\((-1)^0=1\).

## Correctness

Let

\[
n = p_1^{a_1}p_2^{a_2}\cdots p_k^{a_k}
\]

be the prime factorisation of \(n\).

The factorisation algorithm identifies every distinct prime factor
and its exponent.

If any exponent is greater than one, \(n\) is divisible by the
square of a prime. The implementation therefore returns zero,
as required by the definition.

Otherwise, all exponents are one, so \(n\) is a product of exactly
\(k\) distinct primes. The implementation returns \((-1)^k\),
which is again the defining value of the Möbius function.

For \(n=1\), there are no prime factors and the implementation
returns one.

Thus, the algorithm returns \(\mu(n)\) for every positive integer
\(n\).

## Complexity

The implementation uses trial-division prime factorisation.

For an input integer \(n\):

| Resource | Complexity |
|---|---|
| Time | \(O(\sqrt{n})\) |
| Auxiliary space | \(O(\log n)\) |

The time complexity is dominated by prime factorisation. The
additional work performed by the Möbius function is linear in
the number of distinct prime factors, which is \(O(\log n)\).

## References

- Apostol, T. M., *Introduction to Analytic Number Theory*.
- Hardy, G. H. and Wright, E. M., *An Introduction to the Theory
  of Numbers*.

## Benchmark Results

The implementation was benchmarked against SymPy's `mobius` function.
Each measurement is the median of five individual runs. SymPy's cache
was cleared before each measured call.

| Input \(n\) | Our implementation (ms) | SymPy (ms) | Relative speed |
|---:|---:|---:|---:|
| 999 | 0.0019 | 0.0985 | 50.64x |
| 999983 | 0.0256 | 0.0646 | 2.52x |
| 1000036000099 | 48.3056 | 0.1939 | 0.004x |
| 1000000007 | 0.7680 | 0.0813 | 0.11x |

The results illustrate the limitations of trial division. Small inputs
are handled efficiently, but large primes and semiprimes require
substantially more work.

SymPy uses more sophisticated factorisation methods and is considerably
faster on the larger inputs. The current implementation prioritises
clarity, correctness, and reuse of the library's prime factorisation
routine rather than advanced factorisation performance.
