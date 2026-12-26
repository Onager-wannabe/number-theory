"""Benchmark Pollard-Brent block sizes."""

import platform
from timeit import repeat

from number_theory.arithmetic.factorisation import _pollard_brent


def benchmark(n: int, block_size: int, repetitions: int = 5) -> float:
    """Return the best factorisation time in milliseconds."""
    timings = repeat(
        lambda: _pollard_brent(n, block_size=block_size),
        number=1,
        repeat=repetitions,
    )
    return min(timings) * 1000


def main() -> None:
    print(f"Python: {platform.python_version()}")
    print("Method: best of 5 repetitions; one call per repetition; results in ms.")
    print("Each returned divisor is checked before its timing is measured.")
    numbers = (
        1_000_036_000_099,
        1_000_002_936_999_811,
    )
    block_sizes = (32, 64, 128, 256, 512)

    print("Pollard-Brent block-size benchmark")
    print("----------------------------------")

    for n in numbers:
        print(f"\nNumber: {n:,}")
        print(f"{'Block size':>12} {'Time (ms)':>12}")
        print("-" * 25)

        for block_size in block_sizes:
            divisor = _pollard_brent(n, block_size=block_size)
            assert 1 < divisor < n
            assert n % divisor == 0
            elapsed = benchmark(n, block_size)

            print(f"{block_size:>12} {elapsed:>12.4f}")


if __name__ == "__main__":
    main()
