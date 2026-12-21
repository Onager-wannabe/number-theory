"""Examples of Carmichael's lambda function."""

from number_theory import carmichael_lambda


def main() -> None:
    values = [1, 2, 8, 12, 15, 36, 60, 120, 360, 997]

    print("Carmichael's lambda function")
    print("----------------------------")

    for n in values:
        print(f"lambda({n:>4}) = {carmichael_lambda(n)}")


if __name__ == "__main__":
    main()
