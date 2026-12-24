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

For an integer $$n$$ with $$|n| > 1$$, its prime factorisation is

$$
|n| = p_1^{a_1} p_2^{a_2} \cdots p_k^{a_k},
$$

where the $$p_i$$ are distinct primes and the $$a_i$$ are positive
integers.

The Fundamental Theorem of Arithmetic guarantees that this
factorisation exists and is unique, up to the order of the factors.

## Algorithm

The implementation uses a hybrid factorisation strategy.

1. **Input handling.** Negative integers are factorised using their absolute value. Zero raises a `ValueError`, while the integers 1 and -1 return an empty factorisation.
2. **Primality check.** For integers smaller than $$2^{64}$$, the implementation uses the deterministic `is_prime` test. A prime is returned immediately.
3. **Trial division.** Composite integers not exceeding $$10^9$$ are factorised using trial division.
4. **Small-prime removal.** For larger integers, the implementation first removes all occurrences of the primes 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31 and 37.
5. **Recursive factorisation.** Any remaining composite factor is processed recursively:
   - A primality test is performed.
   - For integers smaller than $$2^{64}$$, this test is deterministic.
   - For integers at least $$2^{64}$$, the implementation first applies a 40-round Miller–Rabin probable-prime filter. Candidates that pass the filter are then subjected to the exact `is_prime` test.
   - If the factor is composite, bounded Fermat factorisation is attempted for at most 10 iterations.
   - If Fermat factorisation fails, Pollard–Brent is used.
   - The resulting divisor and quotient are factorised recursively.

Pollard–Brent uses a block size of 128, at most 250,000 steps per attempt and at most 10 attempts. Its implementation uses a fixed random seed, `Random(2026)`, making its parameter sequence reproducible. If no factor is found within the configured limits, an `ArithmeticError` is raised.

For the Miller–Rabin filter, the probability that a composite odd integer passes all 40 rounds is at most

$$
4^{-40}=2^{-80},
$$

assuming independent, uniformly selected bases. The filter is followed by an exact primality test, so this probability does not create a false-prime classification.

## Example

    from number_theory import prime_factorisation

    print(prime_factorisation(360))
    # {2: 3, 3: 2, 5: 1}

    print(prime_factorisation(997))
    # {997: 1}

    print(prime_factorisation(-360))
    # {2: 3, 3: 2, 5: 1}

### Correctness

The algorithm maintains the invariant

$$
|n| = r\prod_{p\in F}p^{e_p},
$$

where $$r$$ is the remaining unfactorised integer, $$F$$ is the set of factors already found, and $$e_p$$ denotes the multiplicity of each factor.

Initially, $$r=|n|$$ and the product is empty, so the invariant holds.

Removing a small prime factor preserves the invariant because the remaining integer is divided by that prime and its exponent is increased accordingly.

In the recursive factorisation step, a non-trivial divisor is obtained through Fermat factorisation or Pollard–Brent. Splitting the integer into this divisor and its quotient preserves the invariant.

Each recursive subproblem is subjected to primality testing. For values below $$2^{64}$$, the classification is deterministic. For larger values, a 40-round Miller–Rabin filter is applied before the exact `is_prime` test. The filter can reject composite candidates early, but candidates that pass it are still checked exactly.

The invariant guarantees that the product of the reported factors, including multiplicities, equals the absolute value of the original input. Primality classification is exact, including for factors at least $$2^{64}$$.

When all factors are prime, their factorisation is unique by the Fundamental Theorem of Arithmetic. The implementation therefore returns the unique prime factorisation whenever it completes successfully.

## Complexity

The running time depends on the sizes and structure of the factors.

| Method | Complexity and limits |
|---|---|
| Trial division | Worst-case time $$O(\sqrt{N})$$ for an input of size $$N$$. Used for composite inputs not exceeding $$10^9$$. |
| Small-prime removal | Tests divisibility by a fixed set of 12 primes. |
| Fermat factorisation | Bounded to at most 10 iterations per recursive composite factor. |
| Miller–Rabin | A 40-round probable-prime filter for factors at least $$2^{64}$$, followed by an exact primality test for candidates that pass. |
| Pollard–Brent | At most 10 attempts of 250,000 steps each. The method has factor-dependent performance and may fail within the configured budget. |

Pollard–Brent is commonly analysed using probabilistic expected-time estimates. In this implementation, however, the fixed random seed makes the parameter sequence reproducible rather than independently random across repeated calls.

There is therefore no single useful asymptotic running-time bound for the complete hybrid algorithm. The bounded Fermat and Pollard–Brent searches limit the work performed by those stages, but do not guarantee that every composite input can be factorised successfully.

The auxiliary space is used by the recursive factorisation process and the dictionary of distinct prime factors and their exponents. The output itself requires at most $$O(\log N)$$ space in the worst case, where $$N=|n|$$.
