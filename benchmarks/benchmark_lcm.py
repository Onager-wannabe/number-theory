"""Benchmark LCM implementations."""

import platform
from math import lcm as math_lcm
from statistics import median
from timeit import repeat

from number_theory import lcm

CASES = {
    "Small": (252, 105),
    "Medium": (10**50 + 1, 10**25 + 1),
    "Large": (10**200 + 1, 10**100 + 1),
    "Very large": (10**1000 + 1, 10**500 + 1),
}


def benchmark(function, a: int, b: int, number: int) -> float:
    """Return median execution time in microseconds per call."""
    timings = repeat(
        lambda: function(a, b),
        repeat=5,
        number=number,
    )
    return median(timings) / number * 1_000_000


def main() -> None:
    """Run LCM benchmarks."""
    print("LCM benchmark")
    print("-" * 65)
    print(f"Python version: {platform.python_version()}")
    print("Reference: Python's math.lcm.")
    print("Measurement: median of 5 repetitions; call count depends on input size.")
    print("Timings are specific to this environment and these inputs.")
    print()
    print(f"{'Input':<15}{'Our LCM (µs)':>18}{'math.lcm (µs)':>18}")
    print("-" * 65)

    for name, (a, b) in CASES.items():
        expected = math_lcm(a, b)

        assert lcm(a, b) == expected

        number = 10_000 if name == "Small" else 1_000

        our_time = benchmark(lcm, a, b, number)
        math_time = benchmark(math_lcm, a, b, number)

        print(f"{name:<15}{our_time:>18.4f}{math_time:>18.4f}")


if __name__ == "__main__":
    main()
