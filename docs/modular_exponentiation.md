# Modular Exponentiation

## Overview

Modular exponentiation calculates

$$
a^e \bmod m
$$

without constructing the potentially enormous intermediate value $$a^e$$.

It is an important operation in computational number theory and cryptography.

## Binary Exponentiation

The implementation uses binary exponentiation, also known as repeated squaring.

The key identities are

$$
a^{2k} = (a^k)^2
$$

and

$$
a^{2k+1} = a(a^k)^2.
$$

By repeatedly squaring the base and halving the exponent, the
number of iterations is logarithmic in the exponent.

All intermediate values are reduced modulo $$m$$.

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

The result is an integer in the interval $$0 \leq r < m$$.

For modulus 1, the result is always 0.

For exponent 0, the result is `1 % m`, including when the base
is zero. Consequently, `modular_pow(0, 0, 7)` returns 1.

### Exceptions

- `TypeError`: An argument is not an integer or is a boolean.
- `ValueError`: The exponent is negative or the modulus is not positive.

## Examples

```python
from number_theory import modular_pow

print(modular_pow(2, 10, 1000))  # 24
print(modular_pow(3, 0, 11))  # 1
print(modular_pow(0, 0, 7))  # 1
print(modular_pow(-2, 5, 13))  # 7
print(modular_pow(2, 10, 1))  # 0
```

## Complexity Analysis

For a positive exponent $$e$$, the algorithm performs
$$O(\log e)$$ modular multiplication operations because the
exponent is halved at every iteration.

For exponent zero, the function returns after constant-time
initialisation and validation.

The algorithm uses $$O(1)$$ auxiliary variables.

These bounds count arithmetic operations. With arbitrary-precision
integers, the bit complexity of multiplication and remainder
operations also depends on the operand sizes.

## Testing

The test suite covers:

- Positive and negative bases.
- Zero and positive exponents.
- The special case $$0^0 \bmod m$$, as defined by the implementation.
- Modulus 1.
- Invalid argument types, including booleans.
- Negative exponents and non-positive moduli.
- Very large exponents.
- Result normalisation.
- Comparison with Python's built-in modular `pow`.
- Algebraic identities.
