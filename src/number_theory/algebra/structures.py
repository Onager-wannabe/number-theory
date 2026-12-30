"""Concrete algebraic structures built on the existing arithmetic API."""

from dataclasses import dataclass
from fractions import Fraction

from number_theory.arithmetic.cyclotomic_field import (
    cyclotomic_field_add,
    cyclotomic_field_degree,
    cyclotomic_field_inverse,
    cyclotomic_field_multiply,
    cyclotomic_field_reduce,
)
from number_theory.arithmetic.quadratic_field import (
    quadratic_field_add,
    quadratic_field_discriminant,
    quadratic_field_inverse,
    quadratic_field_multiply,
    quadratic_integer_add,
    quadratic_integer_multiply,
)

QuadraticElement = tuple[int | Fraction, int | Fraction]
IntegralQuadraticElement = tuple[int, int]
CyclotomicElement = tuple[Fraction, ...]


@dataclass(frozen=True, slots=True)
class QuadraticField:
    """The quadratic field Q(sqrt(d)) in rational power-basis coordinates."""

    d: int

    def __post_init__(self) -> None:
        quadratic_field_discriminant(self.d)

    @property
    def zero(self) -> QuadraticElement:
        return (0, 0)

    @property
    def one(self) -> QuadraticElement:
        return (1, 0)

    def add(self, left: QuadraticElement, right: QuadraticElement) -> QuadraticElement:
        return quadratic_field_add(self.d, left, right)

    def negate(self, element: QuadraticElement) -> QuadraticElement:
        return -element[0], -element[1]

    def multiply(
        self, left: QuadraticElement, right: QuadraticElement
    ) -> QuadraticElement:
        return quadratic_field_multiply(self.d, left, right)

    def inverse(self, element: QuadraticElement) -> tuple[Fraction, Fraction]:
        return quadratic_field_inverse(self.d, element)


@dataclass(frozen=True, slots=True)
class QuadraticIntegerRing:
    """The ring of integers of Q(sqrt(d)) in its integral basis."""

    d: int

    def __post_init__(self) -> None:
        quadratic_field_discriminant(self.d)

    @property
    def zero(self) -> IntegralQuadraticElement:
        return (0, 0)

    @property
    def one(self) -> IntegralQuadraticElement:
        return (1, 0)

    def add(
        self,
        left: IntegralQuadraticElement,
        right: IntegralQuadraticElement,
    ) -> IntegralQuadraticElement:
        return quadratic_integer_add(self.d, left, right)

    def negate(self, element: IntegralQuadraticElement) -> IntegralQuadraticElement:
        return -element[0], -element[1]

    def multiply(
        self,
        left: IntegralQuadraticElement,
        right: IntegralQuadraticElement,
    ) -> IntegralQuadraticElement:
        return quadratic_integer_multiply(self.d, left, right)


@dataclass(frozen=True, slots=True)
class CyclotomicField:
    """The cyclotomic field Q(zeta_n) in its reduced power-basis coordinates."""

    n: int

    def __post_init__(self) -> None:
        cyclotomic_field_degree(self.n)

    @property
    def zero(self) -> CyclotomicElement:
        return (Fraction(0),)

    @property
    def one(self) -> CyclotomicElement:
        return (Fraction(1),)

    def add(
        self, left: CyclotomicElement, right: CyclotomicElement
    ) -> CyclotomicElement:
        return cyclotomic_field_add(self.n, left, right)

    def negate(self, element: CyclotomicElement) -> CyclotomicElement:
        return cyclotomic_field_reduce(
            self.n, tuple(-coefficient for coefficient in element)
        )

    def multiply(
        self, left: CyclotomicElement, right: CyclotomicElement
    ) -> CyclotomicElement:
        return cyclotomic_field_multiply(self.n, left, right)

    def inverse(self, element: CyclotomicElement) -> CyclotomicElement:
        return cyclotomic_field_inverse(self.n, element)
