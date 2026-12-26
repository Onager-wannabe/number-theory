"""Examples of exact arithmetic in cyclotomic fields."""

from fractions import Fraction

from number_theory import (
    cyclotomic_field_add,
    cyclotomic_field_conjugates,
    cyclotomic_field_degree,
    cyclotomic_field_inverse,
    cyclotomic_field_multiply,
    cyclotomic_field_norm,
    cyclotomic_field_reduce,
    cyclotomic_field_trace,
)


def main() -> None:
    n = 5
    one = (1,)
    zeta = (0, 1)

    print(f"Degree of Q(zeta_{n}): {cyclotomic_field_degree(n)}")

    relation = cyclotomic_field_reduce(n, (1, 1, 1, 1, 1))
    print(f"Phi_{n}(zeta_{n}) = {relation}")

    zeta_squared = cyclotomic_field_multiply(n, zeta, zeta)
    zeta_cubed = cyclotomic_field_multiply(n, zeta_squared, zeta)
    product = cyclotomic_field_multiply(n, zeta_squared, zeta_cubed)
    print(f"zeta_{n}^2 * zeta_{n}^3 = {product}")

    print(f"1 + zeta_{n} = {cyclotomic_field_add(n, one, zeta)}")

    reduced = cyclotomic_field_reduce(n, (0, 0, 0, 0, 1))
    print(f"zeta_{n}^4 = {reduced}")

    rational_example = cyclotomic_field_reduce(
        n,
        (Fraction(1, 2), Fraction(2), Fraction(-1, 3)),
    )
    print(f"Rational element = {rational_example}")

    alpha = (1, -1)
    inverse = cyclotomic_field_inverse(n, alpha)
    inverse_product = cyclotomic_field_multiply(n, alpha, inverse)
    print(f"alpha = {alpha}")
    print(f"Conjugates: {cyclotomic_field_conjugates(n, alpha)}")
    print(f"Trace: {cyclotomic_field_trace(n, alpha)}")
    print(f"Norm: {cyclotomic_field_norm(n, alpha)}")
    print(f"(1 - zeta_{n})^(-1) = {inverse}")
    print(f"(1 - zeta_{n}) * inverse = {inverse_product}")
    assert inverse_product == (Fraction(1),)


if __name__ == "__main__":
    main()
