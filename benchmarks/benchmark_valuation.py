"""Benchmark prime-adic, factorial, and binomial valuations."""

from timeit import repeat

from number_theory import (
    binomial_valuation,
    factorial_valuation,
    p_adic_valuation,
)


def benchmark(function, *args, repetitions: int = 7) -> float:
    """Return the best average execution time in microseconds."""

    def operation():
        return function(*args)

    calibration = repeat(operation, number=1, repeat=1)[0]
    number = max(1, min(100_000, int(0.1 / calibration)))
    timings = repeat(operation, number=number, repeat=repetitions)
    return min(timings) * 1_000_000 / number


def run_benchmark(
    title: str,
    function,
    cases: list[tuple[int, ...]],
) -> None:
    """Measure execution time for increasing input sizes."""
    print(f"\n{title}")
    print("-" * len(title))
    print(f"{'Arguments':>24} {'Time (us)':>14}")

    for args in cases:
        result = function(*args)
        elapsed = benchmark(function, *args)

        print(f"{str(args):>24} {elapsed:>14.4f}  (result: {result})")


def main() -> None:
    run_benchmark(
        "Prime-adic valuation",
        p_adic_valuation,
        [
            (2**100 * 1000003, 2),
            (3**1000 * 1000003, 3),
            (5**5000 * 1000003, 5),
            (2**10000 * 1000003, 2),
        ],
    )

    run_benchmark(
        "Factorial valuation",
        factorial_valuation,
        [
            (1000, 2),
            (100000, 2),
            (10000000, 2),
            (1000000000, 2),
        ],
    )

    run_benchmark(
        "Binomial valuation",
        binomial_valuation,
        [
            (1000, 500, 2),
            (100000, 50000, 2),
            (10000000, 5000000, 2),
            (1000000000, 500000000, 2),
        ],
    )


if __name__ == "__main__":
    main()
