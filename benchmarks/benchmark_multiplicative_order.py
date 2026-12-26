"""Benchmark multiplicative orders and primitive-root enumeration."""

import platform
from math import gcd
from statistics import median
from timeit import repeat

import sympy
from sympy.ntheory import n_order as sympy_n_order
from sympy.ntheory import primitive_root as sympy_primitive_root

from number_theory import multiplicative_order, primitive_roots


def naive_multiplicative_order(a: int, modulus: int) -> int:
    """Calculate multiplicative order by testing consecutive exponents."""
    if modulus < 2:
        raise ValueError("modulus must be at least 2.")

    if gcd(a, modulus) != 1:
        raise ValueError("a and modulus must be coprime.")

    exponent = 1

    while pow(a, exponent, modulus) != 1:
        exponent += 1

    return exponent


def sympy_primitive_roots(modulus: int) -> list[int]:
    """Enumerate primitive roots using SymPy's primitive_root."""
    generator = sympy_primitive_root(modulus)
    if generator is None:
        return []

    phi = modulus - 1
    return [
        pow(generator, exponent, modulus)
        for exponent in range(1, phi + 1)
        if gcd(exponent, phi) == 1
    ]


def measure(function, number: int, repetitions: int = 5) -> float:
    """Return median execution time per call in milliseconds."""
    timings = repeat(function, number=number, repeat=repetitions)
    return median(timings) * 1000 / number


def benchmark_multiplicative_order() -> None:
    """Compare optimised, naive and SymPy multiplicative-order algorithms."""
    print("MULTIPLICATIVE ORDER BENCHMARK")
    print("=" * 94)
    print(
        f"{'Modulus':>10} {'Order':>10} {'Our (ms)':>14} "
        f"{'SymPy (ms)':>14} {'Naive (ms)':>14} {'SymPy speed-up':>16}"
    )
    print("-" * 94)

    moduli = [101, 1009, 10007, 100003]

    for modulus in moduli:
        a = 2
        expected = multiplicative_order(a, modulus)

        our_time = measure(
            lambda a=a, modulus=modulus: multiplicative_order(a, modulus),
            number=500,
        )
        sympy_time = measure(
            lambda a=a, modulus=modulus: sympy_n_order(a, modulus),
            number=500,
        )
        naive_time = measure(
            lambda a=a, modulus=modulus: naive_multiplicative_order(a, modulus),
            number=100,
        )

        assert sympy_n_order(a, modulus) == expected
        assert naive_multiplicative_order(a, modulus) == expected

        speed_up = sympy_time / our_time

        print(
            f"{modulus:10d} {expected:10d} {our_time:14.6f} "
            f"{sympy_time:14.6f} {naive_time:14.6f} {speed_up:15.2f}x"
        )


def benchmark_primitive_roots() -> None:
    """Compare primitive-root enumeration and single-root discovery."""
    print("\nPRIMITIVE ROOT ENUMERATION BENCHMARK")
    print("=" * 88)
    print(
        f"{'Modulus':>10} {'Root count':>12} {'Our (ms)':>14} "
        f"{'SymPy enumeration (ms)':>24} {'SymPy single root (ms)':>24}"
    )
    print("-" * 88)

    moduli = [101, 257, 1009, 10007, 100003]

    for modulus in moduli:
        our_roots = primitive_roots(modulus)
        sympy_roots = sympy_primitive_roots(modulus)

        assert set(our_roots) == set(sympy_roots)

        our_time = measure(
            lambda modulus=modulus: primitive_roots(modulus),
            number=3,
        )
        sympy_enumeration_time = measure(
            lambda modulus=modulus: sympy_primitive_roots(modulus),
            number=3,
        )
        sympy_single_time = measure(
            lambda modulus=modulus: sympy_primitive_root(modulus),
            number=3,
        )

        print(
            f"{modulus:10d} {len(our_roots):12d} {our_time:14.6f} "
            f"{sympy_enumeration_time:24.6f} {sympy_single_time:24.6f}"
        )


def main() -> None:
    """Run all benchmarks."""
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: median of 5 repetitions. Multiplicative "
        "order uses 500 calls for optimised and SymPy methods, "
        "100 for the naive method; primitive-root benchmarks "
        "use 3 calls per method. Times are per call in ms."
    )
    print("Timings are specific to this environment and these inputs.")
    print()
    benchmark_multiplicative_order()
    benchmark_primitive_roots()


if __name__ == "__main__":
    main()
