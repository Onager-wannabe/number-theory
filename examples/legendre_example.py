"""Demonstrate the Legendre symbol."""

from number_theory import legendre_symbol


def main() -> None:
    examples = [
        (2, 7),
        (3, 7),
        (4, 7),
        (7, 7),
        (-1, 7),
        (2, 11),
        (3, 11),
        (5, 11),
    ]

    for a, p in examples:
        print(f"({a}/{p}) = {legendre_symbol(a, p)}")


if __name__ == "__main__":
    main()
