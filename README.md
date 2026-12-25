# Number Theory Library

A Python library for computational number theory.

## Project goals

The purpose of this project is to develop a modular
Python library implementing mathematical algorithms
from elementary and advanced number theory.

The project emphasises:

- Mathematical correctness
- Independent algorithm implementations
- Computational efficiency
- Extensive testing
- Algorithm analysis and benchmarking
- Mathematical documentation

## Implemented functionality

The arithmetic module currently includes:

- Greatest common divisors and the extended Euclidean algorithm
- Least common multiples
- Modular inverses and modular exponentiation
- Prime factorisation and primality testing
- Sieve of Eratosthenes
- Generalised Chinese Remainder Theorem
- Euler's totient and Carmichael's lambda functions
- Carmichael number detection
- Möbius, divisor-count and divisor-sum functions
- Legendre and Jacobi symbols
- Multiplicative orders and primitive roots
- Linear Diophantine equations and Pell equations
- Quadratic fields: discriminants, integral bases, conjugation, trace and norm
- Cyclotomic polynomials and fields: exact construction, irreducibility and arithmetic in quotient fields

## Documentation

- [Mathematical Foundations](docs/mathematical_foundations.md) — mathematical definitions, theorems, derivations and proofs.
- [Benchmark Results](docs/benchmarks.md) — benchmark methodology, measured results and performance analysis.
- [Cyclotomic Polynomials and Fields](docs/cyclotomic_fields.md) — roots of unity, irreducibility and exact arithmetic in cyclotomic fields.

## Examples

The `examples/` directory contains standalone programs demonstrating the library functionality. Run an example from the repository root:

```bash
python examples/euclidean_algorithm_example.py
```

The examples are organised by mathematical topic:

- **Arithmetic and divisibility:** `euclidean_algorithm_example.py`, `valuation_example.py`, `divisor_count_example.py`, `divisor_sum_example.py`, `mobius_example.py` and `totient_example.py`.
- **Primes and factorisation:** `sieve_example.py`, `factorisation_example.py`, `integer_properties_example.py`, `carmichael_example.py`, `carmichael_number_example.py` and `solovay_strassen_example.py`.
- **Modular arithmetic:** `modular_arithmetic_example.py`, `chinese_remainder_example.py`, `jacobi_example.py`, `legendre_example.py` and `multiplicative_order_example.py`.
- **Diophantine equations and algebraic number theory:** `diophantine_equations_example.py`, `quadratic_field_example.py`, `cyclotomic_polynomial_example.py` and `cyclotomic_field_example.py`.

Related mathematical documentation:

- [Diophantine equations](docs/diophantine.md)
- [Pell equations](docs/pell.md)
- [Quadratic fields](docs/quadratic_fields.md)

## Planned topics

### Elementary Number Theory
- Divisibility
- Greatest Common Divisor
- Extended Euclidean Algorithm
- Prime numbers
- Integer factorisation
- Modular arithmetic
- Congruences

### Algebraic Number Theory
- Algebraic integers
- Number fields
- Ideals
- Class groups

### Analytic Number Theory
- Arithmetic functions
- Dirichlet series
- Riemann zeta function
- Prime number theory

## Development environment

- Python 3.14+
- pytest
- pytest-cov
- Ruff

## Installation

```bash
git clone <repository-url>
cd number_theory

python3 -m venv .venv
source .venv/bin/activate

python -m pip install -e ".[dev]"
```

## Testing

```bash
pytest
```

## Licence

MIT
