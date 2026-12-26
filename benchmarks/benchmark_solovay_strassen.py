"""Benchmark Miller-Rabin and Solovay-Strassen primality testing."""

import platform
from statistics import median
from timeit import repeat

import sympy
from sympy import isprime as sympy_isprime

from number_theory import (
    is_probable_prime,
    is_probable_prime_solovay_strassen,
)

ROUNDS = 40
REPEATS = 5

CASES = {
    "127-bit prime": (2**127 - 1, 10),
    "Large composite": ((2**61 - 1) * (2**31 - 1), 10),
}


def benchmark(function, n: int, number: int) -> float:
    """Return the median execution time in microseconds per call."""
    timings = repeat(
        lambda: function(n, rounds=ROUNDS),
        repeat=REPEATS,
        number=number,
    )
    return median(timings) / number * 1_000_000


def main() -> None:
    """Compare the two probabilistic primality tests."""
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print(
        "Measurement: median of 5 repetitions; call count "
        "is specified per case; time reported per call in µs. "
        f"Both probabilistic tests use {ROUNDS} rounds."
    )
    print("Timings are specific to this environment and these inputs.")
    print()
    print(f"Probabilistic primality testing ({ROUNDS} rounds)")
    print(
        f"{'Input':<20}"
        f"{'Miller-Rabin (µs)':>20}"
        f"{'Solovay-Strassen (µs)':>24}"
        f"{'SymPy (µs)':>14}"
    )
    print("-" * 80)

    for name, (n, number) in CASES.items():
        reference = sympy_isprime(n)

        miller_rabin_result = is_probable_prime(n, rounds=ROUNDS)
        solovay_strassen_result = is_probable_prime_solovay_strassen(
            n,
            rounds=ROUNDS,
        )

        assert miller_rabin_result == reference
        assert solovay_strassen_result == reference

        miller_rabin_time = benchmark(is_probable_prime, n, number)
        solovay_strassen_time = benchmark(
            is_probable_prime_solovay_strassen,
            n,
            number,
        )

        sympy_time = (
            median(
                repeat(
                    lambda n=n: sympy_isprime(n),
                    repeat=REPEATS,
                    number=number,
                )
            )
            / number
            * 1_000_000
        )

        print(
            f"{name:<20}"
            f"{miller_rabin_time:>20.4f}"
            f"{solovay_strassen_time:>24.4f}"
            f"{sympy_time:>14.4f}"
        )


if __name__ == "__main__":
    main()
