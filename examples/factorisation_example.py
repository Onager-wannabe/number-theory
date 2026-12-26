"""Example usage of prime factorisation."""

from number_theory import prime_factorisation


def main() -> None:
    numbers = [
        1,
        12,
        360,
        997,
        -360,
        1_000_036_000_099,
    ]

    print("PRIME FACTORISATION")
    print("=" * 60)

    for number in numbers:
        factors = prime_factorisation(number)
        print(f"{number} = {factors}")


if __name__ == "__main__":
    main()
