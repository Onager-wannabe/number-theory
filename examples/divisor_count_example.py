"""Demonstrate the divisor-counting function."""

from number_theory import tau


def main() -> None:
    print("Divisor-counting function")
    print("=========================")

    values = [1, 2, 4, 6, 12, 28, 36, 60, 100, 210, 360, 997]

    for n in values:
        print(f"tau({n:>3}) = {tau(n):>3}")


if __name__ == "__main__":
    main()
