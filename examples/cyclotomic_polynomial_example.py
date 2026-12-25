"""Examples of cyclotomic polynomial computation."""

from number_theory import cyclotomic_polynomial


def format_polynomial(coefficients: tuple[int, ...]) -> str:
    """Format ascending-power coefficients as a polynomial string."""
    terms = []

    for power, coefficient in enumerate(coefficients):
        if coefficient == 0:
            continue

        magnitude = abs(coefficient)

        if power == 0:
            term = str(magnitude)
        elif power == 1:
            term = "x" if magnitude == 1 else f"{magnitude}x"
        else:
            term = f"x^{power}" if magnitude == 1 else f"{magnitude}x^{power}"

        if not terms:
            terms.append(f"-{term}" if coefficient < 0 else term)
        else:
            sign = " - " if coefficient < 0 else " + "
            terms.append(f"{sign}{term}")

    return "".join(terms) or "0"


def main() -> None:
    for n in (1, 3, 4, 5, 6, 8, 10, 12):
        coefficients = cyclotomic_polynomial(n)
        print(f"Phi_{n}(x) = {format_polynomial(coefficients)}")


if __name__ == "__main__":
    main()
