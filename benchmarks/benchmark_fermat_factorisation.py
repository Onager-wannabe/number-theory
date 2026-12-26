"""Benchmark bounded Fermat factorisation against Pollard-Brent."""

import platform
from math import isqrt
from timeit import repeat

from number_theory.arithmetic.factorisation import _pollard_brent

NUMBERS = (
    1_000_003 * 1_000_033,
    10_000_019 * 10_000_079,
    100_003 * 100_000_007,
    32_416_190_071 * 32_416_187_567,
)

ITERATION_LIMITS = (10, 100, 1_000, 10_000)


def fermat_factorisation(n: int, max_iterations: int) -> int | None:
    """Find a non-trivial factor using bounded Fermat factorisation."""
    if n < 2:
        return None

    if n % 2 == 0:
        return 2

    a = isqrt(n)

    if a * a < n:
        a += 1

    for _ in range(max_iterations):
        difference = a * a - n
        b = isqrt(difference)

        if b * b == difference:
            factor = a - b

            if 1 < factor < n:
                return factor

        a += 1

    return None


def benchmark(function) -> float:
    """Return the best execution time in milliseconds."""
    return min(repeat(function, number=1, repeat=7)) * 1000


def main() -> None:
    print(f"Python: {platform.python_version()}")
    print("Method: best of 7 repetitions; one call per repetition; results in ms.")
    print("Fermat iteration limits are tested separately; setup is excluded.")
    print("Bounded Fermat factorisation vs Pollard-Brent")
    print("==============================================")

    for n in NUMBERS:
        brent_time = benchmark(lambda n=n: _pollard_brent(n))

        print(f"\nNumber: {n:,} ({n.bit_length()} bits)")
        print(f"Pollard-Brent: {brent_time:.4f} ms")
        print(
            f"{'Iterations':>12} {'Fermat (ms)':>14} "
            f"{'Result':>12} {'Brent/Fermat':>14}"
        )
        print("-" * 58)

        for limit in ITERATION_LIMITS:
            factor = fermat_factorisation(n, limit)
            elapsed = benchmark(lambda n=n, limit=limit: fermat_factorisation(n, limit))

            if factor is None:
                result = "No factor"
                ratio = "—"
            else:
                assert 1 < factor < n
                assert n % factor == 0
                result = "Found"
                ratio = f"{brent_time / elapsed:.2f}x"

            print(f"{limit:>12,} {elapsed:>14.4f} {result:>12} {ratio:>14}")


if __name__ == "__main__":
    main()
