from number_theory import (
    extended_gcd,
    gcd_euclidean,
    gcd_recursive,
)
from number_theory.arithmetic import (
    extended_gcd as arithmetic_extended_gcd,
)
from number_theory.arithmetic import (
    gcd_euclidean as arithmetic_gcd_euclidean,
)
from number_theory.arithmetic import (
    gcd_recursive as arithmetic_gcd_recursive,
)


def test_top_level_exports():
    assert gcd_euclidean(252, 105) == 21
    assert gcd_recursive(252, 105) == 21
    assert extended_gcd(252, 105) == (21, -2, 5)


def test_arithmetic_exports():
    assert arithmetic_gcd_euclidean(252, 105) == 21
    assert arithmetic_gcd_recursive(252, 105) == 21
    assert arithmetic_extended_gcd(252, 105) == (21, -2, 5)


def test_top_level_all():
    from number_theory import __all__

    assert set(__all__) == {
        "extended_gcd",
        "gcd_euclidean",
        "gcd_recursive",
        "lcm",
        "mod_inverse",
    }


def test_arithmetic_all():
    from number_theory.arithmetic import __all__

    assert set(__all__) == {
        "extended_gcd",
        "gcd_euclidean",
        "gcd_recursive",
        "lcm",
        "mod_inverse",
    }
