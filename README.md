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
- Euler's totient and Carmichael's lambda functions
- Möbius, divisor-count and divisor-sum functions
- Legendre and Jacobi symbols
- Multiplicative orders and primitive roots

## Planned topics

### Elementary Number Theory
- Divisibility
- Greatest Common Divisor
- Extended Euclidean Algorithm
- Prime numbers
- Integer factorisation
- Modular arithmetic
- Congruences
- Generalised Chinese Remainder Theorem (including non-coprime moduli)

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
