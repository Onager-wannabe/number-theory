"""Computational verification for Exercise 2: prime splitting in Q(sqrt(3))."""

from number_theory.arithmetic.quadratic_field import (
    quadratic_field_prime_splitting,
)

EXPECTED = {
    2: "ramified",
    3: "ramified",
    5: "inert",
    11: "split",
}


def main() -> None:
    d = 3

    print(f"Field: Q(√{d})")
    print("Field discriminant: 12")
    print()

    for prime, expected in EXPECTED.items():
        result = quadratic_field_prime_splitting(d, prime)
        assert result == expected, (
            f"Unexpected splitting for p={prime}: "
            f"expected {expected}, got {result}"
        )
        print(f"p = {prime:2}: {result}")

    print()
    print("All prime-splitting checks passed.")


if __name__ == "__main__":
    main()
