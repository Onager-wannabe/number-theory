"""Benchmark the Sieve of Eratosthenes against SymPy."""

import platform
from time import perf_counter

import sympy
from sympy import primerange

from number_theory import sieve_of_eratosthenes


def benchmark(function, limit: int, repetitions: int = 5) -> float:
    elapsed = []

    for _ in range(repetitions):
        start = perf_counter()
        function(limit)
        elapsed.append(perf_counter() - start)

    return min(elapsed)


def main() -> None:
    limits = [1_000, 10_000, 100_000, 1_000_000]

    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: minimum of 5 repetitions; 1 call per "
        "repetition. Times are reported in ms."
    )
    print("Timings are specific to this environment and these inputs.")
    print()

    print(
        f"{'Limit':>10} "
        f"{'Our sieve (ms)':>16} "
        f"{'SymPy (ms)':>14} "
        f"{'Speedup':>10} "
        f"{'Primes':>10}"
    )
    print("-" * 66)

    for limit in limits:
        our_primes = sieve_of_eratosthenes(limit)
        sympy_primes = list(primerange(2, limit + 1))

        assert our_primes == sympy_primes

        our_time = benchmark(sieve_of_eratosthenes, limit) * 1000
        sympy_time = (
            benchmark(
                lambda n: list(primerange(2, n + 1)),
                limit,
            )
            * 1000
        )

        speedup = sympy_time / our_time

        print(
            f"{limit:>10,} "
            f"{our_time:>16.3f} "
            f"{sympy_time:>14.3f} "
            f"{speedup:>9.2f}x "
            f"{len(our_primes):>10,}"
        )


if __name__ == "__main__":
    main()
