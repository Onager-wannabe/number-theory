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

For integers greater than $$2^{64}$$, a probable-prime test is
used as an initial filter. A value that passes this filter is
also checked with the exact primality test before being accepted
as prime. The exact test uses trial division in this range, so
classifying a large prime can be prohibitively expensive. The
probable-prime filter can quickly reject many composites, but it
does not remove this worst-case limitation for prime inputs.
Consequently, the current implementation prioritises exact
factorisation over scalability for arbitrarily large integers.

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
For values above $$2^{64}$$, the probable-prime test is only an
initial filter: candidates that pass it are subsequently checked
using the exact primality test. Thus, a value is added to the
factorisation only after it has been classified as prime.

The recursion terminates when all remaining factors have been
classified as prime. Their product, including multiplicities,
equals the absolute value of the original input.

By the Fundamental Theorem of Arithmetic, the resulting
factorisation is unique.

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
