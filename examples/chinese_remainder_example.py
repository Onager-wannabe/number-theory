"""Examples of the generalised Chinese Remainder Theorem."""

from number_theory import chinese_remainder_theorem


def main() -> None:
    examples = [
        ("Pairwise coprime moduli", [2, 3], [3, 5]),
        ("Non-coprime moduli", [2, 5], [6, 9]),
        ("Three congruences", [2, 3, 2], [3, 5, 7]),
    ]

    for description, remainders, moduli in examples:
        solution, combined_modulus = chinese_remainder_theorem(remainders, moduli)

        print(f"{description}:")
        print(f"  Remainders: {remainders}")
        print(f"  Moduli: {moduli}")
        print(f"  Solution: x = {solution} (mod {combined_modulus})")
        print()

    print("Inconsistent system:")
    try:
        chinese_remainder_theorem([1, 2], [4, 6])
    except ValueError as error:
        print(f"  {error}")


if __name__ == "__main__":
    main()
