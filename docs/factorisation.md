# Prime Factorisation

## Overview

Prime factorisation expresses an integer as a product of prime
numbers. Every integer greater than one has a unique prime
factorisation, apart from the order of its factors.

This module provides:

- `prime_factorisation(n)`: Return the prime factorisation as a
  dictionary mapping each prime factor to its exponent.

Negative integers are factorised using their absolute value.
The integer 1 returns an empty dictionary. Zero has no prime
factorisation and raises `ValueError`.

## Mathematical Definition

For an integer \(n\) with \(|n| > 1\), its prime factorisation is

\[
|n| = p_1^{a_1} p_2^{a_2} \cdots p_k^{a_k},
\]

where the \(p_i\) are distinct primes and the \(a_i\) are positive
integers.

The Fundamental Theorem of Arithmetic guarantees that this
factorisation exists and is unique, up to the order of the factors.

## Algorithm

The implementation uses trial division:

1. Remove all factors of 2.
2. Test odd divisors, starting at 3.
3. Repeatedly divide by a divisor while it divides the remaining
   number.
4. Stop when the square of the current divisor exceeds the
   remaining number.
5. If the remaining number is greater than 1, it is prime and is
   added as the final factor.

Only odd divisors need to be tested after removing the factors of 2.

## Example

```python
from number_theory import prime_factorisation

print(prime_factorisation(360))
# {2: 3, 3: 2, 5: 1}

print(prime_factorisation(997))
# {997: 1}

print(prime_factorisation(-360))
# {2: 3, 3: 2, 5: 1}
```

## Correctness

The algorithm maintains the invariant

\[
|n| = r \prod_{p \in F} p^{e_p},
\]

where \(r\) is the remaining unfactorised integer and \(F\) is the
set of factors already found.

Initially, \(r = |n|\) and the product is empty, so the invariant
holds.

Whenever a divisor \(d\) divides \(r\), the algorithm divides \(r\)
by \(d\) and increases its recorded exponent. The invariant is
therefore preserved.

Every recorded divisor is prime: all smaller possible prime
divisors have already been tested and removed. When the algorithm
stops, the remaining value is either 1 or a prime. Indeed, if it
were composite, it would have a prime divisor no greater than its
square root, contradicting the stopping condition.

Consequently, all recorded factors are prime and their product
equals \(|n|\). By the Fundamental Theorem of Arithmetic, this is
the unique prime factorisation.

## Complexity

Let \(N = |n|\).

In the worst case, the algorithm tests odd divisors up to
\(\sqrt{N}\). Each successful division reduces the remaining
integer.

| Measure | Complexity |
|---|---|
| Time | \(O(\sqrt{N})\) |
| Auxiliary space | \(O(\log N)\) |

The auxiliary space bound accounts for the number of distinct
prime factors and their exponents. The output itself requires
\(O(\log N)\) space in the worst case.

The algorithm is intended for elementary factorisation of
moderately sized integers. More advanced methods are needed for
very large integers.

## Benchmark

The implementation was benchmarked against SymPy's `factorint`
using five repetitions per input. The best execution time was
recorded.

| Integer | Our implementation (ms) | SymPy (ms) | Our relative time |
|---:|---:|---:|---:|
| 999,999,937 | 1.698 | 0.129 | 13.2x |
| 1,000,036,000,099 | 98.155 | 0.150 | 654.4x |
| 1,000,000,007 | 2.602 | 0.178 | 14.6x |
| 9,999,991 | 0.169 | 0.128 | 1.3x |
| 1,000,002,936,999,811 | 97.509 | 0.154 | 633.2x |

The relative time is the execution time of this implementation
divided by the execution time of SymPy. Values greater than 1
indicate that this implementation is slower.

SymPy is substantially faster on large primes and semiprimes.
This illustrates the limitations of trial division, whose running
time grows with the square root of the input in the worst case.

Benchmark results depend on the hardware, Python version and
runtime environment. The measurements should therefore be
regarded as indicative rather than universal.
