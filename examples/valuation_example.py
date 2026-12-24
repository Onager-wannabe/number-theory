"""Examples of prime-adic, factorial, and binomial valuations."""

from math import comb

from number_theory import (
    binomial_valuation,
    factorial_valuation,
    p_adic_valuation,
)


def main() -> None:
    print("Prime-adic valuations")
    print("=====================")

    for n, p in [(360, 2), (360, 3), (360, 5), (1024, 2), (-625, 5)]:
        print(f"v_{p}({n}) = {p_adic_valuation(n, p)}")

    print("\nFactorial valuations")
    print("====================")

    for n, p in [(10, 2), (10, 3), (20, 5), (100, 2)]:
        print(f"v_{p}({n}!) = {factorial_valuation(n, p)}")

    print("\nBinomial valuations")
    print("===================")

    examples = [(10, 5, 2), (10, 5, 3), (20, 10, 5), (100, 40, 2)]

    for n, k, p in examples:
        value = binomial_valuation(n, k, p)
        coefficient = comb(n, k)
        print(f"v_{p}(C({n}, {k})) = {value}  (C({n}, {k}) = {coefficient})")

    print("\nKummer's theorem")
    print("================")
    n, k, p = 10, 5, 2
    print(f"The exponent of {p} in C({n}, {k}) is {binomial_valuation(n, k, p)}.")
    print("This equals the number of carries when adding k and n-k in base p.")


if __name__ == "__main__":
    main()
