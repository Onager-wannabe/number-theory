# Modular Exponentiation

## Overview

Modular exponentiation calculates

\[
a^e \bmod m
\]

without constructing the potentially enormous intermediate value
\(a^e\).

It is an important operation in computational number theory and
cryptography.

## Binary Exponentiation

The implementation uses binary exponentiation, also known as repeated
squaring.

The key identities are

\[
a^{2k} = (a^k)^2
\]

and

\[
a^{2k+1} = a(a^k)^2.
\]

By repeatedly squaring the base and halving the exponent, the number
of iterations is logarithmic in the exponent.

All intermediate values are reduced modulo \(m\).

### Algorithm

The algorithm maintains three variables:

- `result`: the accumulated result modulo `modulus`.
- `base`: the current power of the original base modulo `modulus`.
- `exponent`: the remaining exponent.

At each iteration:

1. If the exponent is odd, multiply the result by the current base.
2. Square the current base modulo the modulus.
3. Divide the exponent by two using a right bit shift.

The algorithm terminates when the exponent reaches zero.

## API

`modular_pow(base: int, exponent: int, modulus: int) -> int`

### Arguments

- `base`: Any integer, including negative integers.
- `exponent`: A non-negative integer.
- `modulus`: A positive integer.

Boolean values are rejected even though `bool` is a subclass of `int`.

### Returns

The result is an integer in the interval `0 <= r < m`.

For modulus 1, the result is always 0.

For exponent 0, the result is `1 % m`, including when the base is zero.

### Exceptions

- `TypeError`: An argument is not an integer or is a boolean.
- `ValueError`: The exponent is negative or the modulus is not positive.

## Examples

Import `modular_pow` from `number_theory` and call it with a base, exponent and modulus. For example, `modular_pow(2, 10, 1000)` returns `24`.

## Complexity Analysis

The exponent is halved at every iteration. For an exponent e, the algorithm performs O(log e) modular multiplication operations and uses O(1) auxiliary variables.

These bounds count arithmetic operations. With arbitrary-precision integers, the bit complexity of multiplication and remainder operations also depends on the operand sizes.

## Testing

The test suite covers:

- Positive and negative bases.
- Zero and positive exponents.
- Modulus 1.
- Invalid argument types, including booleans.
- Negative exponents and non-positive moduli.
- Very large exponents.
- Result normalisation.
- Comparison with Python built-in modular `pow`.
- Algebraic identities.

## Benchmarking

The implementation is benchmarked against Python built-in modular exponentiation, `pow(base, exponent, modulus)`.

Times are median execution times per call.

| Input | Our algorithm (µs) | Python pow (µs) | Relative slowdown |
|---|---:|---:|---:|
| Small | 0.8301 | 0.1675 | 4.95x |
| Medium | 24.1844 | 16.2098 | 1.49x |
| Large | 410.7751 | 310.8565 | 1.32x |
| Very large | 29030.6067 | 22696.2732 | 1.28x |

### Observations

- Python built-in `pow` is faster in all measured cases.
- The relative performance gap decreases as the operand sizes grow.
- For very large inputs, our implementation is approximately 1.28 times slower.
- The built-in function benefits from its low-level implementation in CPython, whereas our algorithm executes its exponentiation loop in Python.
- Results depend on the Python version and hardware.

The benchmark also verifies that both implementations return identical results for every test case.
