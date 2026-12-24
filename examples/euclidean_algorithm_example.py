"""Examples of Euclid's algorithm and related arithmetic functions."""

from number_theory import (
    extended_gcd,
    gcd_euclidean,
    gcd_recursive,
    lcm,
    mod_inverse,
)


def main() -> None:
    print("GREATEST COMMON DIVISORS")
    print("=" * 60)

    for a, b in [(252, 105), (-48, 18), (42, 0), (0, 0)]:
        print(
            f"gcd({a}, {b}) = {gcd_euclidean(a, b)} (recursive: {gcd_recursive(a, b)})"
        )

    print("\nEXTENDED EUCLIDEAN ALGORITHM")
    print("=" * 60)

    for a, b in [(240, 46), (99, 78), (-48, 18)]:
        g, x, y = extended_gcd(a, b)
        print(f"{a}*({x}) + {b}*({y}) = {g}")

    print("\nLEAST COMMON MULTIPLES")
    print("=" * 60)

    for a, b in [(12, 18), (-4, 6), (42, 0)]:
        print(f"lcm({a}, {b}) = {lcm(a, b)}")

    print("\nMODULAR MULTIPLICATIVE INVERSES")
    print("=" * 60)

    for a, modulus in [(3, 11), (7, 26), (-3, 11)]:
        inverse = mod_inverse(a, modulus)
        print(
            f"{a}^(-1) mod {modulus} = {inverse}; "
            f"{a} * {inverse} mod {modulus} = {a * inverse % modulus}"
        )


if __name__ == "__main__":
    main()
