"""Benchmark GCD implementations."""

import math
import platform
import statistics
import timeit

from number_theory import gcd_euclidean, gcd_recursive


def benchmark(function, a: int, b: int, number: int = 10_000) -> float:
    """Return median execution time in microseconds per call."""
    timings = timeit.repeat(
        lambda: function(a, b),
        repeat=5,
        number=number,
    )

    return statistics.median(timings) / number * 1_000_000


def main() -> None:
    """Run GCD benchmarks."""
    test_cases = [
        ("Small", 252, 105),
        ("Medium", 10**50 + 1, 10**25 + 1),
        ("Large", 10**200 + 1, 10**100 + 1),
        ("Very large", 10**1000 + 1, 10**500 + 1),
    ]

    algorithms = [
        ("Euclidean", gcd_euclidean),
        ("Recursive", gcd_recursive),
        ("math.gcd", math.gcd),
    ]

    print("GCD benchmark")
    print("=" * 72)
    print(f"Python version: {platform.python_version()}")
    print("Reference: Python's math.gcd.")
    print("Measurement: median of 5 repetitions; call count depends on input size.")
    print("Timings are specific to this environment and these inputs.")
    print()
    print(f"{'Input':<15} {'Algorithm':<15} {'Time (µs)':>15}")
    print("-" * 72)

    for name, a, b in test_cases:
        results = {}

        for algorithm_name, function in algorithms:
            assert function(a, b) == math.gcd(a, b)

            number = 10_000 if name == "Small" else 1_000
            if name == "Very large":
                number = 100

            elapsed = benchmark(function, a, b, number)
            results[algorithm_name] = elapsed

            print(f"{name:<15} {algorithm_name:<15} {elapsed:>15.4f}")

        print("-" * 72)


if __name__ == "__main__":
    main()
