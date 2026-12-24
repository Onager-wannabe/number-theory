"""Examples of modular exponentiation and exact primality testing."""

from number_theory import is_prime, modular_pow


def main() -> None:
    print("MODULAR EXPONENTIATION")
    print("=" * 60)

    examples = [
        (2, 10, 1000),
        (3, 0, 11),
        (-2, 5, 13),
        (7, 128, 19),
    ]

    for base, exponent, modulus in examples:
        result = modular_pow(base, exponent, modulus)
        print(f"{base}^{exponent} mod {modulus} = {result}")

    print("\nEXACT PRIMALITY TESTING")
    print("=" * 60)

    candidates = [
        1,
        2,
        17,
        97,
        997,
        1001,
        561,
        1105,
        2**61 - 1,
    ]

    for n in candidates:
        print(f"{n}: {'prime' if is_prime(n) else 'composite'}")


if __name__ == "__main__":
    main()
