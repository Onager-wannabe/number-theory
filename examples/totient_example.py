"""Example usage of Euler's totient function."""

from number_theory import euler_totient


def main() -> None:
    numbers = [1, 2, 7, 12, 36, 100, 360, 997]

    for number in numbers:
        print(f"phi({number}) = {euler_totient(number)}")


if __name__ == "__main__":
    main()
