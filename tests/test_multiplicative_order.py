from math import gcd

import pytest

from number_theory import (
    is_primitive_root,
    multiplicative_order,
    primitive_roots,
)


class TestMultiplicativeOrder:
    @pytest.mark.parametrize(
        ("a", "modulus", "expected"),
        [
            (2, 7, 3),
            (3, 7, 6),
            (5, 7, 6),
            (2, 9, 6),
            (2, 15, 4),
            (3, 10, 4),
            (7, 16, 2),
            (3, 8, 2),
            (1, 13, 1),
            (-2, 7, 6),
            (10, 7, 6),
        ],
    )
    def test_known_orders(self, a, modulus, expected):
        assert multiplicative_order(a, modulus) == expected

    def test_order_divides_carmichael_lambda(self):
        from number_theory import carmichael_lambda

        for modulus in range(2, 50):
            for a in range(1, modulus):
                if gcd(a, modulus) == 1:
                    order = multiplicative_order(a, modulus)
                    assert carmichael_lambda(modulus) % order == 0

    @pytest.mark.parametrize(
        ("a", "modulus"),
        [
            (2, 4),
            (3, 9),
            (6, 15),
        ],
    )
    def test_non_coprime_arguments_raise_value_error(self, a, modulus):
        with pytest.raises(ValueError, match="coprime"):
            multiplicative_order(a, modulus)

    @pytest.mark.parametrize(
        ("a", "modulus"),
        [
            (1, 1),
            (0, 7),
            (True, 7),
            (2, True),
            (2.5, 7),
            (2, 7.5),
        ],
    )
    def test_invalid_arguments(self, a, modulus):
        if isinstance(a, bool) or isinstance(modulus, bool):
            with pytest.raises(TypeError):
                multiplicative_order(a, modulus)
        elif not isinstance(a, int) or not isinstance(modulus, int):
            with pytest.raises(TypeError):
                multiplicative_order(a, modulus)
        else:
            with pytest.raises(ValueError):
                multiplicative_order(a, modulus)


class TestPrimitiveRoots:
    @pytest.mark.parametrize(
        ("a", "modulus", "expected"),
        [
            (3, 7, True),
            (5, 7, True),
            (2, 7, False),
            (3, 10, True),
            (2, 9, True),
            (3, 8, False),
            (1, 2, True),
            (1, 4, False),
            (2, 5, True),
            (-2, 5, True),
            (8, 7, False),
        ],
    )
    def test_is_primitive_root(self, a, modulus, expected):
        assert is_primitive_root(a, modulus) is expected

    @pytest.mark.parametrize(
        ("modulus", "expected"),
        [
            (2, [1]),
            (3, [2]),
            (4, [3]),
            (5, [2, 3]),
            (7, [3, 5]),
            (8, []),
            (9, [2, 5]),
            (10, [3, 7]),
            (11, [2, 6, 7, 8]),
            (12, []),
            (14, [3, 5]),
            (16, []),
            (18, [5, 11]),
            (25, [2, 3, 8, 12, 13, 17, 22, 23]),
        ],
    )
    def test_primitive_roots(self, modulus, expected):
        assert primitive_roots(modulus) == expected

    def test_number_of_primitive_roots(self):
        from number_theory import euler_totient

        for modulus in range(2, 100):
            roots = primitive_roots(modulus)
            if roots:
                assert len(roots) == euler_totient(euler_totient(modulus))

    @pytest.mark.parametrize("modulus", [0, 1, -2, True, 2.5])
    def test_invalid_modulus(self, modulus):
        if isinstance(modulus, bool) or not isinstance(modulus, int):
            with pytest.raises(TypeError):
                primitive_roots(modulus)
        else:
            with pytest.raises(ValueError):
                primitive_roots(modulus)

    @pytest.mark.parametrize(
        ("a", "modulus"),
        [
            (2, 0),
            (2, 1),
            (2, -7),
            (True, 7),
            (2.5, 7),
        ],
    )
    def test_invalid_arguments_for_is_primitive_root(self, a, modulus):
        if isinstance(a, bool) or isinstance(modulus, bool):
            with pytest.raises(TypeError):
                is_primitive_root(a, modulus)
        elif not isinstance(a, int) or not isinstance(modulus, int):
            with pytest.raises(TypeError):
                is_primitive_root(a, modulus)
        else:
            with pytest.raises(ValueError):
                is_primitive_root(a, modulus)
