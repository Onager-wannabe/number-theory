"""Benchmark the generalised Chinese Remainder Theorem."""

import platform
from math import lcm
from statistics import median
from timeit import repeat

import sympy
from sympy import primerange
from sympy.ntheory.modular import crt

from number_theory import chinese_remainder_theorem


def measure(function, number: int, repetitions: int = 5) -> float:
    """Return median execution time per call in milliseconds."""
    timings = repeat(function, number=number, repeat=repetitions)
    return median(timings) * 1000 / number


def verify_results(remainders: list[int], moduli: list[int]) -> None:
    """Verify that both implementations return equivalent solutions."""
    our_solution, our_modulus = chinese_remainder_theorem(remainders, moduli)
    sympy_solution, sympy_modulus = crt(moduli, remainders)

    assert sympy_solution is not None
    assert our_modulus == lcm(*moduli)
    assert our_modulus == int(sympy_modulus)
    assert our_solution % our_modulus == int(sympy_solution) % our_modulus


def benchmark_case(
    name: str,
    remainders: list[int],
    moduli: list[int],
    number: int = 500,
) -> None:
    """Compare our implementation with SymPy."""
    verify_results(remainders, moduli)

    our_time = measure(
        lambda: chinese_remainder_theorem(remainders, moduli),
        number=number,
    )
    sympy_time = measure(
        lambda: crt(moduli, remainders),
        number=number,
    )

    speed_up = sympy_time / our_time

    print(
        f"{name:<20} {len(moduli):>8} "
        f"{our_time:>15.6f} {sympy_time:>15.6f} "
        f"{speed_up:>11.2f}x"
    )


def print_header() -> None:
    """Print the benchmark table header."""
    print(
        f"{'Case':<20} {'Count':>8} "
        f"{'Our (ms)':>15} {'SymPy (ms)':>15} {'Speed-up':>12}"
    )
    print("-" * 82)


def benchmark_coprime() -> None:
    """Benchmark systems with pairwise coprime moduli."""
    print("\nPAIRWISE COPRIME MODULI")
    print("=" * 82)
    print_header()

    cases = [
        ("Small", [2, 3, 5, 7], [101, 103, 107, 109]),
        (
            "Medium",
            [i % 100 for i in range(10)],
            [101, 103, 107, 109, 113, 127, 131, 137, 139, 149],
        ),
        (
            "Large",
            [i % 1000 for i in range(20)],
            [
                101,
                103,
                107,
                109,
                113,
                127,
                131,
                137,
                139,
                149,
                151,
                157,
                163,
                167,
                173,
                179,
                181,
                191,
                193,
                197,
            ],
        ),
    ]

    for name, remainders, moduli in cases:
        benchmark_case(name, remainders, moduli)


def benchmark_non_coprime() -> None:
    """Benchmark consistent systems with non-coprime moduli."""
    print("\nNON-COPRIME MODULI")
    print("=" * 82)
    print_header()

    cases = [
        ("Small", [2, 5, 8], [6, 9, 12]),
        ("Medium", [2, 5, 8, 11], [6, 9, 12, 15]),
        ("Large", [2, 5, 8, 11, 14], [6, 9, 12, 15, 18]),
    ]

    for name, remainders, moduli in cases:
        benchmark_case(name, remainders, moduli)


def benchmark_scaling() -> None:
    """Measure performance as the number of congruences increases."""
    print("\nSCALING WITH NUMBER OF CONGRUENCES")
    print("=" * 82)
    print_header()

    prime_moduli = list(primerange(1000, 10000))

    for count in (10, 25, 50, 100):
        moduli = prime_moduli[:count]
        remainders = [
            (17 * index + 23) % modulus for index, modulus in enumerate(moduli)
        ]

        number = 500 if count <= 25 else 100 if count == 50 else 25

        benchmark_case(
            f"{count} congruences",
            remainders,
            moduli,
            number=number,
        )


def main() -> None:
    print(f"Python: {platform.python_version()} | SymPy: {sympy.__version__}")
    print("Method: median of 5 repetitions; 500 calls per measurement by default,")
    print("with fewer calls for larger scaling cases; results in ms per call.")
    print("Correctness is checked before timing; setup is excluded.")
    """Run all CRT benchmarks."""
    print("GENERALISED CHINESE REMAINDER THEOREM BENCHMARK")
    print("=" * 82)

    benchmark_coprime()
    benchmark_non_coprime()
    benchmark_scaling()


if __name__ == "__main__":
    main()
