"""Benchmark multiplicative orders and primitive-root enumeration."""

from math import gcd
from statistics import median
from timeit import repeat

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


def measure(function, number: int, repetitions: int = 5) -> float:
    """Return median execution time per call in milliseconds."""
    timings = repeat(function, number=number, repeat=repetitions)
    return median(timings) * 1000 / number


def benchmark_multiplicative_order() -> None:
    """Compare the optimised and naive multiplicative-order algorithms."""
    print("MULTIPLICATIVE ORDER BENCHMARK")
    print("=" * 76)
    print(
        f"{'Modulus':>10} {'Order':>10} "
        f"{'Optimised (ms)':>18} {'Naive (ms)':>15} {'Speed-up':>12}"
    )
    print("-" * 76)

    moduli = [101, 1009, 10007, 100003]

    for modulus in moduli:
        a = 2
        expected = multiplicative_order(a, modulus)

        optimised_time = measure(
            lambda a=a, modulus=modulus: multiplicative_order(a, modulus),
            number=500,
        )
        naive_time = measure(
            lambda a=a, modulus=modulus: naive_multiplicative_order(a, modulus),
            number=100,
        )

        assert naive_multiplicative_order(a, modulus) == expected

        speed_up = naive_time / optimised_time

        print(
            f"{modulus:10d} {expected:10d} "
            f"{optimised_time:18.6f} {naive_time:15.6f} "
            f"{speed_up:11.2f}x"
        )


def benchmark_primitive_roots() -> None:
    """Measure primitive-root enumeration for increasing prime moduli."""
    print("\nPRIMITIVE ROOT ENUMERATION BENCHMARK")
    print("=" * 60)
    print(f"{'Modulus':>10} {'Root count':>12} {'Time (ms)':>15}")
    print("-" * 60)

    moduli = [101, 257, 1009, 10007, 100003]

    for modulus in moduli:
        roots = primitive_roots(modulus)

        execution_time = measure(
            lambda modulus=modulus: primitive_roots(modulus),
            number=3,
        )

        print(f"{modulus:10d} {len(roots):12d} {execution_time:15.6f}")


def main() -> None:
    """Run all benchmarks."""
    benchmark_multiplicative_order()
    benchmark_primitive_roots()


if __name__ == "__main__":
    main()
