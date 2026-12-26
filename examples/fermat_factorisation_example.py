"""Illustrate Fermat's factorisation method for odd composite integers."""

from math import isqrt

from number_theory import is_prime


def fermat_factorisation(n: int) -> tuple[int, int, int]:
    """Return factors and the number of iterations used by Fermat's method."""
    if n <= 1 or n % 2 == 0:
        raise ValueError("n must be an odd integer greater than one")
    if is_prime(n):
        raise ValueError("n must be composite")

    a = isqrt(n)
    if a * a < n:
        a += 1

    iterations = 0

    while True:
        difference = a * a - n
        b = isqrt(difference)

        if b * b == difference:
            factor_1 = a - b
            factor_2 = a + b
            if factor_1 > 1 and factor_2 > 1:
                return factor_1, factor_2, iterations

        a += 1
        iterations += 1


def main() -> None:
    print("FERMAT FACTORISATION")
    print("=" * 60)
    print("The method searches for n = a^2 - b^2 = (a-b)(a+b).")

    examples = [
        (1009 * 1013, "close factors"),
        (101 * 1009, "more distant factors"),
    ]

    for n, description in examples:
        factor_1, factor_2, iterations = fermat_factorisation(n)
        print(f"\n{description}:")
        print(f"  n = {n}")
        print(f"  factors = {factor_1} * {factor_2}")
        print(f"  difference between factors = {factor_2 - factor_1}")
        print(f"  iterations = {iterations}")
        assert factor_1 * factor_2 == n


if __name__ == "__main__":
    main()
