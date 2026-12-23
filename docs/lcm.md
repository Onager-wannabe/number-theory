# Least Common Multiple (LCM)

## Overview

The least common multiple (LCM) of two integers is the smallest
non-negative integer that is divisible by both arguments.

For integers $$a$$ and $$b$$:

$$
\operatorname{lcm}(a,b) =
\begin{cases}
0 & \text{if } a = 0 \text{ or } b = 0,\\
\frac{|a \cdot b|}{\gcd(a,b)} & \text{otherwise}.
\end{cases}
$$

The implementation uses the equivalent expression

$$
\operatorname{lcm}(a,b)
=
\left|\frac{a}{\gcd(a,b)} \cdot b\right|
$$

to reduce the size of intermediate results.

## Implementation

### `lcm(a, b)`

Calculates the least common multiple using the Euclidean GCD implementation.

**Arguments:**

- `a`: First integer.
- `b`: Second integer.

**Returns:**

The non-negative least common multiple. Returns 0 if either argument is zero.

**Raises:**

- `TypeError`: If either argument is not an integer or is a boolean.

### Examples

```python
from number_theory import lcm

print(lcm(12, 18))  # 36
print(lcm(-4, 6))  # 12
print(lcm(21, 14))  # 42
print(lcm(42, 0))  # 0
print(lcm(0, 0))  # 0
```

## Mathematical properties

For all integers $$a$$ and $$b$$:

1. $$\operatorname{lcm}(a,b) \geq 0$$.
2. $$\operatorname{lcm}(a,b) = \operatorname{lcm}(b,a)$$.
3. If $$a$$ is non-zero, then $$a$$ divides
   $$\operatorname{lcm}(a,b)$$. Similarly, if $$b$$ is non-zero,
   then $$b$$ divides $$\operatorname{lcm}(a,b)$$.
4. $$\operatorname{lcm}(a,0)=0$$.
5. $$\operatorname{lcm}(a,b)\cdot\gcd(a,b)=|a\cdot b|$$.

## Complexity analysis

Let $$n=\min(|a|,|b|)$$.

When both arguments are non-zero, the Euclidean GCD algorithm
requires $$O(\log n)$$ arithmetic operations. The LCM calculation
itself uses a constant number of additional arithmetic operations.

| Operation | Time complexity | Auxiliary space |
|---|---|---|
| LCM | $$O(\log n)$$ | $$O(1)$$ |

When either argument is zero, the function returns immediately in constant time.

This conventional analysis counts arithmetic operations and does
not account for the bit complexity of arbitrary-precision integers.

## Input validation

The function accepts Python integers, including arbitrarily large integers.

Boolean values are explicitly rejected, even though `bool` is a
subclass of `int` in Python.

Invalid argument types raise `TypeError`.

## Testing

The implementation is tested against Python's `math.lcm` and checked
for divisibility, signed inputs, zero values, large integers and
invalid argument types.
