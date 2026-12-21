# Sum-of-Divisors Function

## Definition

The sum-of-divisors function, denoted by \(\sigma(n)\), returns the
sum of all positive divisors of a positive integer \(n\):

\[
\sigma(n)=\sum_{d\mid n}d.
\]

For example, the positive divisors of 12 are
\(1,2,3,4,6,12\), so

\[
\sigma(12)=1+2+3+4+6+12=28.
\]

## Prime Factorisation Formula

Let the prime factorisation of \(n\) be

\[
n=p_1^{a_1}p_2^{a_2}\cdots p_k^{a_k}.
\]

Every divisor of \(n\) has the form

\[
d=p_1^{b_1}p_2^{b_2}\cdots p_k^{b_k},
\qquad 0\leq b_i\leq a_i.
\]

Summing over all possible exponent choices gives

\[
\sigma(n)
=
\prod_{i=1}^{k}
\left(1+p_i+p_i^2+\cdots+p_i^{a_i}\right).
\]

Using the finite geometric series formula,

\[
\boxed{
\sigma(n)=
\prod_{i=1}^{k}
\frac{p_i^{a_i+1}-1}{p_i-1}
}
\]

For \(n=1\), the empty product is defined as 1.

## Examples

| \(n\) | Prime factorisation | \(\sigma(n)\) |
|---:|---|---:|
| 1 | — | 1 |
| 2 | \(2\) | 3 |
| 4 | \(2^2\) | 7 |
| 6 | \(2\cdot3\) | 12 |
| 12 | \(2^2\cdot3\) | 28 |
| 28 | \(2^2\cdot7\) | 56 |
| 36 | \(2^2\cdot3^2\) | 91 |
| 60 | \(2^2\cdot3\cdot5\) | 168 |
| 100 | \(2^2\cdot5^2\) | 217 |

## Mathematical Properties

### Multiplicativity

The sum-of-divisors function is multiplicative:

\[
\sigma(ab)=\sigma(a)\sigma(b)
\]

whenever \(a\) and \(b\) are coprime.

This follows from the fact that each divisor of \(ab\) is uniquely
the product of a divisor of \(a\) and a divisor of \(b\) when
\(\gcd(a,b)=1\).

### Prime Powers

For a prime power \(p^a\),

\[
\sigma(p^a)=1+p+p^2+\cdots+p^a
=\frac{p^{a+1}-1}{p-1}.
\]

### Lower Bound

For every positive integer \(n\),

\[
\sigma(n)\geq n,
\]

since \(n\) itself is one of its positive divisors.

Equality holds only for \(n=1\).

### Parity

The sum \(\sigma(n)\) is odd if and only if \(n\) is a square
or twice a square.

This follows from pairing each divisor \(d\) with \(n/d\).
Unpaired divisors occur precisely when \(d=\sqrt n\), and the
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

## Algorithm

The implementation reuses the library's prime factorisation
algorithm.

For each prime power \(p^a\) in the factorisation:

1. Calculate the geometric sum
   \((p^{a+1}-1)/(p-1)\).
2. Multiply this value into the running result.
3. Return the final product.

All calculations use integer arithmetic. The division is exact.

## Correctness

Let

\[
n=\prod_{i=1}^{k}p_i^{a_i}
\]

be the prime factorisation of \(n\).

By uniqueness of prime factorisation, every positive divisor of
\(n\) corresponds to exactly one choice of exponents
\(b_i\) satisfying \(0\leq b_i\leq a_i\).

Therefore, summing all divisors is equivalent to summing over
all such exponent choices:

\[
\sigma(n)=
\sum_{b_1=0}^{a_1}\cdots\sum_{b_k=0}^{a_k}
\prod_{i=1}^{k}p_i^{b_i}.
\]

By distributivity, this multiple sum factors into

\[
\sigma(n)=
\prod_{i=1}^{k}
\left(\sum_{b_i=0}^{a_i}p_i^{b_i}\right).
\]

Each factor is a finite geometric series, giving precisely the
formula implemented by the algorithm.

Thus, the algorithm returns the sum of all positive divisors
of \(n\).

## Complexity

The implementation uses trial-division prime factorisation.

For an input integer \(n\):

| Resource | Complexity |
|---|---|
| Time | \(O(\sqrt n)\) |
| Auxiliary space | \(O(\log n)\) |

Prime factorisation dominates the running time. The subsequent
geometric-series calculations require only \(O(\log n)\)
arithmetic operations in the number of distinct prime factors.

## References

- Apostol, T. M., *Introduction to Analytic Number Theory*.
- Hardy, G. H. and Wright, E. M., *An Introduction to the Theory
  of Numbers*.

## Benchmark Results

The implementation was benchmarked against SymPy's `divisor_sigma`
function. Each measurement is the median of five individual runs.
SymPy's cache was cleared before each measured call.

| Input \(n\) | Our implementation (ms) | SymPy (ms) | Relative speed |
|---:|---:|---:|---:|
| 999 | 0.0018 | 0.0617 | 34.02x |
| 999983 | 0.0265 | 0.0722 | 2.72x |
| 1000036000099 | 46.1041 | 0.1367 | 0.003x |
| 1000000007 | 0.8103 | 0.0742 | 0.09x |

The results show that the implementation performs well for small
inputs. However, trial division becomes expensive for large primes
and semiprimes.

SymPy uses more advanced factorisation methods and is substantially
faster for the larger inputs. The current implementation prioritises
mathematical clarity and reuse of the library's prime factorisation
routine rather than advanced factorisation performance.
