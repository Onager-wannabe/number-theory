# Theoretical Foundations of Number Theory

This document provides an introduction to the mathematical foundations
of the Number Theory Library. The detailed theory and proofs are
organised into separate chapters, linked below.

The purpose of this structure is to make the mathematical development
easier to navigate while keeping definitions, theorems and proofs
together with their respective topics.

## Core topics

### Elementary number theory

[Elementary number theory](elementary_number_theory.md) develops
divisibility, the Euclidean algorithm, Bézout's identity, modular
arithmetic, finite-field multiplicative groups, and Fermat's and
Euler's theorems.

### Quadratic residues and reciprocity

[Quadratic reciprocity](quadratic_reciprocity.md) covers quadratic
residues, the Legendre symbol, Euler's criterion, Gauss's lemma,
the law of quadratic reciprocity and the Jacobi symbol.

### Finite groups and unit groups

[Finite groups](finite_groups.md) develops the Chinese remainder
theorem, cyclic groups, multiplicative orders and primitive roots.
These results also provide important foundations for primality testing.

### Primality theory

[Primality theory](primality_theory.md) covers Carmichael numbers,
Korselt's criterion, the Solovay–Strassen test and the Miller–Rabin
test, including proofs of their error bounds.

## Further topics

- [Prime-adic valuations](valuation.md): valuations, Legendre's formula,
  binomial coefficients and Kummer's theorem.
- [Linear Diophantine equations](diophantine.md): solvability,
  particular solutions and the general solution.
- [Pell equations](pell.md): continued fractions and the generation
  of all positive solutions.
- [Minimal polynomials](minimal_polynomials.md): Galois orbits and
  minimal polynomials in quadratic and cyclotomic fields.

## Algebraic number theory

The following chapters develop the algebraic structures used by the
library:

- [Quadratic fields](quadratic_fields.md)
- [Cyclotomic fields](cyclotomic_fields.md)
- [General number fields](number_fields.md)
- [Ideals](ideals.md)
- [Class groups](class_groups.md)

## Further reading

- G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*.
- Kenneth H. Rosen, *Elementary Number Theory and Its Applications*.
- Ivan Niven, Herbert S. Zuckerman and Hugh L. Montgomery,
  *An Introduction to the Theory of Numbers*.
- Richard Crandall and Carl Pomerance, *Prime Numbers: A Computational Perspective*.

The chapters provide a mathematical foundation for the library's
exact algorithms. Implementation details, practical examples and
performance measurements are documented separately.
