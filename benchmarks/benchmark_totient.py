"""Benchmark Euler's totient function against SymPy."""

import platform
from statistics import median
from timeit import repeat

import sympy
from sympy import totient
from sympy.core.cache import clear_cache

from number_theory import euler_totient

NUMBERS = [
    999,
    999_983,
    1_000_003 * 1_000_033,
    1_000_000_007,
    999_999_937 * 1_000_003,
]


def benchmark(
    function, number: int, repeat_count: int = 5, clear_sympy_cache: bool = False
) -> float:
    """Return the median execution time in milliseconds."""

    def run():
        if clear_sympy_cache:
            clear_cache()
        return function(number)

    timings = repeat(run, number=1, repeat=repeat_count)
    return median(timings) * 1000


def main() -> None:
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: median of 5 repetitions; 1 call per repetition. "
        "SymPy's cache is cleared before each SymPy measurement."
    )
    print("Timings are specific to this environment and these inputs.")
    print()
    print(
        f"{'Number':>22} | {'Our algorithm (ms)':>19} | "
        f"{'SymPy (ms)':>12} | {'Speedup':>10}"
    )
    print("-" * 75)

    for number in NUMBERS:
        our_result = euler_totient(number)
        sympy_result = int(totient(number))

        assert our_result == sympy_result

        our_time = benchmark(euler_totient, number)
        sympy_time = benchmark(totient, number, clear_sympy_cache=True)
        speedup = sympy_time / our_time

        print(
            f"{number:>22,} | {our_time:>19.3f} | "
            f"{sympy_time:>12.3f} | {speedup:>9.3f}x"
        )


if __name__ == "__main__":
    main()
