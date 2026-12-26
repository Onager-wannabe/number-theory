"""Benchmark the sum-of-divisors function against SymPy."""

import platform
from statistics import median
from timeit import repeat

import sympy
from sympy import divisor_sigma as sympy_sigma
from sympy.core.cache import clear_cache

from number_theory import sigma


def benchmark(function, n: int, clear_sympy: bool = False) -> float:
    """Return the median execution time in milliseconds."""
    timings = repeat(
        lambda: (clear_cache() if clear_sympy else None, function(n)),
        number=1,
        repeat=5,
    )
    return median(timings) * 1000


def main() -> None:
    numbers = [
        999,
        999_983,
        1_000_003 * 1_000_033,
        1_000_000_007,
    ]

    print("Sum-of-divisors function benchmark")
    print("==================================")
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: median of 5 repetitions; 1 call per repetition. "
        "SymPy's cache is cleared before each SymPy measurement."
    )
    print("Timings are specific to this environment and these inputs.")
    print()
    print(f"{'n':>20} {'Our (ms)':>12} {'SymPy (ms)':>12} {'Speedup':>10}")

    for n in numbers:
        our_result = sigma(n)
        sympy_result = int(sympy_sigma(n))
        assert our_result == sympy_result

        our_time = benchmark(sigma, n)
        sympy_time = benchmark(sympy_sigma, n, clear_sympy=True)
        speedup = sympy_time / our_time

        print(f"{n:>20} {our_time:>12.4f} {sympy_time:>12.4f} {speedup:>9.2f}x")


if __name__ == "__main__":
    main()
