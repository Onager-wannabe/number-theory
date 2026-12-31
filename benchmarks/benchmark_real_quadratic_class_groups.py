"""Benchmark real quadratic field units and class group computations."""

import gc
import platform
from statistics import median
from timeit import repeat

from number_theory import (
    quadratic_field_fundamental_unit,
    quadratic_integer_norm,
    real_quadratic_field_class_number,
    real_quadratic_field_narrow_class_number,
    real_quadratic_field_reduced_form_cycles,
)

REPETITIONS = 5
NUMBER = 100
RADICANDS = (10, 30, 93)


def measure(function) -> float:
    """Return median execution time per call in microseconds."""
    gc.collect()
    timings = repeat(function, number=NUMBER, repeat=REPETITIONS)
    return median(timings) * 1_000_000 / NUMBER


def main() -> None:
    """Verify class group results and benchmark public operations."""
    cases = []

    for d in RADICANDS:
        cycles = real_quadratic_field_reduced_form_cycles(d)
        narrow = real_quadratic_field_narrow_class_number(d)
        ordinary = real_quadratic_field_class_number(d)
        unit = quadratic_field_fundamental_unit(d)

        unit_norm = quadratic_integer_norm(d, unit)
        assert unit_norm in (-1, 1)
        assert narrow == len(cycles)

        expected_ordinary = narrow if unit_norm == -1 else narrow // 2
        assert unit_norm != 1 or narrow % 2 == 0
        assert ordinary == expected_ordinary

        cases.extend(
            (
                (
                    d,
                    "Fundamental unit",
                    lambda d=d: quadratic_field_fundamental_unit(d),
                ),
                (
                    d,
                    "Reduced-form cycles",
                    lambda d=d: real_quadratic_field_reduced_form_cycles(d),
                ),
                (
                    d,
                    "Narrow class number",
                    lambda d=d: real_quadratic_field_narrow_class_number(d),
                ),
                (
                    d,
                    "Ordinary class number",
                    lambda d=d: real_quadratic_field_class_number(d),
                ),
            )
        )

    print("Real quadratic class group benchmark")
    print(f"Python version: {platform.python_version()}")
    print(
        f"Measurement: median of {REPETITIONS} repetitions, "
        f"{NUMBER} calls per repetition; garbage collection "
        "before each measurement. Times are microseconds per call."
    )
    print("Expected class group results verified before timing.")
    print()
    print(f"{'d':>5} {'Operation':<28} {'Time (us)':>14}")
    print("-" * 52)

    for d, name, function in cases:
        elapsed = measure(function)
        print(f"{d:5d} {name:<28} {elapsed:14.3f}")


if __name__ == "__main__":
    main()
