# Sieve of Eratosthenes

## Overview

The Sieve of Eratosthenes is an efficient algorithm for generating all prime numbers up to a given integer \(N\).

Unlike trial division, which tests individual integers for primality, the sieve eliminates composite numbers systematically.

The algorithm returns all primes less than or equal to \(N\).

## Mathematical Principle

Every composite integer \(n\) has at least one prime divisor \(p\) satisfying

\[
p \leq \sqrt{n}.
\]

Consequently, when generating primes up to \(N\), it is sufficient to process prime divisors up to \(\sqrt{N}\).

For each prime divisor \(p\), all multiples of \(p\) are composite. Marking can start at \(p^2\), because all smaller multiples have already been marked by smaller prime divisors.

## Algorithm

Given an integer \(N\):

1. Return an empty list if \(N < 2\).
2. Initialise a Boolean array of length \(N+1\), marking every integer as a potential prime.
3. Mark 0 and 1 as non-prime.
4. For each integer \(p\) from 2 while \(p^2 \leq N\):
   - If \(p\) is still marked as prime, mark every multiple of \(p\), starting at \(p^2\), as composite.
5. Return all indices that remain marked as prime.

## Implementation

The public function is `sieve_of_eratosthenes(limit: int) -> list[int]`.

Example:

    from number_theory import sieve_of_eratosthenes

    primes = sieve_of_eratosthenes(30)
    print(primes)

Output:

    [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

The upper bound is inclusive.

Limits smaller than 2 produce an empty list. Arguments that are not integers, including Boolean values, raise `TypeError`.

## Correctness

We show that the algorithm returns exactly the primes not exceeding \(N\).

Every composite integer \(n \leq N\) has a prime divisor \(p \leq \sqrt{n} \leq \sqrt{N}\). When the algorithm processes this prime divisor, it marks \(n\) as composite, since \(n\) is a multiple of \(p\).

Conversely, every integer marked as composite is a multiple of some integer \(p \geq 2\), and is therefore composite.

Thus, after the algorithm terminates, the unmarked integers greater than or equal to 2 are precisely the primes not exceeding \(N\).

## Complexity

Let \(N\) denote the upper bound.

For each prime \(p \leq \sqrt{N}\), the algorithm marks multiples of \(p\), beginning at \(p^2\). The total number of marking operations is bounded by

\[
\sum_{p \leq \sqrt{N}} \frac{N}{p}
= O(N \log \log N),
\]

where the sum is over primes.

The initialisation and final collection of primes each require \(O(N)\) time.

| Resource | Complexity |
|---|---|
| Time | \(O(N \log \log N)\) |
| Auxiliary space | \(O(N)\) |

The returned list also requires \(O(\pi(N))\) space, where \(\pi(N)\) is the number of primes not exceeding \(N\).

## Benchmark

The implementation was benchmarked against SymPy's `primerange`
function. Both implementations generated identical prime lists.

The benchmark used five repetitions per input size and reported
the shortest execution time.

| Limit | Our sieve (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 1,000 | 0.100 | 0.338 | 3.37x |
| 10,000 | 1.195 | 4.558 | 3.81x |
| 100,000 | 11.881 | 75.959 | 6.39x |
| 1,000,000 | 194.413 | 1,236.197 | 6.36x |

The results show that this implementation outperformed SymPy's
`primerange` in these measurements. Performance comparisons depend
on the Python version, hardware, and benchmark environment.
