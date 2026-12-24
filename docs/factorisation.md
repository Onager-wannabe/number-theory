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

The implementation uses a hybrid factorisation strategy:

1. Handle the input's sign and special cases.
2. Test the input for primality. For values below $$2^{64}$$, the
   library uses its deterministic primality test.
3. For values no greater than one billion, use trial division.
4. For larger values, remove factors from a predefined collection
   of small primes.
5. Recursively factorise the remaining integer:
   - Test whether it is prime.
   - Try bounded Fermat factorisation for at most ten iterations.
   - If Fermat factorisation does not find a factor, use
     Pollard-Brent factorisation.
   - Recursively factorise both resulting factors.

Fermat factorisation is particularly effective when a composite
integer has two prime factors that are close together. The bounded
attempt keeps this optimisation inexpensive when the factors are
not close.

Pollard-Brent provides a more general factorisation method for
composite integers. Its performance is probabilistic and depends
on the input and the sequence of values generated during the
algorithm. The implementation limits the search to ten attempts,
with at most 250,000 iterations per attempt. If no non-trivial
factor is found within this budget, factorisation raises
`ArithmeticError` rather than continuing indefinitely.

For integers greater than or equal to $$2^{64}$$, the
factorisation algorithm uses the Miller–Rabin probable-prime test
with 40 rounds. It does not perform an additional exact primality
test for candidates that pass all rounds. For an odd composite
integer, the probability of a false positive is at most

$$
4^{-40} = 2^{-80},
$$

assuming independent uniformly selected bases.

Consequently, factorisation is deterministic with respect to
primality classification below $$2^{64}$$, but probabilistic for
larger integers. In the extremely unlikely event that a composite
integer passes all 40 rounds, it may be reported as a prime factor.
This trade-off makes factorisation of large probable primes
practical while retaining a very strong theoretical error bound.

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
|n| = r \prod_{p \in F} p^{e_p},
$$

where $$r$$ is the remaining unfactorised integer and $$F$$ is the
set of factors already found.

Initially, $$r = |n|$$ and the product is empty, so the invariant
holds.

Removing a small prime factor preserves the invariant because the
remaining integer is divided by that prime and its exponent is
increased accordingly.

In the recursive factorisation step, a non-trivial divisor is
obtained either through Fermat factorisation or Pollard-Brent.
Both methods return a divisor that is verified to divide the
current integer. Splitting the integer into this divisor and its
quotient therefore preserves the invariant.

Each recursive subproblem is subjected to primality testing.
For values below $$2^{64}$$, this classification is deterministic.
For larger values, the algorithm accepts candidates that pass
40 rounds of the Miller–Rabin test. This gives a false-positive
probability of at most $$2^{-80}$$ for an odd composite candidate,
assuming independent uniformly selected bases.

The factorisation invariant guarantees that the product of the
reported factors, including multiplicities, equals the absolute
value of the original input. The primality of factors above
$$2^{64}$$, however, is supported by a probabilistic test rather
than an unconditional proof.

When all factors are prime, their factorisation is unique by the
Fundamental Theorem of Arithmetic. The implementation therefore
returns the unique prime factorisation with overwhelming
probability, but does not claim an unconditional primality
guarantee for factors above $$2^{64}$$.

## Complexity

Let $$N = |n|$$.

The implementation combines several algorithms with different
performance characteristics:

| Component | Performance characteristics |
|---|---|
| Small-prime removal | A fixed number of trial divisions |
| Trial division | $$O(\sqrt{N})$$ in the worst case |
| Fermat factorisation | At most ten iterations per recursive attempt |
| Pollard-Brent | Probabilistic; performance depends on the factors and input |
| Primality testing | Depends on the size of the input and the selected test |

There is no single useful asymptotic bound for the complete hybrid
algorithm that describes its practical behaviour on all inputs.
In particular, Pollard-Brent does not provide a uniform
worst-case running-time guarantee.

The auxiliary space is used for the recursive factorisation
process and the dictionary of distinct prime factors and their
exponents. The output itself requires $$O(\log N)$$ space in the
worst case.
