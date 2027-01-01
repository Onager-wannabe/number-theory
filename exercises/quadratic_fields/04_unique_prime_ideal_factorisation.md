# Exercise 4: Unique Prime Ideal Factorisation in Q(√5)

This is an original exercise inspired by standard topics in algebraic
number theory. It is not a quotation from a textbook.

## 1. Setting

Let

$$
K=\mathbb Q(\sqrt5).
$$

Its ring of integers is

$$
\mathcal O_K=\mathbb Z[\omega],
\qquad
\omega=\frac{1+\sqrt5}{2}.
$$

The field discriminant is $5$.

Every non-zero integral ideal in $\mathcal O_K$ admits a unique
factorisation into non-zero prime ideals, up to the order of the factors.

## 2. Theory

The fundamental theorem of ideal factorisation states that every
non-zero proper integral ideal $I$ in the ring of integers of a
number field can be written uniquely as

$$
I=\mathfrak p_1^{e_1}\cdots\mathfrak p_r^{e_r},
$$

where the $\mathfrak p_i$ are distinct non-zero prime ideals and
$e_i$ are positive integers.

This is stronger than unique factorisation of elements. In a ring
of integers, elements need not factor uniquely into irreducibles,
but non-zero ideals always factor uniquely into prime ideals.

For a rational prime $p$, the ideal $(p)$ may be:

- Split: a product of two distinct prime ideals.
- Ramified: the square of one prime ideal.
- Inert: itself a prime ideal.

These cases give different prime ideal norms.

## 3. Construction

In $\mathbb Q(\sqrt5)$, consider the rational primes

$$
p=2,\qquad p=5,\qquad p=11.
$$

Their splitting types are:

| Prime | Splitting type |
|---:|---|
| 2 | Inert |
| 5 | Ramified |
| 11 | Split |

Choose one prime ideal above each of these rational primes:

$$
\mathfrak q_2\mid(2),\qquad
\mathfrak q_5\mid(5),\qquad
\mathfrak q_{11}\mid(11).
$$

Construct the ideal

$$
I=\mathfrak q_{11}^{\,2}\mathfrak q_5\mathfrak q_2.
$$

The expected prime ideal factorisation is therefore

$$
I=\mathfrak q_{11}^{\,2}\mathfrak q_5\mathfrak q_2.
$$

The prime ideal norms are

$$
N(\mathfrak q_{11})=11,\qquad
N(\mathfrak q_5)=5,\qquad
N(\mathfrak q_2)=4.
$$

By multiplicativity,

$$
N(I)=11^2\cdot5\cdot4=2420.
$$

## 4. Problems

1. Construct the three prime ideals using the library.
2. Construct $I$ by ideal multiplication.
3. Compute the norm of $I$.
4. Factorise $I$ using `quadratic_ideal_prime_factorisation`.
5. Verify that the returned prime ideals and exponents agree with the
   construction.
6. Reconstruct $I$ from the returned factorisation.
7. Explain why the factorisation is unique even if the corresponding
   elements do not have unique factorisations.

## 5. Theoretical conclusion

The factorisation theorem guarantees that the prime ideals and their
exponents are uniquely determined by $I$, apart from their order.

In this example, the ideal contains prime factors above three
different rational primes. The factorisation algorithm must recover
the exponent two above $11$, and exponent one above both $5$ and $2$.

The norm provides an independent consistency check:

$$
N(I)=11^2\cdot5\cdot4=2420.
$$

## 6. Python verification

The accompanying script constructs the ideal, computes its prime
ideal factorisation, verifies the exponents and norms, and reconstructs
the original ideal.

## 7. Further questions

1. Why is unique factorisation of ideals possible in every ring of
   integers, even when unique factorisation of elements fails?
2. What is the difference between a prime element and a prime ideal?
3. Why does the inert prime $2$ contribute a prime ideal of norm $4$?
4. How would the norm change if the exponent of $\mathfrak q_{11}$
   were increased from two to three?
