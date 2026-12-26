"""Benchmark modular inverse implementations."""

import platform
from math import gcd
from statistics import median
from timeit import repeat

from number_theory import mod_inverse

CASES = {
    "Small": (17, 43),
    "Medium": (10**50 + 3, 10**25 + 7),
    "Large": (10**200 + 3, 10**100 + 7),
    "Very large": (10**1000 + 3, 10**500 + 7),
}


def benchmark(function, a: int, modulus: int, number: int) -> float:
    """Return median execution time in microseconds per call."""
    timings = repeat(
        lambda: function(a, modulus),
        repeat=5,
        number=number,
    )
    return median(timings) / number * 1_000_000


def main() -> None:
    """Run modular inverse benchmarks."""
    print("Modular inverse benchmark")
    print("-" * 75)
    print(f"Python version: {platform.python_version()}")
    print("Reference: Python's built-in modular pow.")
    print("Measurement: median of 5 repetitions; call count depends on input size.")
    print("Timings are specific to this environment and these inputs.")
    print()
    print(
        f"{'Input':<15}"
        f"{'Our algorithm (µs)':>22}"
        f"{'Python pow (µs)':>20}"
        f"{'Relative':>15}"
    )
    print("-" * 75)

    for name, (a, modulus) in CASES.items():
        assert gcd(a, modulus) == 1

        expected = pow(a, -1, modulus)
        assert mod_inverse(a, modulus) == expected

        number = 10_000 if name == "Small" else 1_000

        our_time = benchmark(mod_inverse, a, modulus, number)
        python_time = benchmark(
            lambda x, m: pow(x, -1, m),
            a,
            modulus,
            number,
        )

        ratio = our_time / python_time

        print(f"{name:<15}{our_time:>22.4f}{python_time:>20.4f}{ratio:>14.2f}x")


if __name__ == "__main__":
    main()
