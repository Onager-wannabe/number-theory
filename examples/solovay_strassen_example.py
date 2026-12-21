"""Demonstrate the Solovay-Strassen primality test."""

from number_theory import is_probable_prime_solovay_strassen


def main() -> None:
    candidates = [
        2,
        17,
        97,
        1009,
        91,
        561,
        1105,
        2**127 - 1,
    ]

    print("Solovay-Strassen primality test")
    print("=" * 36)

    for n in candidates:
        result = is_probable_prime_solovay_strassen(n)

        classification = "probably prime" if result else "composite"
        print(f"{n}: {classification}")

    print("\nUsing 64 rounds:")
    n = 2**127 - 1
    result = is_probable_prime_solovay_strassen(n, rounds=64)
    print(f"{n}: {'probably prime' if result else 'composite'}")


if __name__ == "__main__":
    main()
