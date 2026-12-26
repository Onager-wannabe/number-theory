# Carmichael Numbers


A Carmichael number is a composite positive integer $$n$$ such that

$$
a^{n-1}\equiv 1\pmod n
$$

for every integer $$a$$ coprime to $$n$$.

In other words, Carmichael numbers are composite integers that satisfy
Fermat's little theorem for every admissible base.

## Korselt's criterion

Korselt's criterion provides an exact characterisation of Carmichael
numbers.

**Theorem (Korselt's Criterion).**

A positive composite integer $n$ is a Carmichael number if and only if
$n$ is square-free, and for every prime divisor $p$ of $n$, it holds
that $(p - 1) \mid (n - 1)$.

Square-freeness means that no prime factor occurs more than once in the
prime factorisation of $n$.

This criterion makes it possible to test Carmichael numbers using
integer factorisation and divisibility alone.

## Examples

The first few Carmichael numbers are

$$
561,\quad 1105,\quad 1729,\quad 2465,\quad 2821,\quad 6601.
$$

Consider $$561$$:

$$
561=3\cdot 11\cdot 17.
$$

The number is composite and square-free. Furthermore,

$$
\begin{aligned}
3-1 &= 2 \mid 560,\\
11-1 &= 10 \mid 560,\\
17-1 &= 16 \mid 560.
\end{aligned}
$$

Therefore, Korselt's criterion shows that $$561$$ is a Carmichael
number.

By contrast, $$341=11\cdot31$$ is not a Carmichael number because

$$
31-1=30\nmid340.
$$

## Implementation

The public function is:

    from number_theory import is_carmichael_number

    print(is_carmichael_number(561))   # True
    print(is_carmichael_number(1105))  # True
    print(is_carmichael_number(341))   # False
    print(is_carmichael_number(15))    # False

The implementation:

1. Validates that the input is an integer and is not a boolean.
2. Returns `False` for integers less than two.
3. Computes the prime factorisation using `prime_factorisation`.
4. Rejects numbers with fewer than two distinct prime factors.
5. Rejects numbers that are not square-free.
6. Checks that $$p-1$$ divides $$n-1$$ for every prime factor $$p$$.

The function raises `TypeError` for non-integer inputs. Integers
less than two return `False`.

## Complexity

The factorisation step dominates the running time. The library uses a
hybrid strategy combining trial division, bounded Fermat factorisation,
and Pollard-Brent. Its practical running time depends on the input and
the strategy used; a single worst-case bound in terms of $$n$$ would not
accurately describe this implementation.

Once the prime factorisation is available, checking square-freeness
and Korselt's divisibility conditions requires $$O(r)$$ operations,
where $$r$$ is the number of distinct prime factors.

The additional storage is $$O(r)$$ for the factorisation.
