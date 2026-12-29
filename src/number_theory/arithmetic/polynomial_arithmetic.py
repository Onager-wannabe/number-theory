"""Exact polynomial arithmetic over the rational numbers."""

from __future__ import annotations

from fractions import Fraction


def _polynomial_trim(
    coefficients: list[Fraction],
) -> list[Fraction]:
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()
    return coefficients or [Fraction(0)]


def _polynomial_divmod(
    dividend: list[Fraction],
    divisor: list[Fraction],
) -> tuple[list[Fraction], list[Fraction]]:
    """Return quotient and remainder over the rational numbers."""
    dividend = _polynomial_trim(dividend.copy())
    divisor = _polynomial_trim(divisor.copy())

    if divisor == [Fraction(0)]:
        raise ZeroDivisionError("Polynomial division by zero.")

    quotient = [Fraction(0)] * max(1, len(dividend) - len(divisor) + 1)

    while dividend != [Fraction(0)] and len(dividend) >= len(divisor):
        shift = len(dividend) - len(divisor)
        factor = dividend[-1] / divisor[-1]
        quotient[shift] = factor

        for index, coefficient in enumerate(divisor):
            dividend[shift + index] -= factor * coefficient

        _polynomial_trim(dividend)

    return _polynomial_trim(quotient), _polynomial_trim(dividend)


def _polynomial_extended_gcd(
    a: list[Fraction],
    b: list[Fraction],
) -> tuple[list[Fraction], list[Fraction], list[Fraction]]:
    """Return monic gcd and Bézout coefficients over the rationals."""
    old_r, r = _polynomial_trim(a.copy()), _polynomial_trim(b.copy())

    if old_r == [Fraction(0)] and r == [Fraction(0)]:
        zero = [Fraction(0)]
        return zero.copy(), zero.copy(), zero.copy()

    old_s, s = [Fraction(1)], [Fraction(0)]
    old_t, t = [Fraction(0)], [Fraction(1)]

    while r != [Fraction(0)]:
        quotient, remainder = _polynomial_divmod(old_r, r)
        old_r, r = r, remainder

        product_s = [Fraction(0)] * max(1, len(quotient) + len(s) - 1)
        product_t = [Fraction(0)] * max(1, len(quotient) + len(t) - 1)

        for i, left in enumerate(quotient):
            for j, right in enumerate(s):
                product_s[i + j] += left * right
            for j, right in enumerate(t):
                product_t[i + j] += left * right

        old_s, s = (
            s,
            _polynomial_trim(
                [
                    (old_s[i] if i < len(old_s) else Fraction(0))
                    - (product_s[i] if i < len(product_s) else Fraction(0))
                    for i in range(max(len(old_s), len(product_s)))
                ]
            ),
        )
        old_t, t = (
            t,
            _polynomial_trim(
                [
                    (old_t[i] if i < len(old_t) else Fraction(0))
                    - (product_t[i] if i < len(product_t) else Fraction(0))
                    for i in range(max(len(old_t), len(product_t)))
                ]
            ),
        )

    leading = old_r[-1]
    return (
        [coefficient / leading for coefficient in old_r],
        [coefficient / leading for coefficient in old_s],
        [coefficient / leading for coefficient in old_t],
    )


def _integer_polynomial_trim(coefficients: list[int]) -> list[int]:
    """Remove trailing zero coefficients from an integer polynomial."""
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()
    return coefficients or [0]


def _polynomial_pseudo_remainder(
    dividend: list[int],
    divisor: list[int],
) -> list[int]:
    """Return the pseudo-remainder of two integer polynomials."""
    dividend = _integer_polynomial_trim(dividend.copy())
    divisor = _integer_polynomial_trim(divisor.copy())

    if divisor == [0]:
        raise ZeroDivisionError("Polynomial division by zero.")

    if dividend == [0] or len(dividend) < len(divisor):
        return dividend

    leading = divisor[-1]
    delta = len(dividend) - len(divisor) + 1
    remainder = dividend

    while remainder != [0] and len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        remainder_leading = remainder[-1]

        remainder = [leading * coefficient for coefficient in remainder]

        for index, coefficient in enumerate(divisor):
            remainder[shift + index] -= remainder_leading * coefficient

        remainder = _integer_polynomial_trim(remainder)
        delta -= 1

    if delta > 0:
        remainder = [leading**delta * coefficient for coefficient in remainder]

    return _integer_polynomial_trim(remainder)


def _polynomial_subresultants(
    first: list[int],
    second: list[int],
) -> tuple[list[list[int]], list[int]]:
    """Return the integer subresultant PRS and scalar subresultants."""
    first = _integer_polynomial_trim(first.copy())
    second = _integer_polynomial_trim(second.copy())

    if first == [0] and second == [0]:
        return [], []

    if first == [0]:
        first, second = second, first

    if second == [0]:
        return [first], [1]

    if len(first) < len(second):
        first, second = second, first

    n = len(first) - 1
    m = len(second) - 1
    d = n - m

    remainder = [
        (-1) ** (d + 1) * coefficient
        for coefficient in _polynomial_pseudo_remainder(first, second)
    ]

    leading_coefficient = second[-1]
    scalar = leading_coefficient**d

    polynomial_sequence = [first, second]
    scalar_sequence = [1, scalar]
    scalar = -scalar

    while remainder != [0]:
        k = len(remainder) - 1
        polynomial_sequence.append(remainder)

        first, second, m, d = second, remainder, k, m - k

        divisor = -leading_coefficient * scalar**d
        pseudo_remainder = _polynomial_pseudo_remainder(first, second)

        if divisor == 0:
            raise ArithmeticError("Zero subresultant scaling divisor.")

        quotient = []
        for coefficient in pseudo_remainder:
            if coefficient % divisor != 0:
                raise ArithmeticError(
                    "Subresultant pseudo-remainder division was not exact."
                )
            quotient.append(coefficient // divisor)

        remainder = _integer_polynomial_trim(quotient)
        leading_coefficient = second[-1]

        if d > 1:
            denominator = scalar ** (d - 1)
            numerator = (-leading_coefficient) ** d
            if denominator == 0 or numerator % denominator != 0:
                raise ArithmeticError("Subresultant scalar update was not exact.")
            scalar = numerator // denominator
        else:
            scalar = -leading_coefficient

        scalar_sequence.append(-scalar)

    return polynomial_sequence, scalar_sequence
