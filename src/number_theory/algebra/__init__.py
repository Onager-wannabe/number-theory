"""Abstract algebraic protocols and concrete structures."""

from number_theory.algebra.protocols import (
    AdditiveGroup,
    AdditiveMagma,
    CommutativeRing,
    Field,
    IntegralDomain,
    Ring,
)
from number_theory.algebra.structures import (
    CyclotomicField,
    QuadraticField,
    QuadraticIntegerRing,
)

__all__ = [
    "AdditiveMagma",
    "AdditiveGroup",
    "CommutativeRing",
    "CyclotomicField",
    "Field",
    "IntegralDomain",
    "QuadraticField",
    "QuadraticIntegerRing",
    "Ring",
]
