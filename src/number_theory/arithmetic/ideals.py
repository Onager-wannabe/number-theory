"""Integral ideals in quadratic rings of integers."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from fractions import Fraction
from math import gcd

from number_theory.arithmetic.factorisation import prime_factorisation
from number_theory.arithmetic.quadratic_field import (
    _validate_integral_element,
    _validate_radicand,
    quadratic_integer_multiply,
)


def _lattice_contains(a: int, b: int, c: int, element: tuple[int, int]) -> bool:
    x, y = element
    if y % c != 0:
        return False
    return (x - (y // c) * b) % a == 0


def _extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return g, x, y with g >= 0 and ax + by = g."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1

    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t

    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def _hnf_from_generators(
    generators: Iterable[tuple[int, int]],
) -> tuple[int, int, int]:
    """Return canonical column-HNF parameters for a full-rank lattice in Z²."""
    vectors = tuple(_validate_integral_element(vector) for vector in generators)
    if len(vectors) < 2:
        raise ValueError(
            "At least two generators are required for a full-rank lattice."
        )

    index = 0
    for i, (x1, y1) in enumerate(vectors):
        for x2, y2 in vectors[i + 1 :]:
            index = gcd(index, abs(x1 * y2 - x2 * y1))

    if index == 0:
        raise ValueError("The generators do not span a full-rank lattice.")

    projection_gcd = 0
    projected_x = 0

    for x, y in vectors:
        new_gcd, coefficient_old, coefficient_new = _extended_gcd(projection_gcd, y)
        projected_x = coefficient_old * projected_x + coefficient_new * x
        projection_gcd = new_gcd

    if projection_gcd == 0 or index % projection_gcd:
        raise ArithmeticError("Could not construct a valid rank-two HNF.")

    a = index // projection_gcd
    c = projection_gcd
    b = projected_x % a
    return a, b, c


def _from_generators(d: int, generators: Iterable[tuple[int, int]]) -> QuadraticIdeal:
    """Construct an ideal from additive lattice generators."""
    a, b, c = _hnf_from_generators(generators)
    return QuadraticIdeal(d, a, b, c)


def _validate_ideal_pair(first: QuadraticIdeal, second: QuadraticIdeal) -> None:
    if not isinstance(first, QuadraticIdeal) or not isinstance(second, QuadraticIdeal):
        raise TypeError("Both arguments must be QuadraticIdeal instances.")
    if first.d != second.d:
        raise ValueError(
            "Ideal arithmetic requires ideals in the same quadratic field."
        )


@dataclass(frozen=True, slots=True)
class QuadraticIdeal:
    """A non-zero integral ideal in a quadratic ring of integers.

    The ideal is represented by the column Hermite normal form

        ((a, b), (0, c))

    and has additive lattice Z*a + Z*(b + c*omega).
    """

    d: int
    a: int
    b: int
    c: int

    def __post_init__(self) -> None:
        _validate_radicand(self.d)

        parameters = (self.a, self.b, self.c)
        if any(
            isinstance(value, bool) or not isinstance(value, int)
            for value in parameters
        ):
            raise TypeError("HNF parameters a, b, and c must be integers.")

        if self.a <= 0 or self.c <= 0 or not 0 <= self.b < self.a:
            raise ValueError(
                "HNF parameters must satisfy a > 0, c > 0, and 0 <= b < a."
            )

        generators = ((self.a, 0), (self.b, self.c))
        omega = (0, 1)

        for generator in generators:
            product = quadratic_integer_multiply(self.d, generator, omega)
            if not _lattice_contains(self.a, self.b, self.c, product):
                raise ValueError(
                    "The lattice is not closed under multiplication by omega."
                )

    def contains(self, element: tuple[int, int]) -> bool:
        """Return whether an integral-basis element belongs to this ideal."""
        coordinates = _validate_integral_element(element)
        return _lattice_contains(self.a, self.b, self.c, coordinates)

    @property
    def norm(self) -> int:
        """Return the absolute ideal norm."""
        return self.a * self.c


@dataclass(frozen=True, slots=True)
class FractionalQuadraticIdeal:
    """A fractional ideal represented as an integral ideal over an integer."""

    numerator: QuadraticIdeal
    denominator: int

    def __post_init__(self) -> None:
        if not isinstance(self.numerator, QuadraticIdeal):
            raise TypeError("numerator must be a QuadraticIdeal.")
        if isinstance(self.denominator, bool) or not isinstance(self.denominator, int):
            raise TypeError("denominator must be an integer.")
        if self.denominator <= 0:
            raise ValueError("denominator must be positive.")

        common = gcd(
            gcd(self.numerator.a, self.numerator.b),
            gcd(self.numerator.c, self.denominator),
        )
        if common > 1:
            object.__setattr__(
                self,
                "numerator",
                QuadraticIdeal(
                    self.numerator.d,
                    self.numerator.a // common,
                    self.numerator.b // common,
                    self.numerator.c // common,
                ),
            )
            object.__setattr__(self, "denominator", self.denominator // common)

    @property
    def d(self) -> int:
        """Return the radicand of the underlying quadratic field."""
        return self.numerator.d

    @property
    def norm(self) -> Fraction:
        """Return the absolute fractional ideal norm."""
        return Fraction(self.numerator.norm, self.denominator**2)

    def contains(self, element: tuple[int | Fraction, int | Fraction]) -> bool:
        """Return whether rational integral-basis coordinates belong to it."""
        return quadratic_fractional_ideal_contains(self, element)


def quadratic_fractional_ideal_contains(
    ideal: FractionalQuadraticIdeal,
    element: tuple[int | Fraction, int | Fraction],
) -> bool:
    """Test fractional-ideal membership using exact rational arithmetic."""
    if not isinstance(ideal, FractionalQuadraticIdeal):
        raise TypeError("ideal must be a FractionalQuadraticIdeal.")
    if not isinstance(element, tuple) or len(element) != 2:
        raise TypeError("element must be a pair of rational coordinates.")

    coordinates: list[Fraction] = []
    for value in element:
        if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
            raise TypeError("element coordinates must be integers or Fractions.")
        coordinates.append(Fraction(value) * ideal.denominator)

    if any(value.denominator != 1 for value in coordinates):
        return False

    return ideal.numerator.contains((int(coordinates[0]), int(coordinates[1])))


def quadratic_ideal_contains(ideal: QuadraticIdeal, element: tuple[int, int]) -> bool:
    """Return whether an algebraic integer belongs to an ideal."""
    if not isinstance(ideal, QuadraticIdeal):
        raise TypeError("ideal must be a QuadraticIdeal.")
    return ideal.contains(element)


def quadratic_ideal_norm(ideal: QuadraticIdeal) -> int:
    """Return the absolute norm of a non-zero integral ideal."""
    if not isinstance(ideal, QuadraticIdeal):
        raise TypeError("ideal must be a QuadraticIdeal.")
    return ideal.norm


def quadratic_principal_ideal(d: int, element: tuple[int, int]) -> QuadraticIdeal:
    """Return the principal ideal generated by a non-zero algebraic integer."""
    _validate_radicand(d)
    alpha = _validate_integral_element(element)
    if alpha == (0, 0):
        raise ValueError("A principal ideal generator must be non-zero.")

    generators = (
        quadratic_integer_multiply(d, alpha, (1, 0)),
        quadratic_integer_multiply(d, alpha, (0, 1)),
    )
    return _from_generators(d, generators)


def quadratic_ideal_sum(
    first: QuadraticIdeal, second: QuadraticIdeal
) -> QuadraticIdeal:
    """Return the sum ideal first + second."""
    _validate_ideal_pair(first, second)
    generators = (
        (first.a, 0),
        (first.b, first.c),
        (second.a, 0),
        (second.b, second.c),
    )
    return _from_generators(first.d, generators)


def quadratic_ideal_product(
    first: QuadraticIdeal, second: QuadraticIdeal
) -> QuadraticIdeal:
    """Return the product ideal first * second."""
    _validate_ideal_pair(first, second)
    first_generators = ((first.a, 0), (first.b, first.c))
    second_generators = ((second.a, 0), (second.b, second.c))
    generators = (
        quadratic_integer_multiply(first.d, alpha, beta)
        for alpha in first_generators
        for beta in second_generators
    )
    return _from_generators(first.d, generators)


def quadratic_fractional_ideal_product(
    first: FractionalQuadraticIdeal,
    second: FractionalQuadraticIdeal,
) -> FractionalQuadraticIdeal:
    """Return the product of two fractional ideals."""
    if not isinstance(first, FractionalQuadraticIdeal):
        raise TypeError("first must be a FractionalQuadraticIdeal.")
    if not isinstance(second, FractionalQuadraticIdeal):
        raise TypeError("second must be a FractionalQuadraticIdeal.")
    if first.d != second.d:
        raise ValueError(
            "Fractional ideal arithmetic requires ideals in the same quadratic field."
        )

    numerator = quadratic_ideal_product(first.numerator, second.numerator)
    denominator = first.denominator * second.denominator
    return FractionalQuadraticIdeal(numerator, denominator)


def quadratic_ideal_inverse(ideal: QuadraticIdeal) -> FractionalQuadraticIdeal:
    """Return the inverse ideal, conjugate(I) / norm(I).

    The supported quadratic rings are full rings of integers, so every
    non-zero integral ideal is invertible.
    """
    if not isinstance(ideal, QuadraticIdeal):
        raise TypeError("ideal must be a QuadraticIdeal.")

    omega_trace = 1 if ideal.d % 4 == 1 else 0
    conjugate_generators = (
        (ideal.a, 0),
        (ideal.b + ideal.c * omega_trace, -ideal.c),
    )
    conjugate = _from_generators(ideal.d, conjugate_generators)
    return FractionalQuadraticIdeal(conjugate, ideal.norm)


def _modular_square_root(value: int, p: int) -> int:
    """Return a square root of value modulo an odd prime p."""
    value %= p
    if value == 0:
        return 0
    if pow(value, (p - 1) // 2, p) != 1:
        raise ValueError("The value is not a quadratic residue modulo p.")
    if p % 4 == 3:
        return pow(value, (p + 1) // 4, p)

    q = p - 1
    s = 0
    while q % 2 == 0:
        q //= 2
        s += 1

    non_residue = 2
    while pow(non_residue, (p - 1) // 2, p) != p - 1:
        non_residue += 1

    c = pow(non_residue, q, p)
    root = pow(value, (q + 1) // 2, p)
    remainder = pow(value, q, p)
    exponent = s

    while remainder != 1:
        i = 1
        squared = remainder * remainder % p
        while squared != 1:
            squared = squared * squared % p
            i += 1
            if i >= exponent:
                raise ArithmeticError("Tonelli-Shanks failed to find a square root.")

        factor = pow(c, 1 << (exponent - i - 1), p)
        root = root * factor % p
        c = factor * factor % p
        remainder = remainder * c % p
        exponent = i

    return root


def quadratic_prime_ideal_factorisation(
    d: int, p: int
) -> tuple[tuple[QuadraticIdeal, int], ...]:
    """Factor the principal ideal (p) into prime ideals in a quadratic ring.

    Each returned pair consists of a prime ideal and its exponent.
    """
    from number_theory.arithmetic.quadratic_field import (
        quadratic_field_prime_splitting,
    )

    splitting = quadratic_field_prime_splitting(d, p)
    rational_prime_ideal = QuadraticIdeal(d, p, 0, p)

    if splitting == "inert":
        return ((rational_prime_ideal, 1),)

    if p == 2:
        if d % 4 == 1:
            constant = (1 - d) // 4
            trace = 1
        else:
            constant = -d
            trace = 0

        roots = tuple(r for r in range(2) if (r * r - trace * r + constant) % 2 == 0)
    else:
        discriminant = d if d % 4 == 1 else 4 * d
        square_root = _modular_square_root(discriminant, p)
        trace = 1 if d % 4 == 1 else 0
        inverse_two = pow(2, -1, p)
        first = ((trace + square_root) * inverse_two) % p
        second = ((trace - square_root) * inverse_two) % p
        roots = tuple(sorted({first, second}))

    prime_ideals = tuple(QuadraticIdeal(d, p, (-root) % p, 1) for root in roots)

    if splitting == "ramified":
        if len(prime_ideals) != 1:
            raise ArithmeticError("A ramified prime must have one prime ideal.")
        return ((prime_ideals[0], 2),)

    if splitting == "split":
        if len(prime_ideals) != 2:
            raise ArithmeticError("A split prime must have two prime ideals.")
        return tuple((ideal, 1) for ideal in prime_ideals)

    raise ArithmeticError("Unexpected quadratic prime-splitting type.")


def quadratic_ideal_prime_factorisation(
    ideal: QuadraticIdeal,
) -> tuple[tuple[QuadraticIdeal, int], ...]:
    """Factor a non-zero integral ideal into prime ideals.

    The factorisation is unique because the supported rings are full
    rings of integers of quadratic number fields.
    """
    if not isinstance(ideal, QuadraticIdeal):
        raise TypeError("ideal must be a QuadraticIdeal.")

    unit_ideal = QuadraticIdeal(ideal.d, 1, 0, 1)
    factors: list[tuple[QuadraticIdeal, int]] = []

    for rational_prime in sorted(prime_factorisation(ideal.norm)):
        prime_ideals = quadratic_prime_ideal_factorisation(ideal.d, rational_prime)

        for prime_ideal, _ in prime_ideals:
            prime_power = unit_ideal
            exponent = 0

            while prime_power.norm * prime_ideal.norm <= ideal.norm:
                next_power = quadratic_ideal_product(prime_power, prime_ideal)

                if not (
                    next_power.contains((ideal.a, 0))
                    and next_power.contains((ideal.b, ideal.c))
                ):
                    break

                prime_power = next_power
                exponent += 1

            if exponent:
                factors.append((prime_ideal, exponent))

    reconstructed = unit_ideal
    for prime_ideal, exponent in factors:
        for _ in range(exponent):
            reconstructed = quadratic_ideal_product(reconstructed, prime_ideal)

    if reconstructed != ideal:
        raise ArithmeticError(
            "Prime ideal factorisation failed to reconstruct the original ideal."
        )

    return tuple(factors)
