"""Examples of prime splitting in quadratic number fields."""

from number_theory import quadratic_field_discriminant, quadratic_field_prime_splitting


def main() -> None:
    fields = [2, 5, -1, -3, 13]
    primes = [2, 3, 5, 7, 11, 13]

    for d in fields:
        discriminant = quadratic_field_discriminant(d)
        print(f"\nQ(sqrt({d})), discriminant D = {discriminant}")

        for p in primes:
            classification = quadratic_field_prime_splitting(d, p)
            print(f"  p = {p:2}: {classification}")


if __name__ == "__main__":
    main()
