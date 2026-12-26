"""Benchmark Pollard p-1 using a combined exponent."""

import platform
from math import gcd, isqrt, prod
from timeit import repeat

from number_theory.arithmetic.factorisation import _pollard_brent

NUMBERS = (
    1_000_003 * 1_000_033,
    10_000_019 * 10_000_079,
    100_003 * 100_000_007,
    32_416_190_071 * 32_416_187_567,
)

BOUNDS = (100, 1_000, 10_000, 100_000)
BASES = (2, 3, 5, 7, 11)


def prime_powers_up_to(limit: int) -> list[int]:
    """Return the largest power of each prime not exceeding limit."""
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"

    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = b"\x00" * (((limit - p * p) // p) + 1)

    powers = []

    for p, is_prime in enumerate(sieve):
        if not is_prime:
            continue

        power = p
        while power * p <= limit:
            power *= p
        powers.append(power)

    return powers


def pollard_p_minus_1(
    n: int,
    exponent: int,
    base: int,
) -> int | None:
    """Try Pollard p-1 stage 1 with one modular exponentiation."""
    if n % 2 == 0:
        return 2

    a = pow(base, exponent, n)
    divisor = gcd(a - 1, n)

    if 1 < divisor < n:
        return divisor

    return None


def benchmark(function) -> float:
    """Return the best execution time in milliseconds."""
    return min(repeat(function, number=1, repeat=7)) * 1000


def main() -> None:
    print(f"Python: {platform.python_version()}")
    print("Method: best of 7 repetitions; one call per repetition; results in ms.")
    print("Prime-power exponents are prepared outside the timed calls.")
    print("The best successful base is reported for each bound.")
    print("Pollard p-1: combined exponent vs Pollard-Brent")
    print("================================================")

    for n in NUMBERS:
        print(f"\nNumber: {n:,} ({n.bit_length()} bits)")
        brent_time = benchmark(lambda n=n: _pollard_brent(n))
        print(f"Pollard-Brent: {brent_time:.4f} ms")
        print(f"{'Bound':>9} {'p-1 (ms)':>12} {'Brent/p-1':>12} {'Result':>12}")
        print("-" * 49)

        for bound in BOUNDS:
            exponent = prod(prime_powers_up_to(bound))
            best_time = float("inf")
            best_factor = None

            for base in BASES:
                factor = pollard_p_minus_1(n, exponent, base)
                elapsed = benchmark(
                    lambda n=n, exponent=exponent, base=base: pollard_p_minus_1(
                        n, exponent, base
                    )
                )

                if factor is not None:
                    assert 1 < factor < n
                    assert n % factor == 0

                    if elapsed < best_time:
                        best_time = elapsed
                        best_factor = factor

            if best_factor is None:
                print(f"{bound:>9,} {'—':>12} {'—':>12} {'No factor':>12}")
            else:
                print(
                    f"{bound:>9,} {best_time:>12.4f} "
                    f"{brent_time / best_time:>11.2f}x "
                    f"{'Found':>12}"
                )


if __name__ == "__main__":
    main()
