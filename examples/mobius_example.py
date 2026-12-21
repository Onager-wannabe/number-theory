"""Demonstrate the Möbius function."""

from number_theory import mobius


def main() -> None:
    numbers = [1, 2, 3, 6, 10, 12, 30, 60, 210, 997]

    print("Möbius function")
    print("================")

    for n in numbers:
        print(f"mu({n:>3}) = {mobius(n):>2}")


if __name__ == "__main__":
    main()
