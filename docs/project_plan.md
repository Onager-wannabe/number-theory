# Number Theory Library — Project Plan

## 1. Purpose and vision

The Number Theory Library is a modular Python library for computational
number theory. It begins with elementary number theory and is intended
to grow towards substantial parts of algebraic and analytic number theory.

The project has four central goals:

1. **Mathematical correctness:** implementations should follow precise
   mathematical definitions and be supported by proofs or clear
   mathematical arguments where appropriate.
2. **Reliable computation:** exact arithmetic should be preferred when
   mathematically appropriate. Independent algorithms and verification
   methods should be used where useful.
3. **Efficiency and analysis:** algorithms should be analysed,
   benchmarked and compared with established implementations.
4. **Mathematical documentation:** documentation should explain not
   only how to use an implementation, but also the mathematics behind it.

Development follows a milestone-based workflow: implement a coherent
feature, test it thoroughly, document it, review the result and then
agree on the next milestone.

This plan is a map, not a rigid schedule. The direction should be
reviewed after each substantial milestone.

## 2. A map of number theory

Number theory is not a collection of unrelated algorithms. Its branches
are connected by common structures, questions and methods. The following
map describes the mathematical landscape that can guide the library.

### 2.1 Overview

    NUMBER THEORY
    |
    +-- I. Elementary number theory
    |   |
    |   +-- Divisibility, gcd, lcm and Euclidean algorithms
    |   +-- Primes, sieves and factorisation
    |   +-- Congruences and modular arithmetic
    |   +-- Chinese remainder theorem
    |   +-- Arithmetic functions
    |   |   +-- Euler totient, Mobius, divisor functions
    |   |   +-- Multiplicativity and Dirichlet convolution
    |   +-- Diophantine equations
    |       +-- Linear equations
    |       +-- Pell equations and continued fractions
    |
    +-- II. Deeper elementary number theory
    |   |
    |   +-- Primality tests and factorisation algorithms
    |   +-- Multiplicative order and primitive roots
    |   +-- Quadratic residues
    |   |   +-- Legendre and Jacobi symbols
    |   |   +-- Quadratic reciprocity
    |   +-- Valuations and p-adic ideas
    |
    +-- III. Algebraic number theory
    |   |
    |   +-- Algebraic numbers and minimal polynomials
    |   +-- Algebraic integers
    |   +-- Number fields
    |   |   +-- Quadratic fields
    |   |   +-- Cyclotomic fields
    |   |   +-- Extensions and embeddings
    |   |   +-- Conjugates, trace and norm
    |   +-- Rings of integers
    |   +-- Ideals and ideal factorisation
    |   +-- Unique factorisation and its failure
    |   +-- Units and Dirichlet's unit theorem
    |   +-- Class groups and class numbers
    |   +-- Galois theory
    |
    +-- IV. Analytic number theory
    |   |
    |   +-- Arithmetic functions and summatory functions
    |   +-- Dirichlet convolution and Dirichlet series
    |   +-- Riemann zeta function and Euler products
    |   +-- Chebyshev functions and von Mangoldt function
    |   +-- Prime number theorem
    |   +-- Distribution of primes
    |   +-- Explicit formulae and L-functions
    |
    +-- V. Further and specialised topics
        |
        +-- Additive number theory
        +-- Partitions and generating functions
        +-- Ramanujan sums
        +-- Sieve theory
        +-- Modular forms
        +-- Elliptic curves
        +-- Deeper connections between L-functions and arithmetic

The branches overlap. Continued fractions connect Diophantine
approximation with Pell equations; algebraic number fields provide
a setting for studying Diophantine equations; analytic methods study
arithmetic information encoded by primes and arithmetic functions.

### 2.2 The elementary foundation

The elementary part provides the language and computational tools
needed throughout the subject:

- Divisibility, gcd, lcm and the Euclidean algorithm.
- Extended gcd and modular inverses.
- Prime numbers, sieves, primality testing and factorisation.
- Congruences, modular exponentiation and the Chinese remainder theorem,
  including non-coprime moduli.
- Fermat's little theorem, Euler's theorem and Euler's totient function.
- Mobius function, divisor-counting and divisor-sum functions.
- Multiplicative order and primitive roots.
- Quadratic residues, Legendre and Jacobi symbols, and quadratic
  reciprocity.
- Valuations and prime-adic methods.
- Diophantine equations, continued fractions and Pell equations.

These topics recur in algebraic number theory, analytic number theory
and many specialised areas.

### 2.3 The algebraic route

    Diophantine equations
            |
            v
    Algebraic numbers and minimal polynomials
            |
            v
    Algebraic integers and number fields
            |
            +-----------------------+
            |                       |
            v                       v
    Quadratic fields        Cyclotomic fields
            |                       |
            +-----------+-----------+
                        |
                        v
           Conjugates, embeddings,
                trace and norm
                        |
                        v
               Rings of integers
                        |
                        v
                     Ideals
                        |
               +--------+--------+
               |                 |
               v                 v
        Ideal factorisation  Class groups
               |
               v
             Units
               |
               v
          Galois theory
               |
         +-----+------+
         |            |
         v            v
   Elliptic curves  Modular forms

This is a conceptual route, not a strict prerequisite chain.
Some topics can and should be studied in parallel.

The library already contains substantial foundations for quadratic
and cyclotomic fields. Future developments should build on these
implementations rather than introduce a general abstract algebra
framework prematurely.

### 2.4 The analytic route

    Arithmetic functions
            |
            v
    Dirichlet convolution
            |
            v
    Dirichlet series and Euler products
            |
            v
    Riemann zeta function and L-functions
            |
            v
    Chebyshev functions and von Mangoldt function
            |
            v
    Prime number theorem
            |
            v
    Distribution of primes and explicit formulae

This route connects elementary arithmetic information with analysis.
It should eventually complement the algebraic development.

### 2.5 Connections to keep in view

- **Congruences and algebraic number theory:** modular arithmetic is
  fundamental when studying the splitting of primes in number fields.
- **Diophantine equations and algebraic integers:** equations can often
  be transformed into questions about factorisation in a suitable
  number ring.
- **Trace and norm:** these connect field extensions to rational and
  integral arithmetic.
- **Cyclotomic fields and Galois theory:** roots of unity provide
  explicit examples of field extensions and their automorphisms.
- **Arithmetic functions and analysis:** multiplicative functions
  naturally lead to Dirichlet series and Euler products.
- **Modular forms and elliptic curves:** these are important later
  connections between algebra, analysis and Diophantine equations.
- **Quadratic forms and algebraic number theory:** binary quadratic
  forms connect Diophantine representation problems with ideal
  classes in quadratic fields. Definite and indefinite forms lead
  to different reduction theories and, in the real quadratic case,
  to narrow ideal class groups.

## 3. Scope and boundaries

The library is intended to cover computational and mathematical
foundations across elementary, algebraic and analytic number theory.

Two related areas are deliberately kept as separate projects:

- **Cryptography:** number-theoretic foundations relevant to
  cryptography may be developed here, but cryptographic systems and
  applications belong in a separate project.
- **Mathematical logic, proof theory and Lean:** formal verification
  and proof-assistant work belong in a separate project.

A limited structural algebra layer for the implemented rings and
fields has now been introduced, justified by the existing quadratic
and cyclotomic arithmetic. A general-purpose framework for modules
and other algebraic structures remains deferred until concrete
functionality justifies further abstractions.

## 4. Development principles

### 4.1 Mathematical design

- Define the mathematical object and its conventions before
  implementation.
- Prefer exact integer and rational arithmetic where appropriate.
- Make domain restrictions and exceptional cases explicit.
- Distinguish exact algorithms from probabilistic or heuristic ones.
- Explain the mathematical basis of important algorithms.

### 4.2 Software design

- Keep modules focused and composable.
- Maintain a clear public API.
- Validate inputs consistently.
- Avoid unnecessary dependencies.
- Use independent implementations or external comparisons where
  these improve confidence.

### 4.3 Testing and quality

The normal quality gate is:

    pytest -q && ruff check . && ruff format --check . && git diff --check

Tests should cover ordinary cases, boundary cases, invalid inputs,
mathematical identities and useful cross-checks.

Benchmarks should be reproducible and should explain the tested
inputs and limitations. A benchmark result should not be presented
as a universal performance claim.

### 4.4 Documentation

Documentation should include definitions, theorems, mathematical
explanations, examples, API descriptions and relevant limitations.

Mathematical expressions in Markdown documentation should use
$$...$$ delimiters, including inline expressions where feasible.
Use GitHub-compatible notation and avoid constructions known to
render poorly.

## 5. Completed development milestones

The following milestones are reflected in the repository history
and existing documentation.

### 5.1 Elementary arithmetic

- Divisibility, gcd and extended gcd.
- Lcm.
- Modular arithmetic, modular exponentiation and inverses.
- Chinese remainder theorem, including generalised non-coprime cases.
- Euler's totient function and related arithmetic functions.
- Mobius function, divisor count and divisor sum.
- Sieve of Eratosthenes.
- Primality testing, including deterministic Miller–Rabin in its
  supported range and probabilistic tests.
- Prime factorisation and factorisation algorithms.
- Carmichael function and Carmichael numbers.
- Legendre and Jacobi symbols, quadratic residues and reciprocity.
- Multiplicative order and primitive roots.
- Prime-adic and binomial valuations.

### 5.2 Diophantine equations and quadratic fields

- Linear Diophantine equations.
- Continued fractions and Pell equations.
- Exact arithmetic in quadratic fields.
- Quadratic discriminants and integral bases.
- Arithmetic of quadratic integers.
- Splitting of primes in quadratic fields.

### 5.3 Cyclotomic polynomials and fields

- Exact construction of cyclotomic polynomials.
- Irreducibility over the rationals and the degree formula.
- Exact representation and arithmetic in cyclotomic fields.
- Galois conjugates, field trace and field norm.

### 5.4 Minimal polynomials in represented number fields

- Exact minimal polynomials over $$\mathbb{Q}$$ for represented
  quadratic-field elements.
- Exact minimal polynomials over $$\mathbb{Q}$$ for represented
  cyclotomic-field elements.
- Tests, practical examples, benchmark comparisons and mathematical
  documentation.

### 5.5 Documentation and benchmarks

The repository contains mathematical documentation for the principal
implemented topics, together with a mathematical foundations document
and a separate benchmark document.

## 6. Current mathematical and implementation position

The library has exact arithmetic implementations for quadratic and
cyclotomic fields. Both support represented field elements, arithmetic,
conjugates, trace, norm and minimal polynomials.

Quadratic fields have a substantially broader algebraic number theory
implementation, including:

- Field discriminants, integral bases and quadratic integers.
- Splitting of rational primes.
- Integral and fractional quadratic ideals, including membership,
  absolute norms, products and inverse ideals.
- Unique prime-ideal factorisation in the supported quadratic settings.
- Positive-definite and indefinite binary quadratic forms, including
  reduction and composition.
- Imaginary and real quadratic class-number computations, including
  narrow class numbers in the real quadratic case.
- Correspondences between quadratic forms and ideals, with the
  relevant conventions for real quadratic fields.

Cyclotomic fields support polynomial reduction, addition and
multiplication, conjugates, trace, norm, multiplicative inverses and
Galois automorphisms described by invertible residue classes modulo
the cyclotomic index.

The following are not yet general features of the library:

- A general number-field representation for arbitrary number fields
  defined by irreducible polynomials.
- General rings of integers and integral bases beyond the implemented
  quadratic fields.
- General ideal arithmetic, prime-ideal factorisation and class groups
  beyond the implemented quadratic cases.
- General algorithms for embeddings, field composita and extensions.
- General Galois groups and their computation.
- Local fields and p-adic arithmetic.
- Adeles and ideles.

These distinctions should be preserved when describing project
capabilities. Existing quadratic and cyclotomic functionality should
not be presented as though it were already a general number-field
framework.

## 7. Candidate future directions

The following are possible directions, not a fixed sequence.

### 7.1 Completed: Review and consolidate quadratic and cyclotomic fields

This milestone has been completed. The quadratic-field and cyclotomic-field
implementations have been reviewed and brought to the same level of exact
field arithmetic.

The review should consider:

- Consistency of public interfaces and canonical representations.
- Exact arithmetic and mathematical invariants.
- Relationships between conjugation, trace and norm.
- Multiplicative inverses in cyclotomic fields and their algebraic
  properties.
- Opportunities for additional useful identities and validation tests.
- Clarity and consistency of mathematical documentation.

The cyclotomic field implementation already supports polynomial
reduction, addition, multiplication, conjugates, trace, norm and
multiplicative inverses. The inverse operation is available through
`cyclotomic_field_inverse(n, alpha)` and uses the polynomial extended
Euclidean algorithm over the rationals.

Completion criteria:

- Review the quadratic and cyclotomic field APIs together.
- Ensure that both fields support addition, multiplication, conjugates,
  trace, norm and multiplicative inverses, using exact arithmetic.
- Add tests for any meaningful gaps discovered during the review.
- Ensure that practical mathematical examples demonstrate the
  functionality.
- Maintain benchmark coverage where performance comparisons are useful.
- Update the mathematical documentation and project roadmap.
- Run the full test suite, Ruff checks, formatting checks and
  `git diff --check`.

This milestone does not introduce a general abstract algebra framework.
Further development should be agreed after the review.

### 7.2 Completed: Minimal polynomials in represented fields

This milestone implements exact minimal-polynomial computation over
$$\mathbb{Q}$$ for elements represented in the existing quadratic
and cyclotomic fields.

The quadratic implementation uses the trace-and-norm formula.
The cyclotomic implementation forms the product over distinct
Galois conjugates, using exact rational arithmetic.

The work includes public API exports, mathematical tests, standalone
examples, a SymPy comparison benchmark and updates to the mathematical
and API documentation.

The implementation is deliberately limited to these field
representations. It does not introduce a general algebraic-number
system or a universal minimal-polynomial algorithm.

Completion criteria:

- Implement and export both minimal-polynomial functions.
- Test rational elements and elements of full and proper subfield degree.
- Provide working examples for both field types.
- Benchmark against SymPy and document methodology and limitations.
- Update the mathematical documentation, README and project plan.
- Run the full test suite and quality checks.

### 7.3 Completed: Initial algebraic structure hierarchy

This milestone introduces a small structural protocol hierarchy and
immutable descriptors for the existing quadratic and cyclotomic
arithmetic implementations.

The protocols are:

- `AdditiveMagma` and `AdditiveGroup`.
- `Ring` and `CommutativeRing`.
- `IntegralDomain` and `Field`.

The concrete descriptors are `QuadraticField`,
`QuadraticIntegerRing` and `CyclotomicField`. They adapt the existing
procedural arithmetic functions without changing their public
interfaces or tuple-based element representations.

Runtime protocol checks establish structural compatibility by checking
for the required members. They do not verify mathematical axioms.
Separate tests exercise the ring and field laws for representative
elements; these tests provide implementation checks, not formal proofs
for all elements.

Completion criteria:

- Define the structural protocols for the implemented algebraic levels.
- Provide immutable descriptors for the existing quadratic and
  cyclotomic structures.
- Preserve the existing arithmetic APIs and element representations.
- Test structural compatibility and representative ring and field axioms.
- Document the distinction between structural checks and mathematical
  properties.
- Run the full test suite, Ruff checks, formatting checks and
  `git diff --check`.

This milestone establishes a foundation for later abstractions. It
does not introduce modules, homomorphisms or a general-purpose
computer algebra framework.

### 7.4 Generalise algebraic number theory beyond current fields

The existing quadratic and cyclotomic implementations provide a
substantial base, but they do not constitute a general number-field
system.

Already implemented polynomial infrastructure includes:

- Exact polynomial resultants over the rationals (see
  `docs/polynomial_invariants.md` and `docs/benchmarks.md`).
- Polynomial discriminants (see `docs/polynomial_invariants.md` and
  `docs/benchmarks.md`).

Potential work includes:

- A general representation of number fields as
  $\mathbb{Q}[x]/(f)$ for an irreducible polynomial $f$.
- Exact arithmetic, inversion, minimal polynomials, trace and norm
  for general represented number fields.
- Computation and representation of rings of integers and integral
  bases in general number fields.
- General ideal arithmetic, prime-ideal factorisation and class groups.
- Systematic treatment of embeddings, field extensions and composita.
- Galois groups and concrete computational Galois theory.

Before selecting implementation work, the existing algebraic number
theory functionality must be inventoried. The inventory should identify
what is implemented, what is mathematically established, what is tested
and documented, and where the actual gaps lie.

No general-purpose number-field architecture should be introduced
without a concrete mathematical and computational need.

### 7.5 Extend Diophantine methods

- Further classes of Diophantine equations.
- Connections between equations and arithmetic in number fields.
- Selected examples leading towards elliptic curves.

### 7.6 Develop analytic number theory

- Dirichlet convolution.
- Summatory arithmetic functions.
- Dirichlet series and Euler products.
- Zeta and L-functions.
- Prime-counting functions and the prime number theorem.

### 7.7 Review and extend quadratic forms and class groups

The library already contains implementations for positive-definite
and indefinite binary quadratic forms, together with class-number
computations for imaginary and real quadratic fields.

This area should now be reviewed as implemented functionality rather
than treated as an entirely future topic.

The review should cover:

- Mathematical conventions for discriminants, primitivity and
  equivalence.
- Positive-definite reduction, proper equivalence and composition.
- Indefinite reduction, reduction cycles and narrow ideal classes.
- Continued fractions, Pell equations and fundamental units.
- Correspondence between quadratic forms and integral or fractional
  ideals, including orientation in real quadratic fields.
- The relationship between ordinary and narrow class numbers.
- Gauss genus theory, genus characters and the structure of the
  2-part of class groups.
- Representation of integers and primes by quadratic forms.
- Norm equations and related Diophantine applications.
- Forms of non-fundamental discriminant and quadratic orders.

The first task is an inventory of existing functionality, mathematical
coverage, tests, examples and documentation. Further implementation
should be selected only after that review.

The review must distinguish established mathematical results from
implementation-specific conventions and limitations.

### 7.8 Systematic review of elementary number theory

A systematic inventory of elementary number theory is a future
planning and review activity. Its purpose is to establish the
actual mathematical and implementation coverage before selecting
further development milestones.

The review should cover:

- Divisibility, gcd, lcm and Euclidean algorithms.
- Congruences, modular arithmetic and the Chinese remainder theorem.
- Prime numbers, sieves, primality testing and factorisation.
- Arithmetic functions and their multiplicative properties.
- Dirichlet convolution and related identities.
- Multiplicative orders, primitive roots and cyclic groups modulo n.
- Quadratic residues, reciprocity and higher residue questions.
- Valuations and p-adic methods.
- Continued fractions and Diophantine approximation.
- Linear, quadratic and other Diophantine equations.
- Elementary combinatorial and additive number theory.

For each topic, the inventory should distinguish:

- Fully implemented and documented functionality.
- Implemented functionality requiring further mathematical review.
- Partially implemented functionality.
- Missing functionality with clear mathematical value.
- Advanced topics that should remain outside the current scope.

The inventory should examine public APIs, mathematical correctness,
tests, examples, documentation and benchmarks.

The outcome should be a prioritised list of possible future
milestones, not an automatic commitment to implement every topic.

No new implementation work is implied by this review.

### 7.9 Algebraic structures: modules and vector spaces

The existing structural algebra layer provides protocols and descriptors
for selected algebraic structures. Further abstraction should be driven
by concrete use cases in the number theory library.

Potential topics include:

- Vector spaces over $\mathbb{Q}$ and finite fields.
- Bases, dimension, linear maps, kernels and images.
- Matrices and exact linear algebra.
- Modules over rings, submodules and module homomorphisms.
- Quotient modules and finitely generated modules.
- Smith and Hermite normal forms and their applications.
- Connections between ideals, modules and class groups.

The relationship between abstract mathematical structures, concrete
number-theoretic domains and computational representations must remain
clear. This work should not become a general-purpose algebra framework
without demonstrated needs from the library.

### 7.10 Local number theory and p-adic arithmetic

A possible future direction is the implementation of local fields,
starting with the p-adic integers and p-adic numbers.

Topics include:

- The p-adic valuation and absolute value.
- Arithmetic modulo powers of a prime.
- Finite-precision representations of p-adic integers and numbers.
- Hensel lifting and p-adic root finding.
- p-adic convergence and selected power series.
- Extensions of p-adic fields.

The mathematical model must make precision and truncation explicit.
This area should be developed as a distinct domain rather than folded
into ordinary rational or integer arithmetic.

### 7.11 Global fields, adeles and ideles

Adelic mathematics depends on a sound treatment of completions and
local fields. It should therefore follow, rather than precede, the
development of the relevant local arithmetic.

Potential topics include:

- Completions of number fields.
- Archimedean and non-archimedean places.
- Restricted products of local fields.
- The adele ring and idele group.
- Connections between local and global arithmetic.

This is a long-term mathematical direction, not an immediate
implementation milestone.

### 7.12 Documentation and interactive mathematical handbook

The documentation should progressively develop into a coherent
mathematical handbook accompanying the library.

The work should include:

- Splitting the mathematical foundations document into a concise
  introduction and an index linking to focused topic documents.
- A systematic review of older documentation for mathematical
  correctness, completeness and consistency with the public API.
- Consistent Markdown mathematics and reliable MathJax rendering.
- More complete explanations, derivations and proofs where appropriate.
- Practical computational examples linked to the implemented API.
- Exercises with executable Python verification.
- Clear distinctions between mathematical theory, implementation
  details, limitations and future directions.

Documentation review should be systematic, but should not require
unnecessary rewriting of material that is already correct and clear.

### 7.13 Inventory of the existing library and architecture

Before selecting the next substantial implementation milestone, the
existing library must undergo a systematic inventory. This is the
immediate next development activity after this project-plan update.

The inventory should cover:

- Source modules, package boundaries and dependencies.
- Public APIs and the mathematical functionality they expose.
- Mathematical definitions, algorithms, assumptions and limitations.
- Tests, including the mathematical properties and edge cases they verify.
- Practical examples and benchmark coverage.
- Documentation completeness, mathematical accuracy and consistency
  with the implementation.
- Existing abstractions and their actual use across the codebase.

The architectural review should evaluate whether the current source
layout remains suitable as the library grows. Possible areas of
separation include:

- `arithmetic`: concrete number-theoretic algorithms and operations.
- `algebra`: structures such as groups, rings, fields, modules and
  vector spaces.
- `local_fields`: p-adic and other local-field arithmetic.
- `global_fields`: general number fields, completions, adeles and ideles.
- `analytic`: analytic number-theoretic methods.
- `computational`: shared exact algorithms and computational utilities.

This is a conceptual target for evaluation, not a prescribed directory
layout. Package boundaries should follow mathematical responsibilities
and real dependencies. Avoid duplicate abstractions, premature
generalisation and large-scale restructuring without demonstrated need.

For each inventoried area, record:

- What is implemented and publicly accessible.
- What is mathematically verified by tests or independent comparisons.
- What is documented and demonstrated by practical examples.
- What is incomplete, uncertain or missing.
- Which improvements would provide the greatest mathematical value.

The inventory should produce a prioritised report and concrete
recommendations for the next milestones. It must not automatically
commit the project to implementing every identified topic.

No major refactoring or new general-purpose abstraction should begin
before the inventory has been reviewed and the next work item agreed.

## 8. How milestones are selected

After each substantial milestone:

1. Review mathematical correctness and software quality.
2. Review what the new functionality makes possible.
3. Identify gaps and dependencies.
4. Discuss possible next directions.
5. Agree on the next milestone.

The roadmap should evolve with the mathematics and the implementation.
No future direction is automatically committed merely because it
appears in this document.

## 9. Repository documentation map

The docs directory contains topic-specific documentation.
Important current documents include:

- `mathematical_foundations.md` — consolidated theoretical background.
- `benchmarks.md` — performance measurements and methodology.
- `diophantine.md` and `pell.md` — Diophantine equations.
- `quadratic_fields.md` — quadratic number fields.
- `cyclotomic_fields.md` — cyclotomic polynomials and fields.
- `factorisation.md` and `primality.md` — prime factorisation and
  primality.
- `jacobi.md`, `legendre.md` and `carmichael.md` — related arithmetic
  theory.

The remaining topic documents describe the corresponding modules
and mathematical foundations. This project plan describes the
overall direction rather than replacing those documents.

## 10. Mathematical references

The following references provide theoretical and computational
foundations for the library. They support mathematical development,
algorithm design, implementation reviews and practical exercises.

The list is a working bibliography, not a prescribed reading order.
References may be added as new topics are selected.

### 10.1 Elementary number theory

- Burton, D. M. *Elementary Number Theory*. 7th edition.
  McGraw-Hill, 2011.
- Rosen, K. H. *Elementary Number Theory*. 7th edition.
  Pearson, 2023.
- Hardy, G. H. and Wright, E. M. *An Introduction to the Theory
  of Numbers*. 6th edition. Oxford University Press, 2008.

These references cover divisibility, prime numbers, congruences,
arithmetic functions, primitive roots, quadratic reciprocity,
continued fractions and Diophantine equations.

### 10.2 From elementary to modern number theory

- Ireland, K. and Rosen, M. *A Classical Introduction to Modern
  Number Theory*. 2nd edition. Graduate Texts in Mathematics 84.
  Springer, 1990.

This reference bridges elementary number theory and more advanced
algebraic and analytic methods.

### 10.3 Algebraic number theory

- Stewart, I. and Tall, D. *Algebraic Number Theory and Fermat's Last
  Theorem*. 5th edition. CRC Press, 2025.
- Neukirch, J. *Algebraic Number Theory*. Springer, 1999.
- Milne, J. S. *Algebraic Number Theory*. Online course notes,
  version 3.08.
  https://www.jmilne.org/math/CourseNotes/ANT.html

These references support the study of algebraic number fields,
rings of integers, ideals, units, extensions and class groups.

### 10.4 Computational and algorithmic number theory

- Cohen, H. *A Course in Computational Algebraic Number Theory*.
  Graduate Texts in Mathematics 138. Springer, 1993.
- Bach, E. and Shallit, J. *Algorithmic Number Theory, Volume 1:
  Efficient Algorithms*. MIT Press, 1996.
- Crandall, R. and Pomerance, C. *Prime Numbers: A Computational
  Perspective*. 2nd edition. Springer, 2005.

These references are particularly relevant to exact algorithms,
integer and polynomial arithmetic, primality testing, factorisation,
algorithm analysis and computational algebraic number theory.

### 10.5 Quadratic forms and class groups

- Buell, D. A. *Binary Quadratic Forms: Classical Theory and Modern
  Computations*. Springer, 1989.
- Cox, D. A. *Primes of the Form x² + ny²: Fermat, Class Field Theory,
  and Complex Multiplication*. 2nd edition. Wiley, 2013.

These references support binary quadratic forms, reduction,
composition, class groups, genus theory and representation of primes.

### 10.6 Analytic number theory

- Apostol, T. M. *Introduction to Analytic Number Theory*.
  Springer, 1976.

This reference supports arithmetic functions, Dirichlet series,
Euler products, prime distribution and zeta- and L-functions.

### 10.7 Use of references

Mathematical documentation and substantial implementation milestones
should cite relevant references where appropriate.

The project should distinguish between:

- The mathematical theorem or algorithm described in a reference.
- The conventions and representation choices adopted by this library.
- The implementation and its independently tested properties.

References should guide mathematical reasoning and algorithm design.
They do not replace proofs, correctness arguments, tests or independent
verification of the library's implementations.
