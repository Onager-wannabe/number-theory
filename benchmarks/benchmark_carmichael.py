"""Benchmark Carmichael's lambda function against SymPy."""

import platform
from timeit import repeat

import sympy
from sympy.core.cache import clear_cache
from sympy.functions.combinatorial.numbers import reduced_totient

from number_theory import carmichael_lambda


def benchmark_ours(n: int) -> float:
    """Return the average execution time in milliseconds."""
    timings = repeat(
        lambda: carmichael_lambda(n),
        number=3,
        repeat=7,
    )
    return min(timings) / 3 * 1000


def benchmark_sympy(n: int) -> float:
    """Return the average uncached SymPy execution time in milliseconds."""
    timings = repeat(
        lambda: int(reduced_totient(n)),
        setup=clear_cache,
        number=1,
        repeat=7,
    )
    return min(timings) * 1000


def main() -> None:
    values = [
        999,
        999_983,
        1_000_036_000_099,
        1_000_000_007,
    ]

    print("Carmichael's lambda function: benchmark")
    print("---------------------------------------")
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: minimum of 7 repetitions; 3 calls per library "
        "repetition and 1 uncached SymPy call per repetition."
    )
    print("Timings are specific to this environment and these inputs.")
    print()
    print(f"{'n':>16} {'Our (ms)':>12} {'SymPy (ms)':>12} {'Speedup':>10}")

    for n in values:
        assert carmichael_lambda(n) == int(reduced_totient(n))

        ours = benchmark_ours(n)
        sympy_time = benchmark_sympy(n)
        speedup = sympy_time / ours

        print(f"{n:>16} {ours:>12.4f} {sympy_time:>12.4f} {speedup:>9.2f}x")


if __name__ == "__main__":
    main()
