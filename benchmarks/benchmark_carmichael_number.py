"""Benchmark Carmichael number detection against a SymPy-based reference."""

import platform
from timeit import repeat

import sympy
from sympy import factorint

from number_theory import is_carmichael_number


def is_carmichael_sympy(n: int) -> bool:
    """Test Korselt's criterion using SymPy's prime factorisation."""
    if n < 2:
        return False

    factors = factorint(n)

    if len(factors) < 2:
        return False

    if any(exponent != 1 for exponent in factors.values()):
        return False

    return all((n - 1) % (prime - 1) == 0 for prime in factors)


def benchmark(function, n: int, repetitions: int = 7) -> float:
    """Return the best execution time in milliseconds."""
    timings = repeat(
        lambda: function(n),
        number=1,
        repeat=repetitions,
    )
    return min(timings) * 1000


def main() -> None:
    numbers = [
        561,
        1105,
        41041,
        825265,
        321197185,
        341,
        5610,
        1000003 * 1000033,
    ]

    print("Carmichael number detection: benchmark")
    print("--------------------------------------")
    print(f"Python version: {platform.python_version()}")
    print(f"SymPy version: {sympy.__version__}")
    print("Measurement: minimum of 7 repetitions; 1 call per repetition.")
    print("Timings are specific to this environment and these inputs.")
    print()
    print(
        f"{'Number':>16} {'Result':>10} "
        f"{'Our (ms)':>12} {'SymPy (ms)':>12} {'Speedup':>10}"
    )

    for n in numbers:
        ours_result = is_carmichael_number(n)
        sympy_result = is_carmichael_sympy(n)

        assert ours_result == sympy_result

        ours_time = benchmark(is_carmichael_number, n)
        sympy_time = benchmark(is_carmichael_sympy, n)
        speedup = sympy_time / ours_time

        result = "Yes" if ours_result else "No"

        print(
            f"{n:>16,} {result:>10} "
            f"{ours_time:>12.4f} {sympy_time:>12.4f} "
            f"{speedup:>9.4f}x"
        )


if __name__ == "__main__":
    main()
