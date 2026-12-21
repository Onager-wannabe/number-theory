# Primality Testing

## Overview

A prime number is an integer greater than one whose only positive
divisors are one and itself.

An integer greater than one that is not prime is called composite.

The numbers zero and one are neither prime nor composite. Negative
integers are not prime.

The function implemented in this module is:

`is_prime(n)`

It returns `True` if `n` is prime and `False` otherwise.

## Implemented algorithm

### Trial division

The implementation uses trial division to determine whether an integer
is prime.

For an integer \(n > 1\), it tests whether any integer divisor exists
between 2 and \(\sqrt n\).

It is sufficient to test divisors up to the square root. If \(n\) is
composite, it can be written as

\[
n=ab
\]

where \(1<a\leq b<n\). Consequently,

\[
a\leq\sqrt n.
\]

Thus, every composite integer has at least one divisor not greater
than its square root.

The implementation applies two simple optimisations:

1. It handles 2 separately.
2. It rejects even integers greater than 2 immediately and tests only
   odd divisors thereafter.

The algorithm does not calculate the square root. Instead, it uses
the condition

\[
d^2\leq n
\]

for the current divisor \(d\).

## Complexity

For an input integer \(n\), the algorithm has the following
complexities:

| Case | Time complexity | Auxiliary space |
|---|---|---|
| Best case | \(O(1)\) | \(O(1)\) |
| Worst case | \(O(\sqrt n)\) | \(O(1)\) |

The best case occurs when the input is less than 2, equal to 2, or
an even integer greater than 2.

The worst case occurs for prime numbers, because every candidate
odd divisor up to the square root must be tested.

These bounds count arithmetic operations; the cost of
arbitrary-precision integer arithmetic is not included.

## Input validation

The function requires an integer argument.

Boolean values are explicitly rejected, even though Python's `bool`
is a subclass of `int`.

Invalid argument types raise `TypeError`.

## Examples

```python
from number_theory import is_prime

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
```

## Benchmark results

The implementation was benchmarked against `sympy.isprime`.

The benchmark uses five repetitions and reports the median execution
time per call.

Each repetition executes:
- 1,000 calls for the Small cases.
- 100 calls for the Medium cases.
- 20 calls for the Large cases.

### Input values

| Input | Value | Classification |
|---|---:|---|
| Small prime | `9_973` | Prime |
| Small composite | `1_021_117` | Composite |
| Medium prime | `999_983` | Prime |
| Medium composite | `100_160_063` | Composite |
| Large prime | `999_999_937` | Prime |
| Large composite | `999_982_049` | Composite |

### Results

Execution time in microseconds per call:

| Input | Our algorithm | SymPy |
|---|---:|---:|
| Small prime | 4.7321 | 2.1652 |
| Small composite | 1.0949 | 0.8526 |
| Medium prime | 53.9147 | 7.2997 |
| Medium composite | 538.5802 | 8.1218 |
| Large prime | 1,722.2686 | 8.3446 |
| Large composite | 0.7899 | 0.6625 |

### Observations

- SymPy is faster in all tested cases.
- The difference is relatively small for the Small cases.
- The difference increases considerably for the larger prime inputs.
- The Large composite input is detected quickly because it has a small
  factor.
- The running time of trial division depends not only on the magnitude
  of the input but also on the location of its smallest divisor.

Trial division is therefore suitable as a simple introductory
primality test, but it is not appropriate for testing large integers
in general.

These results are specific to the tested environment and should not
be treated as universal performance guarantees.

The benchmark can be reproduced using:

```bash
python benchmarks/benchmark_primality.py
```
