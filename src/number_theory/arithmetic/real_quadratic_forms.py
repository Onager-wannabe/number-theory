"""Reduced indefinite binary quadratic forms of positive nonsquare discriminant."""

from __future__ import annotations

from math import gcd, isqrt


def _validate_discriminant(discriminant: int) -> None:
    if isinstance(discriminant, bool) or not isinstance(discriminant, int):
        raise TypeError("discriminant must be an integer")
    if discriminant <= 0 or isqrt(discriminant) ** 2 == discriminant:
        raise ValueError("discriminant must be positive and nonsquare")
    if discriminant % 4 not in (0, 1):
        raise ValueError("discriminant must be congruent to 0 or 1 modulo 4")


def reduced_indefinite_binary_quadratic_forms(
    discriminant: int,
) -> tuple[tuple[int, int, int], ...]:
    """Enumerate reduced primitive indefinite forms of positive nonsquare discriminant.

    A form (a, b, c) represents ax² + bxy + cy² and has
    discriminant b² - 4ac.

    The reduction convention is:
        0 < b < sqrt(D),
        sqrt(D) - b < 2|a| < sqrt(D) + b.

    Both signs of a are included.
    """
    _validate_discriminant(discriminant)

    limit = isqrt(discriminant)
    forms = []

    for b in range(1, limit + 1):
        if b * b >= discriminant or (b - discriminant) % 2:
            continue

        numerator = (discriminant - b * b) // 4
        for absolute_a in range(1, (limit + b) // 2 + 1):
            if numerator % absolute_a:
                continue
            if not limit - b + 1 <= 2 * absolute_a <= limit + b:
                continue

            for a in (absolute_a, -absolute_a):
                c = (b * b - discriminant) // (4 * a)
                if gcd(abs(a), gcd(b, abs(c))) == 1:
                    forms.append((a, b, c))

    return tuple(sorted(forms))


def indefinite_quadratic_form_successor(
    form: tuple[int, int, int],
) -> tuple[int, int, int]:
    """Return the next reduced form in the indefinite reduction cycle.

    The input must be a reduced primitive form of positive nonsquare
    discriminant. The successor is the rho = tau sigma operation.
    """
    if not isinstance(form, tuple) or len(form) != 3:
        raise TypeError("form must be a tuple of three integers")
    if any(isinstance(value, bool) or not isinstance(value, int) for value in form):
        raise TypeError("form coefficients must be integers")

    a, b, c = form
    discriminant = b * b - 4 * a * c
    _validate_discriminant(discriminant)

    limit = isqrt(discriminant)
    if (
        b <= 0
        or b * b >= discriminant
        or (b - discriminant) % 2
        or not limit - b + 1 <= 2 * abs(a) <= limit + b
        or gcd(abs(a), gcd(b, abs(c))) != 1
    ):
        raise ValueError("form must be reduced and primitive")

    lower = limit - 2 * abs(c) + 1
    modulus = 2 * abs(c)
    next_b = lower + ((-b - lower) % modulus)
    next_c = (next_b * next_b - discriminant) // (4 * c)

    return c, next_b, next_c


def real_quadratic_field_reduced_form_cycles(
    radicand: int,
) -> tuple[tuple[tuple[int, int, int], ...], ...]:
    """Return the reduction cycles representing the narrow ideal classes."""
    from number_theory.arithmetic.quadratic_field import (
        is_squarefree,
        quadratic_field_discriminant,
    )

    if isinstance(radicand, bool) or not isinstance(radicand, int):
        raise TypeError("radicand must be an integer")
    if radicand <= 1 or not is_squarefree(radicand):
        raise ValueError("radicand must be positive, square-free, and greater than 1")

    discriminant = quadratic_field_discriminant(radicand)
    forms = reduced_indefinite_binary_quadratic_forms(discriminant)
    form_set = set(forms)
    unseen = set(forms)
    cycles = []

    while unseen:
        start = min(unseen)
        current = start
        cycle = []

        while current not in cycle:
            if current not in form_set:
                raise ArithmeticError("reduction successor left the reduced form set")
            cycle.append(current)
            unseen.remove(current)
            current = indefinite_quadratic_form_successor(current)

        if current != start:
            raise ArithmeticError("reduction cycles overlap")

        cycles.append(tuple(cycle))

    return tuple(cycles)


def real_quadratic_field_narrow_class_number(radicand: int) -> int:
    """Return the narrow ideal class number of a real quadratic field."""
    return len(real_quadratic_field_reduced_form_cycles(radicand))


def real_quadratic_field_class_number(radicand: int) -> int:
    """Return the ordinary ideal class number of a real quadratic field."""
    from number_theory.arithmetic.quadratic_field import (
        quadratic_field_fundamental_unit,
        quadratic_integer_norm,
    )

    narrow_class_number = real_quadratic_field_narrow_class_number(radicand)
    fundamental_unit = quadratic_field_fundamental_unit(radicand)
    unit_norm = quadratic_integer_norm(radicand, fundamental_unit)

    if unit_norm == -1:
        return narrow_class_number
    if unit_norm == 1:
        if narrow_class_number % 2:
            raise ArithmeticError(
                "narrow class number must be even without a norm -1 unit"
            )
        return narrow_class_number // 2

    raise ArithmeticError("fundamental unit must have norm 1 or -1")


def real_quadratic_form_to_ideal(
    radicand: int,
    form: tuple[int, int, int],
):
    """Map a primitive real quadratic form to its associated ideal lattice.

    The form must have the fundamental discriminant of Q(sqrt(radicand)).
    The returned QuadraticIdeal records the lattice, not a separate orientation.
    """
    from math import gcd

    from number_theory.arithmetic.ideals import (
        QuadraticIdeal,
        quadratic_ideal_product,
        quadratic_principal_ideal,
    )
    from number_theory.arithmetic.quadratic_field import (
        is_squarefree,
        quadratic_field_discriminant,
    )

    if isinstance(radicand, bool) or not isinstance(radicand, int):
        raise TypeError("radicand must be an integer")
    if radicand <= 1 or not is_squarefree(radicand):
        raise ValueError("radicand must be positive, square-free, and greater than 1")

    if not isinstance(form, tuple) or len(form) != 3:
        raise TypeError("form must be a tuple of three integers")
    if any(isinstance(value, bool) or not isinstance(value, int) for value in form):
        raise TypeError("form coefficients must be integers")

    a, b, c = form
    if a == 0:
        raise ValueError("form must have non-zero leading coefficient")

    discriminant = b * b - 4 * a * c
    field_discriminant = quadratic_field_discriminant(radicand)

    if discriminant != field_discriminant:
        raise ValueError("form discriminant must equal the field discriminant")
    if gcd(abs(a), gcd(abs(b), abs(c))) != 1:
        raise ValueError("form must be primitive")

    trace_basis = 1 if radicand % 4 == 1 else 0
    beta_x = (b - trace_basis) // 2

    base = QuadraticIdeal(
        radicand,
        abs(a),
        beta_x % abs(a),
        1,
    )

    if a > 0:
        return base

    sqrt_discriminant = (-trace_basis, 2)
    scaling_ideal = quadratic_principal_ideal(radicand, sqrt_discriminant)
    return quadratic_ideal_product(scaling_ideal, base)
