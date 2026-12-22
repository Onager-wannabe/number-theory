"""Examples of multiplicative orders and primitive roots."""

from number_theory import (
    euler_totient,
    is_primitive_root,
    multiplicative_order,
    primitive_roots,
)


def demonstrate_multiplicative_orders() -> None:
    """Display multiplicative orders for selected values."""
    print("MULTIPLICATIVE ORDERS")
    print("=" * 60)

    examples = [
        (2, 7),
        (3, 7),
        (2, 9),
        (2, 15),
        (7, 16),
        (3, 8),
    ]

    for a, modulus in examples:
        order = multiplicative_order(a, modulus)
        print(f"ord_{modulus}({a}) = {order}")


def demonstrate_primitive_roots() -> None:
    """Display primitive-root tests and enumerate primitive roots."""
    print("\nPRIMITIVE ROOTS")
    print("=" * 60)

    candidates = [
        (3, 7),
        (2, 7),
        (2, 9),
        (3, 10),
        (3, 8),
    ]

    for a, modulus in candidates:
        result = is_primitive_root(a, modulus)
        print(f"{a} is {'a' if result else 'not a'} primitive root modulo {modulus}")


def demonstrate_primitive_root_enumeration() -> None:
    """Enumerate primitive roots and verify their expected count."""
    print("\nENUMERATION OF PRIMITIVE ROOTS")
    print("=" * 60)

    moduli = [7, 9, 10, 11, 12, 14, 16, 25, 27]

    for modulus in moduli:
        roots = primitive_roots(modulus)

        if roots:
            expected_count = euler_totient(euler_totient(modulus))
            print(
                f"modulus = {modulus:2d}: "
                f"roots = {roots}, "
                f"count = {len(roots)}, "
                f"expected = {expected_count}"
            )
        else:
            print(f"modulus = {modulus:2d}: no primitive roots")


def main() -> None:
    """Run all examples."""
    demonstrate_multiplicative_orders()
    demonstrate_primitive_roots()
    demonstrate_primitive_root_enumeration()


if __name__ == "__main__":
    main()
