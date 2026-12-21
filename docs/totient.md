# Euler's Totient Function

## Overview

Euler's totient function, denoted by \(\varphi(n)\), counts the
positive integers up to \(n\) that are relatively prime to \(n\).

It is defined for positive integers:

\[
\varphi(n)
=
\left|\{k\in\mathbb{Z}:1\leq k\leq n,\ \gcd(k,n)=1\}\right|.
\]

For example, the positive integers not exceeding 12 that are
relatively prime to 12 are 1, 5, 7 and 11. Therefore,

\[
\varphi(12)=4.
\]

## Mathematical Properties

For a prime number \(p\),

\[
\varphi(p)=p-1.
\]

For a prime power \(p^k\),

\[
\varphi(p^k)=p^k-p^{k-1}
=p^k\left(1-\frac{1}{p}\right).
\]

More generally, if the distinct prime divisors of \(n\) are
\(p_1,p_2,\ldots,p_r\), then

\[
\boxed{
\varphi(n)
=
n\prod_{i=1}^{r}\left(1-\frac{1}{p_i}\right)
}
\]

This formula follows from the inclusion-exclusion principle.

Euler's totient function is multiplicative for coprime
positive integers:

\[
\gcd(a,b)=1
\quad\Longrightarrow\quad
\varphi(ab)=\varphi(a)\varphi(b).
\]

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

By convention, \(\varphi(1)=1\).

## Algorithm

The implementation reuses the library's prime factorisation
algorithm.

Given the distinct prime divisors of \(n\), it evaluates

\[
\varphi(n)
=
n\prod_{p\mid n}\left(1-\frac{1}{p}\right)
\]

using integer arithmetic. Each factor is applied as

\[
result \leftarrow result-\frac{result}{p}.
\]

Since each prime divisor divides the current result at that
stage, integer division gives the exact result.

## Correctness

Let the distinct prime divisors of \(n\) be
\(p_1,\ldots,p_r\).

An integer is relatively prime to \(n\) precisely when it is
not divisible by any of these primes.

By the inclusion-exclusion principle, the number of integers
from 1 to \(n\) not divisible by any \(p_i\) is

\[
n\prod_{i=1}^{r}\left(1-\frac{1}{p_i}\right).
\]

The prime factorisation routine returns every distinct prime
divisor exactly once as a dictionary key. The implementation
applies the corresponding factor for each key. Consequently,
the returned value is exactly \(\varphi(n)\).

For \(n=1\), there are no prime divisors. The empty product is
1, so the algorithm correctly returns \(\varphi(1)=1\).

## Complexity

Let \(n\) be the input integer.

The implementation first computes the prime factorisation
using trial division. In the worst case, this requires
\(O(\sqrt{n})\) trial divisions.

The subsequent totient calculation visits each distinct prime
factor once and performs constant-time arithmetic operations
under the usual unit-cost arithmetic model.

Therefore:

- **Time complexity:** \(O(\sqrt{n})\), dominated by trial division.
- **Auxiliary space:** \(O(\log n)\) for the factorisation result.

The bit complexity of arithmetic operations is not included
in this unit-cost analysis.

## Benchmark

The implementation was benchmarked against SymPy's `totient`
function. Each measurement is the median of five runs. SymPy's
cache was cleared before each measured call.

| Input | Our algorithm (ms) | SymPy (ms) | Our speedup |
|---:|---:|---:|---:|
| 999 | 0.004 | 0.132 | 37.557x |
| 999,983 | 0.056 | 0.152 | 2.737x |
| 1,000,036,000,099 | 119.219 | 0.309 | 0.003x |
| 1,000,000,007 | 2.273 | 0.307 | 0.135x |
| 1,000,002,936,999,811 | 112.931 | 0.395 | 0.004x |

The implementation performs well on small inputs, but trial
division becomes expensive for large primes and semiprimes.
SymPy uses more sophisticated factorisation methods and is
substantially faster on these inputs.

The SymPy measurements include cache-clearing overhead, so
the comparison is conservative in SymPy's favour only in the
sense that this overhead increases its measured execution time.

Results depend on the machine and software environment.
