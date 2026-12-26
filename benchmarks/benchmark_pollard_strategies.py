"""Compare deterministic and seeded-random Pollard-Brent strategies."""

import platform
from math import gcd
from random import Random
from timeit import repeat

from number_theory.arithmetic.factorisation import (
    _is_prime_for_factorisation,
    _pollard_brent,
)

NUMBERS = (
    1_000_003 * 1_000_033,
    10_000_019 * 10_000_079,
    32_416_190_071 * 32_416_187_567,
)


def pollard_brent_random(
    n: int,
    rng: Random,
    block_size: int = 128,
    max_steps: int = 250_000,
    max_attempts: int = 10,
) -> int:
    """Return a non-trivial factor using seeded random parameters."""
    parameters = {
        "n": n,
        "block_size": block_size,
        "max_steps": max_steps,
        "max_attempts": max_attempts,
    }

    for name, value in parameters.items():
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{name} must be an integer")

    if n < 2:
        raise ValueError("n must be greater than or equal to 2")

    for name in ("block_size", "max_steps", "max_attempts"):
        if parameters[name] < 1:
            raise ValueError(f"{name} must be positive")

    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3

    attempts = 0

    while attempts < max_attempts:
        y = rng.randrange(1, n)
        c = rng.randrange(1, n)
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
            if n % g != 0:
                raise ArithmeticError("Pollard-Brent returned an invalid factor")
            return g

        attempts += 1

    raise ArithmeticError(
        f"Pollard-Brent failed to find a factor after {max_attempts} attempts"
    )


def best_time(function, repetitions: int = 5) -> float:
    """Return the best execution time in milliseconds."""
    return min(repeat(function, number=1, repeat=repetitions)) * 1000


def main() -> None:
    print(f"Python: {platform.python_version()}")
    print("Method: best of 5 repetitions; one call per repetition; results in ms.")
    print("Random strategy reports min, median and max across five seeds.")
    print("Primality checks and factor validation are reported separately.")
    print("Pollard-Brent strategy comparison")
    print("=================================")

    for n in NUMBERS:
        print(f"\nNumber: {n:,} ({n.bit_length()} bits)")

        primality_time = best_time(lambda n=n: _is_prime_for_factorisation(n))
        print(f"Primality check:       {primality_time:10.4f} ms")

        deterministic_factor = _pollard_brent(n)
        assert 1 < deterministic_factor < n
        assert n % deterministic_factor == 0

        deterministic_time = best_time(lambda n=n: _pollard_brent(n))
        print(f"Deterministic search:  {deterministic_time:10.4f} ms")

        random_times = []
        for seed in range(5):
            elapsed = best_time(
                lambda n=n, seed=seed: pollard_brent_random(n, Random(seed))
            )
            random_times.append(elapsed)

        print(
            "Seeded random search: "
            f"min={min(random_times):.4f} ms, "
            f"median={sorted(random_times)[len(random_times) // 2]:.4f} ms, "
            f"max={max(random_times):.4f} ms"
        )

        for seed in range(5):
            divisor = pollard_brent_random(n, Random(seed))
            assert 1 < divisor < n
            assert n % divisor == 0


if __name__ == "__main__":
    main()
