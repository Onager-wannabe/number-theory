"""Benchmark modular exponentiation implementations."""

import platform
from statistics import median
from timeit import repeat

from number_theory import modular_pow

CASES = {
    "Small": (17, 43, 101, 10_000),
    "Medium": (10**50 + 3, 10**25 + 7, 10**30 + 151, 2_000),
    "Large": (10**200 + 3, 10**100 + 7, 10**150 + 87, 500),
    "Very large": (10**1000 + 3, 10**500 + 7, 10**750 + 151, 50),
}


def benchmark(function, base, exponent, modulus, number):
    """Return the median execution time in microseconds per call."""
    timings = repeat(
        lambda: function(base, exponent, modulus),
        repeat=5,
        number=number,
    )
    return median(timings) / number * 1_000_000


def main():
    """Run modular exponentiation benchmarks."""
    print(f"Python version: {platform.python_version()}")
    print("Reference: Python's built-in pow.")
    print("Measurement: median of 5 repetitions; call count depends on input size.")
    print("Timings are specific to this environment and these inputs.")
    print()
    print(
        f"{'Input':<12}"
        f"{'Our algorithm (µs)':>22}"
        f"{'Python pow (µs)':>20}"
        f"{'Relative slowdown':>22}"
    )
    print("-" * 76)

    for name, (base, exponent, modulus, number) in CASES.items():
        our_result = modular_pow(base, exponent, modulus)
        python_result = pow(base, exponent, modulus)

        assert our_result == python_result

        our_time = benchmark(modular_pow, base, exponent, modulus, number)
        python_time = benchmark(pow, base, exponent, modulus, number)

        slowdown = our_time / python_time

        print(f"{name:<12}{our_time:>22.4f}{python_time:>20.4f}{slowdown:>19.2f}x")


if __name__ == "__main__":
    main()
