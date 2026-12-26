"""Examples of Carmichael numbers and Fermat's congruence."""

from math import gcd

from number_theory import is_carmichael_number, modular_pow


def demonstrate_fermat_congruence(n: int, bases: list[int]) -> None:
    """Show Fermat congruences for bases coprime to n."""
    print(f"\nn = {n}")
    print(f"Carmichael number: {is_carmichael_number(n)}")

    for base in bases:
        if gcd(base, n) != 1:
            print(f"  a = {base}: not coprime to n; skipped")
            continue

        residue = modular_pow(base, n - 1, n)
        print(f"  {base}^{n - 1} mod {n} = {residue}")


def main() -> None:
    values = [
        561,
        1105,
        1729,
        2465,
        2821,
        6601,
        341,
        5610,
        15,
        25,
        997,
    ]

    print("CARMICHAEL NUMBER DETECTION")
    print("=" * 60)

    for n in values:
        result = is_carmichael_number(n)
        print(f"{n:>5}: {'Carmichael number' if result else 'Not a Carmichael number'}")

    print("\nFERMAT'S CONGRUENCE")
    print("=" * 60)
    print("Carmichael numbers satisfy a^(n-1) = 1 (mod n) for every")
    print("integer a coprime to n, despite being composite.")

    demonstrate_fermat_congruence(561, [2, 5, 7])
    demonstrate_fermat_congruence(1105, [2, 3, 7])

    print("\nA FERMAT PSEUDOPRIME THAT IS NOT CARMICHAEL")
    print("=" * 60)
    print("341 passes the test for base 2, but not for every coprime base.")
    demonstrate_fermat_congruence(341, [2, 3])


if __name__ == "__main__":
    main()
