"""Exact arithmetic in number fields defined by irreducible polynomials over Q."""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from math import gcd, lcm

from number_theory.arithmetic.polynomial_arithmetic import (
    _polynomial_divmod,
    _polynomial_extended_gcd,
    _polynomial_trim,
)
from number_theory.arithmetic.primality import is_prime


def _validate_integer(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")


def _normalise_defining_polynomial(
    coefficients: tuple[int | Fraction, ...],
) -> tuple[int, ...]:
    if not isinstance(coefficients, tuple):
        raise TypeError("defining_polynomial must be a tuple.")

    values = []
    for coefficient in coefficients:
        if isinstance(coefficient, bool) or not isinstance(
            coefficient, (int, Fraction)
        ):
            raise TypeError("Polynomial coefficients must be integers or Fractions.")
        values.append(Fraction(coefficient))

    while len(values) > 1 and values[-1] == 0:
        values.pop()

    if len(values) < 2:
        raise ValueError("The defining polynomial must have positive degree.")

    denominator = reduce(lcm, (value.denominator for value in values), 1)
    integers = [
        value.numerator * (denominator // value.denominator) for value in values
    ]
    content = reduce(gcd, (abs(value) for value in integers), 0)
    integers = [value // content for value in integers]

    if integers[-1] < 0:
        integers = [-value for value in integers]

    return tuple(integers)


def _fp_trim(coefficients: list[int]) -> list[int]:
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()
    return coefficients or [0]


def _fp_subtract(a: list[int], b: list[int], prime: int) -> list[int]:
    length = max(len(a), len(b))
    return _fp_trim(
        [
            ((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % prime
            for i in range(length)
        ]
    )


def _fp_divmod(
    dividend: list[int],
    divisor: list[int],
    prime: int,
) -> tuple[list[int], list[int]]:
    dividend = _fp_trim(dividend.copy())
    divisor = _fp_trim(divisor.copy())

    if divisor == [0]:
        raise ZeroDivisionError("Polynomial division by zero.")

    quotient = [0] * max(1, len(dividend) - len(divisor) + 1)
    inverse_leading = pow(divisor[-1], -1, prime)

    while dividend != [0] and len(dividend) >= len(divisor):
        shift = len(dividend) - len(divisor)
        factor = dividend[-1] * inverse_leading % prime
        quotient[shift] = factor

        for index, coefficient in enumerate(divisor):
            dividend[shift + index] = (
                dividend[shift + index] - factor * coefficient
            ) % prime

        _fp_trim(dividend)

    return _fp_trim(quotient), _fp_trim(dividend)


def _fp_mod(
    polynomial: list[int],
    modulus: list[int],
    prime: int,
) -> list[int]:
    return _fp_divmod(polynomial, modulus, prime)[1]


def _fp_multiply(
    a: list[int],
    b: list[int],
    prime: int,
) -> list[int]:
    result = [0] * max(1, len(a) + len(b) - 1)
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            result[i + j] = (result[i + j] + left * right) % prime
    return _fp_trim(result)


def _fp_power_mod(
    base: list[int],
    exponent: int,
    modulus: list[int],
    prime: int,
) -> list[int]:
    result = [1]
    base = _fp_mod(base, modulus, prime)

    while exponent:
        if exponent & 1:
            result = _fp_mod(_fp_multiply(result, base, prime), modulus, prime)
        exponent >>= 1
        if exponent:
            base = _fp_mod(_fp_multiply(base, base, prime), modulus, prime)

    return result


def _fp_gcd(a: list[int], b: list[int], prime: int) -> list[int]:
    a = _fp_trim(a.copy())
    b = _fp_trim(b.copy())

    while b != [0]:
        _, remainder = _fp_divmod(a, b, prime)
        a, b = b, remainder

    if a == [0]:
        return a

    inverse_leading = pow(a[-1], -1, prime)
    return _fp_trim([(coefficient * inverse_leading) % prime for coefficient in a])


def _prime_divisors(n: int) -> tuple[int, ...]:
    divisors = []
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            divisors.append(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    if n > 1:
        divisors.append(n)
    return tuple(divisors)


def _is_irreducible_mod_prime(
    polynomial: tuple[int, ...],
    prime: int,
) -> bool:
    degree = len(polynomial) - 1

    if polynomial[-1] % prime == 0:
        return False

    inverse_leading = pow(polynomial[-1], -1, prime)
    modulus = [coefficient * inverse_leading % prime for coefficient in polynomial]
    x = [0, 1]
    frobenius = x

    for _ in range(degree):
        frobenius = _fp_power_mod(frobenius, prime, modulus, prime)

    if _fp_trim(_fp_subtract(frobenius, x, prime)) != [0]:
        return False

    for divisor in _prime_divisors(degree):
        frobenius = x
        for _ in range(degree // divisor):
            frobenius = _fp_power_mod(frobenius, prime, modulus, prime)

        difference = _fp_subtract(frobenius, x, prime)
        if len(_fp_gcd(modulus, difference, prime)) != 1:
            return False

    return True


def _normalise_rational_polynomial(
    coefficients: list[Fraction],
) -> tuple[Fraction, ...]:
    return tuple(_polynomial_trim(coefficients))


class NumberField:
    """A number field Q[x]/(f), certified by an irreducible reduction modulo p.

    The defining polynomial is given in ascending coefficient order.
    This constructor uses a modular irreducibility certificate: it accepts
    a polynomial when its reduction is irreducible modulo the supplied prime.
    This is sufficient to prove irreducibility over Q, but is not a complete
    test for all irreducible polynomials over Q.
    """

    __slots__ = ("_defining_polynomial", "_irreducibility_prime")

    def __init__(
        self,
        defining_polynomial: tuple[int | Fraction, ...],
        irreducibility_prime: int,
    ) -> None:
        _validate_integer(irreducibility_prime, "irreducibility_prime")
        if not is_prime(irreducibility_prime):
            raise ValueError("irreducibility_prime must be prime.")

        polynomial = _normalise_defining_polynomial(defining_polynomial)
        if not _is_irreducible_mod_prime(polynomial, irreducibility_prime):
            raise ValueError(
                "The defining polynomial is not irreducible modulo "
                f"{irreducibility_prime}."
            )

        self._defining_polynomial = polynomial
        self._irreducibility_prime = irreducibility_prime

    @property
    def defining_polynomial(self) -> tuple[int, ...]:
        """Return the primitive defining polynomial in ascending order."""
        return self._defining_polynomial

    @property
    def irreducibility_prime(self) -> int:
        """Return the prime used for the irreducibility certificate."""
        return self._irreducibility_prime

    @property
    def degree(self) -> int:
        """Return the degree of the number field over Q."""
        return len(self._defining_polynomial) - 1

    @property
    def zero(self) -> NumberFieldElement:
        return self.element((0,))

    @property
    def one(self) -> NumberFieldElement:
        return self.element((1,))

    @property
    def generator(self) -> NumberFieldElement:
        """Return the residue class of x."""
        return self.element((0, 1))

    def element(
        self,
        coefficients: tuple[int | Fraction, ...],
    ) -> NumberFieldElement:
        """Construct an element from ascending rational coefficients."""
        return NumberFieldElement(self, coefficients)

    def _coerce(
        self,
        value: NumberFieldElement | int | Fraction,
    ) -> NumberFieldElement | NotImplemented:
        if isinstance(value, NumberFieldElement):
            if value.field != self:
                raise TypeError("Cannot combine elements from different number fields.")
            return value
        if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
            return NotImplemented
        return self.element((value,))

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, NumberField)
            and self._defining_polynomial == other._defining_polynomial
        )

    def __hash__(self) -> int:
        return hash(self._defining_polynomial)

    def __repr__(self) -> str:
        return (
            f"NumberField(defining_polynomial={self._defining_polynomial!r}, "
            f"irreducibility_prime={self._irreducibility_prime!r})"
        )


class NumberFieldElement:
    """An exact element of a NumberField."""

    __slots__ = ("_field", "_coefficients")

    def __init__(
        self,
        field: NumberField,
        coefficients: tuple[int | Fraction, ...],
    ) -> None:
        if not isinstance(field, NumberField):
            raise TypeError("field must be a NumberField.")
        if not isinstance(coefficients, tuple):
            raise TypeError("coefficients must be a tuple.")

        values = []
        for coefficient in coefficients:
            if isinstance(coefficient, bool) or not isinstance(
                coefficient, (int, Fraction)
            ):
                raise TypeError("Element coefficients must be integers or Fractions.")
            values.append(Fraction(coefficient))

        if not values:
            values = [Fraction(0)]

        modulus = [Fraction(value) for value in field.defining_polynomial]
        _, remainder = _polynomial_divmod(values, modulus)

        self._field = field
        self._coefficients = _normalise_rational_polynomial(remainder)

    @property
    def field(self) -> NumberField:
        return self._field

    @property
    def coefficients(self) -> tuple[Fraction, ...]:
        return self._coefficients

    def _coerce(
        self,
        other: NumberFieldElement | int | Fraction,
    ) -> NumberFieldElement | NotImplemented:
        return self._field._coerce(other)

    def __add__(self, other: NumberFieldElement | int | Fraction):
        value = self._coerce(other)
        if value is NotImplemented:
            return NotImplemented

        a, b = self._coefficients, value._coefficients
        length = max(len(a), len(b))
        result = [
            (a[i] if i < len(a) else Fraction(0))
            + (b[i] if i < len(b) else Fraction(0))
            for i in range(length)
        ]
        return self._field.element(tuple(result))

    def __radd__(self, other: int | Fraction):
        return self + other

    def __neg__(self):
        return self._field.element(tuple(-value for value in self._coefficients))

    def __sub__(self, other: NumberFieldElement | int | Fraction):
        value = self._coerce(other)
        if value is NotImplemented:
            return NotImplemented
        return self + (-value)

    def __rsub__(self, other: int | Fraction):
        value = self._coerce(other)
        if value is NotImplemented:
            return NotImplemented
        return value - self

    def __mul__(self, other: NumberFieldElement | int | Fraction):
        value = self._coerce(other)
        if value is NotImplemented:
            return NotImplemented

        a, b = self._coefficients, value._coefficients
        product = [Fraction(0)] * (len(a) + len(b) - 1)
        for i, left in enumerate(a):
            for j, right in enumerate(b):
                product[i + j] += left * right
        return self._field.element(tuple(product))

    def __rmul__(self, other: int | Fraction):
        return self * other

    def inverse(self):
        if self == self._field.zero:
            raise ValueError("The zero element has no multiplicative inverse.")

        polynomial = [Fraction(value) for value in self._field.defining_polynomial]
        gcd_poly, inverse, _ = _polynomial_extended_gcd(
            list(self._coefficients), polynomial
        )
        if len(gcd_poly) != 1:
            raise ArithmeticError("The element is not invertible.")

        inverse = [coefficient / gcd_poly[0] for coefficient in inverse]
        return self._field.element(tuple(inverse))

    def __truediv__(self, other: NumberFieldElement | int | Fraction):
        value = self._coerce(other)
        if value is NotImplemented:
            return NotImplemented
        return self * value.inverse()

    def __rtruediv__(self, other: int | Fraction):
        value = self._coerce(other)
        if value is NotImplemented:
            return NotImplemented
        return value * self.inverse()

    def __pow__(self, exponent: int):
        _validate_integer(exponent, "exponent")
        if exponent < 0:
            return self.inverse() ** (-exponent)

        result = self._field.one
        base = self
        power = exponent

        while power:
            if power & 1:
                result = result * base
            power >>= 1
            if power:
                base = base * base

        return result

    def __eq__(self, other: object) -> bool:
        if isinstance(other, NumberFieldElement):
            return (
                self._field == other._field
                and self._coefficients == other._coefficients
            )
        if isinstance(other, bool) or not isinstance(other, (int, Fraction)):
            return False
        return self == self._field.element((other,))

    def __hash__(self) -> int:
        return hash((self._field, self._coefficients))

    def __repr__(self) -> str:
        return f"NumberFieldElement({self._coefficients!r})"

    def __str__(self) -> str:
        superscripts = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
        terms = []

        for power, coefficient in enumerate(self._coefficients):
            if coefficient == 0:
                continue

            magnitude = abs(coefficient)
            if power == 0:
                term = str(magnitude)
            else:
                variable = (
                    "α" if power == 1 else f"α{str(power).translate(superscripts)}"
                )
                term = variable if magnitude == 1 else f"{magnitude}{variable}"

            terms.append(("−" if coefficient < 0 else "+", term))

        if not terms:
            return "0"

        sign, term = terms[0]
        result = f"−{term}" if sign == "−" else term

        for sign, term in terms[1:]:
            result += f" {sign} {term}"

        return result
