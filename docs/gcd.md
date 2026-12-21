# Greatest Common Divisor (GCD)

## Overview

The greatest common divisor of two integers \(a\) and \(b\), denoted by
\(\gcd(a,b)\), is the largest positive integer that divides both numbers,
provided that at least one of the arguments is non-zero.

By convention:

\[
\gcd(a,0)=|a|
\]

and

\[
\gcd(0,0)=0.
\]

## Implemented algorithms

### 1. Euclidean algorithm

The iterative implementation uses the identity

\[
\gcd(a,b)=\gcd(b,a\bmod b).
\]

The algorithm repeatedly replaces the pair \((a,b)\) with
\((b,a\bmod b)\) until the second argument becomes zero.

Function:

`gcd_euclidean(a, b)`

### 2. Recursive Euclidean algorithm

A recursive implementation of the same mathematical recurrence.

Function:

`gcd_recursive(a, b)`

### 3. Extended Euclidean algorithm

The extended algorithm computes integers \(x\) and \(y\) satisfying Bézout's identity:

\[
ax+by=\gcd(a,b).
\]

Function:

`extended_gcd(a, b)`

Returns:

`(g, x, y)`

where \(g\) is the non-negative GCD.

For the input `(0, 0)`, the implementation returns `(0, 0, 0)`.

## Complexity

Let \(n=\min(|a|,|b|)\).

For non-zero inputs, the Euclidean algorithms require
\(O(\log n)\) arithmetic operations.

| Algorithm | Time complexity | Auxiliary space |
|---|---|---|
| Iterative Euclidean | \(O(\log n)\) | \(O(1)\) |
| Recursive Euclidean | \(O(\log n)\) | \(O(\log n)\) |
| Extended Euclidean | \(O(\log n)\) | \(O(1)\) |

When either input is zero, the algorithms require only a constant number of operations.

These bounds count arithmetic operations; the cost of
arbitrary-precision integer arithmetic is not included.

## Input validation

All functions require integer arguments. Boolean values are explicitly
rejected, even though Python's `bool` is a subclass of `int`.

Invalid argument types raise `TypeError`.

## Examples

```python
from number_theory import (
    extended_gcd,
    gcd_euclidean,
    gcd_recursive,
)

print(gcd_euclidean(252, 105))
# 21

print(gcd_recursive(252, 105))
# 21

print(extended_gcd(252, 105))
# (21, -2, 5)
```

The extended result satisfies:

\[
252(-2)+105(5)=21.
\]

## Benchmark results

The implementations were benchmarked against Python's built-in `math.gcd`.

The benchmark uses five repetitions and reports the median execution
time per call.

Each repetition executes:
- 10,000 calls for the Small case.
- 1,000 calls for the Medium and Large cases.
- 100 calls for the Very large case.

### Input values

| Input size | First argument | Second argument |
|---|---|---|
| Small | `252` | `105` |
| Medium | `10**50 + 1` | `10**25 + 1` |
| Large | `10**200 + 1` | `10**100 + 1` |
| Very large | `10**1000 + 1` | `10**500 + 1` |

### Results

Execution time in microseconds per call:

| Input size | Iterative | Recursive | math.gcd |
|---|---:|---:|---:|
| Small | 0.3783 | 1.0672 | 0.0638 |
| Medium | 0.4380 | 1.1993 | 0.1698 |
| Large | 0.7679 | 1.5305 | 0.5016 |
| Very large | 5.4534 | 6.2960 | 5.1704 |

### Observations

- The iterative implementation is consistently faster than the recursive implementation.
- `math.gcd` is the fastest implementation in all tested cases.
- The relative performance difference between the iterative implementation
  and `math.gcd` decreases as the input integers become larger.
- The recursive implementation has additional function-call and stack overhead.

These results are specific to the tested environment and should not be
treated as universal performance guarantees.

The benchmark can be reproduced using:

```bash
python benchmarks/benchmark_gcd.py
```
