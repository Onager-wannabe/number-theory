"""Utilities for formatting exact polynomials."""

from fractions import Fraction


def format_polynomial(
    coefficients: tuple[int | Fraction, ...], variable: str = "x"
) -> str:
    """Format ascending-power coefficients as a conventional polynomial.

    Coefficients must be integers or Fractions and are ordered from the
    constant term upwards. The zero polynomial is represented by ``"0"``.
    """
    if not isinstance(coefficients, tuple):
        raise TypeError("coefficients must be a tuple.")
    if not isinstance(variable, str):
        raise TypeError("variable must be a string.")
    if not variable or not variable.isidentifier():
        raise ValueError("variable must be a non-empty identifier.")

    terms = []
    for power in range(len(coefficients) - 1, -1, -1):
        value = coefficients[power]
        if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
            raise TypeError("coefficients must be integers or Fractions.")

        coefficient = Fraction(value)
        if coefficient == 0:
            continue

        negative = coefficient < 0
        magnitude = abs(coefficient)
        if power == 0:
            term = str(magnitude)
        else:
            monomial = variable if power == 1 else f"{variable}^{power}"
            term = monomial if magnitude == 1 else f"{magnitude}*{monomial}"

        if not terms:
            terms.append(f"-{term}" if negative else term)
        else:
            terms.append(f" - {term}" if negative else f" + {term}")

    return "".join(terms) or "0"
