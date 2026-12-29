# Number Theory Library

A Python library for exact computations and experimentation in elementary,
algebraic and analytic number theory.

The project combines a tested Python implementation with mathematical
documentation, practical examples and reproducible benchmarks. The emphasis
is on exact arithmetic, clearly stated mathematical results and transparent
algorithmic behaviour.

## Project goals

- Implement useful number-theoretic algorithms with exact arithmetic.
- Explain the underlying mathematics, including proofs where appropriate.
- Provide practical examples for the implemented functionality.
- Benchmark implementations against established alternatives where relevant.
- Develop the library incrementally towards algebraic and analytic number theory.

## Implemented functionality

### Elementary number theory

- Euclidean and recursive GCD algorithms, extended GCD and LCM.
- Modular inverses and modular exponentiation.
- Euler's totient function and Carmichael's lambda function.
- Divisor-counting and divisor-sum functions.
- Möbius function and prime valuations.
- Legendre and Jacobi symbols.
- Primality testing, including deterministic Miller–Rabin below the
  64-bit boundary and probable-prime tests.
- Carmichael number detection.
- Sieve of Eratosthenes.
- Integer factorisation using trial division, Fermat factorisation and
  Pollard–Brent techniques.
- Multiplicative orders and primitive roots.
- Chinese remainder theorem, including non-coprime moduli.
- Linear Diophantine equations and Pell equations.

### Algebraic number theory

- Exact construction of cyclotomic polynomials.
- Arithmetic in cyclotomic fields represented using rational coefficients.
- Polynomial reduction modulo cyclotomic polynomials.
- Galois conjugates, field traces and field norms.
- Exact polynomial resultants over the rationals using subresultants.
- Exact polynomial discriminants over the rationals.
- Exact minimal polynomials for represented elements in quadratic and
  cyclotomic fields.
- Multiplicative inverses in cyclotomic fields using the polynomial
  extended Euclidean algorithm.

The cyclotomic implementation represents elements of
$$\mathbb{Q}(\zeta_n)$$ as rational polynomials modulo the
cyclotomic polynomial $$\Phi_n$$.

The minimal-polynomial functions return exact monic polynomials over
$$\mathbb{Q}$$ as ascending tuples of rational coefficients. Their
scope is limited to elements in the implemented field representations.

## Installation

The project requires Python 3.14 or later.

Clone the repository and install the development dependencies:

- `git clone https://github.com/Onager-wannabe/number-theory.git`
- `cd number-theory`
- `python -m venv .venv`
- `source .venv/bin/activate`
- `python -m pip install -e ".[dev]"`

## Examples

The `examples/` directory contains standalone demonstrations of the public
API and selected mathematical algorithms. Examples include:

- `euclidean_algorithm_example.py`
- `carmichael_example.py`
- `carmichael_number_example.py`
- `factorisation_example.py`
- `fermat_factorisation_example.py`
- `cyclotomic_field_example.py`
- `quadratic_minimal_polynomial_example.py`
- `cyclotomic_minimal_polynomial_example.py`

Run an example from the repository root with
`python examples/fermat_factorisation_example.py`.

The examples illustrate mathematical ideas and API usage; performance
measurements belong in `benchmarks/`.

## Tests and code quality

Run the test suite and quality checks from the repository root:

- `pytest -q`
- `ruff check .`
- `ruff format --check .`
- `git diff --check`

The tests cover mathematical properties, edge cases, exact arithmetic and
the public API.

## Benchmarks

The `benchmarks/` directory contains reproducible performance experiments.
Where useful, implementations are compared with SymPy. Benchmark results
are documented in [docs/benchmarks.md](docs/benchmarks.md).

Run an individual benchmark, for example,
`python benchmarks/benchmark_cyclotomic.py`.

Benchmark timings are environment-dependent and should be interpreted as
experimental measurements rather than guarantees.

## Mathematical documentation

The `docs/` directory contains mathematical background and API-related
documentation. Main topics include:

- [Mathematical foundations](docs/mathematical_foundations.md)
- [Project plan and roadmap](docs/project_plan.md)
- [Benchmark methodology and results](docs/benchmarks.md)
- [Polynomial resultants and discriminants](docs/polynomial_invariants.md)
- [Cyclotomic fields](docs/cyclotomic_fields.md)
- [Diophantine equations](docs/diophantine.md)
- [Pell equations](docs/pell.md)
- [Quadratic fields](docs/quadratic_fields.md)
- [Primality testing](docs/primality.md)
- [Integer factorisation](docs/factorisation.md)
- [Modular exponentiation](docs/modular_exponentiation.md)
- [Modular inverses](docs/modular_inverse.md)
- [Euler's totient function](docs/totient.md)
- [Carmichael's function](docs/carmichael.md)
- [Carmichael numbers](docs/carmichael_number.md)
- [Jacobi symbols](docs/jacobi.md)
- [Legendre symbols](docs/legendre.md)
- [Divisor-counting function](docs/divisor_count.md)
- [Divisor-sum function](docs/divisor_sum.md)
- [Möbius function](docs/mobius.md)
- [Prime valuations](docs/valuation.md)
- [Greatest common divisor](docs/gcd.md)
- [Least common multiple](docs/lcm.md)
- [Sieve of Eratosthenes](docs/sieve.md)
- [Exercises](docs/exercises.md)

## Roadmap

The project roadmap is maintained in
[docs/project_plan.md](docs/project_plan.md). Future work will be guided by
mathematical priorities and reviewed at each milestone. Areas of interest
include further algebraic number theory, field extensions, Diophantine
equations and analytic number theory.

The project does not aim to provide a general-purpose computer algebra
system. New functionality should have a clear mathematical purpose and
should be accompanied by suitable tests, documentation and practical
examples. Benchmarks are added where performance comparison is meaningful.

## Licence

This project is distributed under the MIT Licence.
