"""Demonstrate the Jacobi symbol."""

from number_theory import jacobi_symbol


def main() -> None:
    examples = [
        (2, 15),
        (11, 15),
        (3, 15),
        (5, 21),
        (-1, 15),
        (2, 21),
    ]

    for a, n in examples:
        print(f"({a}/{n}) = {jacobi_symbol(a, n)}")


if __name__ == "__main__":
    main()
