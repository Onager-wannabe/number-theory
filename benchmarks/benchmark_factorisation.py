"""Benchmark prime factorisation against SymPy."""

import platform
from timeit import repeat

import sympy
from sympy import factorint

from number_theory import prime_factorisation


def benchmark(function, number: int, repetitions: int = 5) -> float:
    """Return the best execution time in milliseconds."""
    times = repeat(
        lambda: function(number),
        number=1,
        repeat=repetitions,
    )
    return min(times) * 1000


def main() -> None:
    print(f"Python: {platform.python_version()} | SymPy: {sympy.__version__}")
    print("Method: best of 5 repetitions; one call per repetition; results in ms.")
    print("Exact factorisation results are compared before timing.")
    numbers = [
        999_999_937,
        1_000_003 * 1_000_033,
        1_000_000_007,
        9_999_991,
        999_999_937 * 1_000_003,
        10_007 * 1_000_000_007,
        100_003 * 100_000_007,
        10_000_019 * 10_000_079,
        32_416_190_071 * 32_416_187_567,
    ]

    print(
        f"{'Number':>22} | {'Our algorithm (ms)':>19} | "
        f"{'SymPy (ms)':>12} | {'Speedup':>10}"
    )
    print("-" * 75)

    for number in numbers:
        our_result = prime_factorisation(number)
        sympy_result = factorint(number)

        assert our_result == sympy_result

        our_time = benchmark(prime_factorisation, number)
        sympy_time = benchmark(factorint, number)

        speedup = sympy_time / our_time

        print(
            f"{number:>22,} | {our_time:>19.3f} | "
            f"{sympy_time:>12.3f} | {speedup:>9.3f}x"
        )


if __name__ == "__main__":
    main()
