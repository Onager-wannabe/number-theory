"""Demonstrate the sum-of-divisors function."""

from number_theory import sigma


def main() -> None:
    numbers = [1, 2, 4, 6, 12, 28, 36, 60, 100, 210, 997]

    print("Sum-of-divisors function")
    print("========================")

    for n in numbers:
        print(f"sigma({n:>3}) = {sigma(n):>4}")


if __name__ == "__main__":
    main()
