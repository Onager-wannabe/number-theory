"""Benchmark exact and probabilistic primality testing implementations."""

import platform
from statistics import median
from timeit import repeat

import sympy
from sympy import isprime as sympy_isprime

from number_theory import is_prime, is_probable_prime

ROUNDS = 40

EXACT_CASES = {
    "Small prime": (9_973, 1_000),
    "Small composite": (1_021_117, 1_000),
    "Medium prime": (999_983, 100),
    "Medium composite": (100_160_063, 100),
    "Large prime": (999_999_937, 20),
    "Large composite": (999_982_049, 20),
}

PROBABLE_CASES = {
    "127-bit prime": (2**127 - 1, 20),
    "Large composite": ((2**61 - 1) * (2**31 - 1), 20),
}


def benchmark(function, n, number):
    """Return the median execution time in microseconds per call."""
    timings = repeat(
        lambda: function(n),
        repeat=5,
        number=number,
    )
    return median(timings) / number * 1_000_000


def print_results(title, cases, our_function):
    """Benchmark an implementation against SymPy."""
    print(f"\n{title}")
    print(
        f"{'Input':<20}"
        f"{'Our algorithm (µs)':>22}"
        f"{'SymPy (µs)':>16}"
        f"{'Relative slowdown':>22}"
    )
    print("-" * 80)

    for name, (n, number) in cases.items():
        our_result = our_function(n)
        sympy_result = sympy_isprime(n)

        assert our_result == sympy_result

        our_time = benchmark(our_function, n, number)
        sympy_time = benchmark(sympy_isprime, n, number)

        slowdown = our_time / sympy_time

        print(f"{name:<20}{our_time:>22.4f}{sympy_time:>16.4f}{slowdown:>19.2f}x")


def main():
    """Run exact and probabilistic primality benchmarks."""
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: median of 5 repetitions; call counts "
        "vary by input size; time reported per call in µs. "
        f"Probabilistic test uses {ROUNDS} rounds."
    )
    print("Timings are specific to this environment and these inputs.")
    print()
    print_results(
        "Exact primality testing",
        EXACT_CASES,
        is_prime,
    )

    print_results(
        f"Probabilistic primality testing ({ROUNDS} rounds)",
        PROBABLE_CASES,
        lambda n: is_probable_prime(n, rounds=ROUNDS),
    )


if __name__ == "__main__":
    main()
