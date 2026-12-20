# Modular Multiplicative Inverse

## Definition

Let \(a\) be an integer and \(m\) a positive integer.

The modular multiplicative inverse of \(a\) modulo \(m\) is an
integer \(x\) satisfying

\[
ax \equiv 1 \pmod m.
\]

An inverse exists if and only if

\[
\gcd(a,m)=1.
\]

The inverse is unique modulo \(m\). This implementation returns
the representative in the range

\[
0 \leq x < m.
\]

For modulus \(m=1\), the implementation returns 0, following the
convention that the unique residue class modulo 1 is represented
by 0.

## Mathematical foundation

Bézout's identity states that for any integers \(a\) and \(m\),
there exist integers \(x\) and \(y\) such that

\[
ax+my=\gcd(a,m).
\]

When \(\gcd(a,m)=1\), this becomes

\[
ax+my=1.
\]

Reducing modulo \(m\) gives

\[
ax \equiv 1 \pmod m.
\]

Therefore, the coefficient \(x\) returned by the extended
Euclidean algorithm is a modular inverse whenever the GCD is 1.

## Implementation

The library implements the modular inverse using the extended
Euclidean algorithm.

The implementation:

1. Validates that both arguments are integers, excluding booleans.
2. Requires a strictly positive modulus.
3. Computes the GCD and Bézout coefficients using `extended_gcd`.
4. Raises `ValueError` if the GCD is not 1.
5. Returns the normalised coefficient using `x % modulus`.

This avoids relying on Python's built-in modular inverse operation
in the actual algorithm.

## API

```python
from number_theory import mod_inverse

result = mod_inverse(3, 11)
print(result)  # 4

### Benchmark results

The following measurements were obtained in the development
environment. Times are median microseconds per call.

| Input | Our algorithm (µs) | Python `pow` (µs) | Relative performance |
|---|---:|---:|---:|
| Small | 0.7717 | 0.1818 | 4.25x slower |
| Medium | 1.8076 | 0.6016 | 3.00x slower |
| Large | 2.5352 | 0.9628 | 2.63x slower |
| Very large | 12.2409 | 5.8358 | 2.10x slower |

Python's built-in `pow` is faster for all tested input sizes.
However, the relative performance gap decreases as the integers
become larger.

These measurements are environment-dependent and should not be
treated as universal performance characteristics.
