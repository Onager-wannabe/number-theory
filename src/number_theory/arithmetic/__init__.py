"""Elementary arithmetic algorithms."""

from number_theory.arithmetic.gcd import (
    extended_gcd,
    gcd_euclidean,
    gcd_recursive,
)
from number_theory.arithmetic.lcm import lcm
from number_theory.arithmetic.modular import mod_inverse

__all__ = [
    "extended_gcd",
    "gcd_euclidean",
    "gcd_recursive",
    "lcm",
    "mod_inverse",
]
