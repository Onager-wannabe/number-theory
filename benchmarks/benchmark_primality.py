"""Benchmark primality testing implementations."""

from statistics import median
from timeit import repeat

from sympy import isprime as sympy_isprime

from number_theory import is_prime

CASES = {
    "Small prime": (9_973, 1_000),
    "Small composite": (1_021_117, 1_000),
    "Medium prime": (999_983, 100),
    "Medium composite": (100_160_063, 100),
    "Large prime": (999_999_937, 20),
    "Large composite": (999_982_049, 20),
}


def benchmark(function, n, number):
    """Return the median execution time in microseconds per call."""
    timings = repeat(
        lambda: function(n),
        repeat=5,
        number=number,
    )
    return median(timings) / number * 1_000_000


def main():
    """Run primality testing benchmarks."""
    print(
        f"{'Input':<20}"
        f"{'Our algorithm (µs)':>22}"
        f"{'SymPy (µs)':>16}"
        f"{'Relative slowdown':>22}"
    )
    print("-" * 80)

    for name, (n, number) in CASES.items():
        our_result = is_prime(n)
        sympy_result = sympy_isprime(n)

        assert our_result == sympy_result

        our_time = benchmark(is_prime, n, number)
        sympy_time = benchmark(sympy_isprime, n, number)

        slowdown = our_time / sympy_time

        print(f"{name:<20}{our_time:>22.4f}{sympy_time:>16.4f}{slowdown:>19.2f}x")


if __name__ == "__main__":
    main()
