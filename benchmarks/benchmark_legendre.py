"""Benchmark the Legendre symbol against SymPy."""

from timeit import repeat

from sympy.functions.combinatorial.numbers import (
    legendre_symbol as sympy_legendre_symbol,
)

from number_theory import legendre_symbol


def benchmark(function, a: int, p: int, number: int = 1_000) -> float:
    """Return the median execution time in milliseconds per call."""
    timings = repeat(
        lambda: function(a, p),
        number=number,
        repeat=5,
    )
    return sorted(timings)[len(timings) // 2] * 1000 / number


def main() -> None:
    cases = [
        (2, 101),
        (123, 999983),
        (123456789, 1_000_000_007),
        (123456789, 1_000_000_009),
    ]

    print(f"{'a':>12} {'p':>16} {'Ours (ms)':>12} {'SymPy (ms)':>12} {'Speedup':>10}")
    print("-" * 68)

    for a, p in cases:
        ours = benchmark(legendre_symbol, a, p)
        sympy = benchmark(sympy_legendre_symbol, a, p)
        speedup = sympy / ours

        print(f"{a:>12} {p:>16} {ours:>12.6f} {sympy:>12.6f} {speedup:>9.2f}x")


if __name__ == "__main__":
    main()
