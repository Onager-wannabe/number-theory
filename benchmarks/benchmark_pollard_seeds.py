"""Benchmark reproducible starting parameters for Pollard-Brent."""

import platform
from math import gcd
from random import Random
from timeit import repeat

NUMBERS = (
    1_000_003 * 1_000_033,
    10_000_019 * 10_000_079,
    32_416_190_071 * 32_416_187_567,
)

SEEDS = (0, 1, 2, 3, 4, 42, 12345, 2026, 65537)


def pollard_with_parameters(
    n: int,
    y: int,
    c: int,
    block_size: int = 128,
    max_steps: int = 2_000_000,
) -> int | None:
    """Return a non-trivial factor, or None if the attempt fails."""
    g = 1
    r = 1
    steps = 0
    x = 0
    ys = 0

    while g == 1 and steps < max_steps:
        x = y

        for _ in range(min(r, max_steps - steps)):
            y = (y * y + c) % n
            steps += 1

        k = 0
        while k < r and g == 1 and steps < max_steps:
            ys = y
            q = 1
            limit = min(block_size, r - k, max_steps - steps)

            for _ in range(limit):
                y = (y * y + c) % n
                q = q * abs(x - y) % n
                steps += 1

            g = gcd(q, n)
            k += limit

        r *= 2

    if g == n:
        while steps < max_steps:
            ys = (ys * ys + c) % n
            g = gcd(abs(x - ys), n)
            steps += 1

            if g > 1:
                break

    if 1 < g < n:
        return g

    return None


def run_seed(n: int, seed: int) -> int | None:
    """Run exactly one Pollard-Brent attempt for a given seed."""
    rng = Random(seed)
    y = rng.randrange(1, n)
    c = rng.randrange(1, n)
    return pollard_with_parameters(n, y, c)


def main() -> None:
    print(f"Python: {platform.python_version()}")
    print("Method: best of 5 repetitions; one call per repetition; results in ms.")
    print("Each seed deterministically generates its starting parameters.")
    print("Failed attempts are reported without a timing.")
    for n in NUMBERS:
        print(f"\nNumber: {n:,} ({n.bit_length()} bits)")
        print(f"{'Seed':>8} {'Time (ms)':>12} {'Result':>12}")
        print("-" * 36)

        for seed in SEEDS:
            result = run_seed(n, seed)

            if result is None:
                print(f"{seed:>8} {'—':>12} {'Failed':>12}")
                continue

            assert 1 < result < n
            assert n % result == 0

            elapsed = (
                min(
                    repeat(
                        lambda n=n, seed=seed: run_seed(n, seed),
                        number=1,
                        repeat=5,
                    )
                )
                * 1000
            )

            print(f"{seed:>8} {elapsed:>12.4f} {'Success':>12}")


if __name__ == "__main__":
    main()
