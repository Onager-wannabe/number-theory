"""Examples of primality and square-free integer testing."""

from number_theory import is_prime, is_squarefree, prime_factorisation


def main() -> None:
    print("PRIMALITY")
    print("=" * 60)

    for n in [1, 2, 3, 4, 17, 25, 97, 561, 997]:
        print(f"{n:>5}: {'prime' if is_prime(n) else 'composite'}")

    print("\nSQUARE-FREE INTEGERS")
    print("=" * 60)

    for n in [1, 2, 6, 10, 12, 30, 36, 42, 60, 210]:
        classification = "square-free" if is_squarefree(n) else "not square-free"
        print(f"{n:>5}: {classification}")

    print("\nFACTORIZATION AND SQUARE-FREENESS")
    print("=" * 60)

    for n in [30, 60, 210, 360]:
        print(f"{n:>5}: {prime_factorisation(n)}; square-free = {is_squarefree(n)}")


if __name__ == "__main__":
    main()
