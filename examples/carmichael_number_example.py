"""Examples of Carmichael number detection."""

from number_theory import is_carmichael_number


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

    print("Carmichael number detection")
    print("---------------------------")

    for n in values:
        result = is_carmichael_number(n)
        print(f"{n:>5}: {'Carmichael number' if result else 'Not a Carmichael number'}")


if __name__ == "__main__":
    main()
