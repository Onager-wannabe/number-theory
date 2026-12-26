"""Benchmark the Jacobi symbol against SymPy using distinct inputs."""

import platform
from timeit import repeat

import sympy
from sympy.core.cache import clear_cache
from sympy.functions.combinatorial.numbers import jacobi_symbol as sympy_jacobi_symbol

from number_theory import jacobi_symbol

CASES = [
    (123, 999),
    (123456, 999983),
    (123456789, 1_000_036_000_099),
    (123456789, 1_000_000_007),
]

INPUTS_PER_CASE = 100
REPEATS = 7


def benchmark(
    function,
    inputs: list[tuple[int, int]],
    *,
    clear_sympy_cache: bool = False,
) -> float:
    setup = clear_cache if clear_sympy_cache else lambda: None

    timings = repeat(
        lambda: [function(a, n) for a, n in inputs],
        repeat=REPEATS,
        number=1,
        setup=setup,
    )

    return min(timings) / len(inputs) * 1000


def main() -> None:
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: minimum of 7 repetitions; 100 distinct "
        "inputs per batch; time reported per input in ms. "
        "SymPy cache cleared before each SymPy repetition."
    )
    print("Timings are specific to this environment and these inputs.")
    print()
    print(f"{'a':>12} {'n':>16} {'Our (ms)':>12} {'SymPy (ms)':>12} {'Speedup':>10}")
    print("-" * 68)

    for a, n in CASES:
        inputs = [(a + i, n) for i in range(INPUTS_PER_CASE)]

        our_time = benchmark(jacobi_symbol, inputs)
        sympy_time = benchmark(
            sympy_jacobi_symbol,
            inputs,
            clear_sympy_cache=True,
        )

        speedup = sympy_time / our_time

        print(f"{a:12d} {n:16d} {our_time:12.6f} {sympy_time:12.6f} {speedup:9.2f}x")


if __name__ == "__main__":
    main()
