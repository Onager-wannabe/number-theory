"""Demonstrate the Solovay-Strassen primality test."""

from number_theory import is_probable_prime, is_probable_prime_solovay_strassen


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

    print("\nComparison of Miller-Rabin and Solovay-Strassen:")
    for n in [97, 561, 1105, 2**127 - 1]:
        miller_rabin = is_probable_prime(n, rounds=40)
        solovay_strassen = is_probable_prime_solovay_strassen(n, rounds=40)
        print(f"{n}: Miller-Rabin={miller_rabin}, Solovay-Strassen={solovay_strassen}")

    print("\nUsing 64 rounds:")
    n = 2**127 - 1
    result = is_probable_prime_solovay_strassen(n, rounds=64)
    print(f"{n}: {'probably prime' if result else 'composite'}")


if __name__ == "__main__":
    main()
