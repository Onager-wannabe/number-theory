"""Benchmark the divisor-counting function against SymPy."""

import platform
from statistics import median
from time import perf_counter

import sympy
from sympy import divisor_count, sieve

from number_theory import tau


def measure(function, n: int, repeats: int = 5) -> float:
    """Return the median execution time in milliseconds."""
    timings = []

    for _ in range(repeats):
        start = perf_counter()
        function(n)
        timings.append((perf_counter() - start) * 1000)

    return median(timings)


def measure_sympy(n: int, repeats: int = 5) -> float:
    """Measure SymPy after clearing its prime sieve cache."""
    timings = []

    for _ in range(repeats):
        sieve._reset()
        start = perf_counter()
        divisor_count(n)
        timings.append((perf_counter() - start) * 1000)

    return median(timings)


def main() -> None:
    values = [
        999,
        999_983,
        1_000_036_000_099,
        1_000_000_007,
    ]

    print("Divisor-counting function benchmark")
    print("===================================")
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: median of 5 repetitions; 1 call per repetition. "
        "SymPy's prime sieve is reset before each measurement."
    )
    print("Timings are specific to this environment and these inputs.")
    print()
    print(f"{'n':>16} {'Our (ms)':>12} {'SymPy (ms)':>12} {'Speedup':>10}")

    for n in values:
        our_result = tau(n)
        sympy_result = int(divisor_count(n))
        assert our_result == sympy_result

        our_time = measure(tau, n)
        sympy_time = measure_sympy(n)
        speedup = sympy_time / our_time

        print(f"{n:>16} {our_time:>12.4f} {sympy_time:>12.4f} {speedup:>9.2f}x")


if __name__ == "__main__":
    main()
