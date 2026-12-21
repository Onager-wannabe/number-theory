# Modular Multiplicative Inverse

## Definition

Let \(a\) be an integer and \(m\) a positive integer.

The modular multiplicative inverse of \(a\) modulo \(m\) is an integer \(x\) satisfying

\[
ax \equiv 1 \pmod m.
\]

An inverse exists if and only if

\[
\gcd(a,m)=1.
\]

The inverse is unique modulo \(m\). This implementation returns the representative in the range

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

The library implements the modular inverse using the extended Euclidean algorithm.

The implementation:

1. Validates that both arguments are integers, excluding booleans.
2. Requires a strictly positive modulus.
3. Computes the GCD and Bézout coefficients using `extended_gcd`.
4. Raises `ValueError` if the GCD is not 1.
5. Returns the normalised coefficient using `x % modulus`.

This avoids relying on Python's built-in modular inverse operation in the actual algorithm.

## API

### `mod_inverse(a, modulus)`

**Arguments:**

- `a`: The integer whose inverse is sought. Negative integers are allowed.
- `modulus`: The positive integer modulus.

**Returns:**

The modular inverse in the range \(0 \leq x < \text{modulus}\).

**Raises:**

- `TypeError`: If either argument is not an integer or is a boolean.
- `ValueError`: If the modulus is not positive or the modular inverse does not exist.

### Examples

```python
from number_theory import mod_inverse

print(mod_inverse(3, 11))   # 4
print(mod_inverse(7, 26))   # 15
print(mod_inverse(-3, 11))  # 7
print(mod_inverse(1, 1))    # 0
```

## Complexity analysis

The extended Euclidean algorithm requires \(O(\log m)\)
arithmetic operations for positive modulus \(m\).

The remaining operations use a constant number of additional arithmetic operations.

| Operation | Time complexity | Auxiliary space |
|---|---|---|
| Modular inverse | \(O(\log m)\) | \(O(1)\) |

These bounds count arithmetic operations and do not account for
the bit complexity of arbitrary-precision integer arithmetic.

## Testing

The test suite covers:

- Positive and negative input integers.
- Modulus 1.
- Inputs for which no modular inverse exists.
- Zero and negative moduli.
- Invalid argument types, including booleans.
- Large integers.
- The modular inverse identity.
- Comparison with Python's built-in modular inverse operation.

## Benchmark results

The implementation was benchmarked against Python's built-in
modular inverse operation, `pow(a, -1, modulus)`.

The benchmark uses five repetitions and reports the median
execution time per call.

Each repetition executes:
- 10,000 calls for the Small case.
- 1,000 calls for each of the remaining cases.

### Input values

| Input size | Integer | Modulus |
|---|---|---|
| Small | `17` | `43` |
| Medium | `10**50 + 3` | `10**25 + 7` |
| Large | `10**200 + 3` | `10**100 + 7` |
| Very large | `10**1000 + 3` | `10**500 + 7` |

All benchmark inputs have a greatest common divisor of 1, so their modular inverses exist.

### Results

Execution time in microseconds per call:

| Input | Our algorithm (µs) | Python `pow` (µs) | Relative performance |
|---|---:|---:|---:|
| Small | 0.7717 | 0.1818 | 4.25x slower |
| Medium | 1.8076 | 0.6016 | 3.00x slower |
| Large | 2.5352 | 0.9628 | 2.63x slower |
| Very large | 12.2409 | 5.8358 | 2.10x slower |

### Observations

- Python's built-in `pow` is faster for all tested input sizes.
- The relative performance gap decreases as the integers become larger.
- The custom implementation explicitly implements the extended
  Euclidean algorithm rather than relying on Python's built-in
  modular inverse operation.

These measurements are environment-dependent and should not be
treated as universal performance characteristics.

The benchmark can be reproduced using:

```bash
python benchmarks/benchmark_modular_inverse.py
```
