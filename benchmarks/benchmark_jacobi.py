"""Benchmark the Jacobi symbol against SymPy."""

from timeit import repeat

from sympy.core.cache import clear_cache
from sympy.functions.combinatorial.numbers import jacobi_symbol as sympy_jacobi_symbol

from number_theory import jacobi_symbol

CASES = [
    (123, 999),
    (123456, 999983),
    (123456789, 1_000_036_000_099),
    (123456789, 1_000_000_007),
]


def benchmark(function, a: int, n: int, *, clear_sympy_cache: bool = False) -> float:
    setup = clear_cache if clear_sympy_cache else lambda: None
    timings = repeat(
        lambda: function(a, n),
        repeat=7,
        number=100,
        setup=setup,
    )
    return min(timings) / 100 * 1000


def main() -> None:
    print(f"{'a':>12} {'n':>16} {'Our (ms)':>12} {'SymPy (ms)':>12} {'Speedup':>10}")
    print("-" * 68)

    for a, n in CASES:
        our_time = benchmark(jacobi_symbol, a, n)
        sympy_time = benchmark(
            sympy_jacobi_symbol,
            a,
            n,
            clear_sympy_cache=True,
        )
        speedup = sympy_time / our_time

        print(f"{a:12d} {n:16d} {our_time:12.6f} {sympy_time:12.6f} {speedup:9.2f}x")


if __name__ == "__main__":
    main()
