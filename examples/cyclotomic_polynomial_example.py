"""Examples of cyclotomic polynomial computation."""

from number_theory import cyclotomic_polynomial, format_polynomial


def main() -> None:
    for n in (1, 3, 4, 5, 6, 8, 10, 12):
        coefficients = cyclotomic_polynomial(n)
        print(f"Phi_{n}(x) = {format_polynomial(coefficients)}")


if __name__ == "__main__":
    main()
