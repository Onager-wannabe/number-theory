"""Structural protocols for abstract algebraic structures."""

from typing import Protocol, TypeVar, runtime_checkable

ElementT = TypeVar("ElementT")


@runtime_checkable
class AdditiveMagma(Protocol[ElementT]):
    """A set equipped with a binary addition operation."""

    def add(self, left: ElementT, right: ElementT) -> ElementT:
        """Add two elements."""
        ...


@runtime_checkable
class AdditiveGroup(AdditiveMagma[ElementT], Protocol[ElementT]):
    """An additive group of elements."""

    @property
    def zero(self) -> ElementT:
        """Return the additive identity."""
        ...

    def negate(self, element: ElementT) -> ElementT:
        """Return the additive inverse of an element."""
        ...


@runtime_checkable
class Ring(AdditiveGroup[ElementT], Protocol[ElementT]):
    """A unital ring, not necessarily commutative."""

    @property
    def one(self) -> ElementT:
        """Return the multiplicative identity."""
        ...

    def multiply(self, left: ElementT, right: ElementT) -> ElementT:
        """Multiply two elements."""
        ...


@runtime_checkable
class CommutativeRing(Ring[ElementT], Protocol[ElementT]):
    """A ring whose multiplication is commutative."""


@runtime_checkable
class IntegralDomain(CommutativeRing[ElementT], Protocol[ElementT]):
    """A commutative ring with identity and no zero divisors."""


@runtime_checkable
class Field(IntegralDomain[ElementT], Protocol[ElementT]):
    """A commutative field."""

    def inverse(self, element: ElementT) -> ElementT:
        """Return the multiplicative inverse of a non-zero element."""
        ...
