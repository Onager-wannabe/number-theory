"""Examples of linear Diophantine equations and Pell equations."""

from number_theory import (
    continued_fraction_sqrt,
    pell_fundamental_solution,
    pell_solutions,
    solve_linear_diophantine,
)


def main() -> None:
    print("LINEAR DIOPHANTINE EQUATIONS")
    print("=" * 60)

    equations = [
        (15, 21, 6),
        (12, 18, 7),
        (7, 5, 1),
        (0, 0, 0),
    ]

    for a, b, c in equations:
        solution = solve_linear_diophantine(a, b, c)
        if solution is None:
            print(f"{a}x + {b}y = {c}: no integer solutions")
        else:
            x, y = solution
            print(f"{a}x + {b}y = {c}: (x, y) = ({x}, {y})")

    print("\nCONTINUED FRACTIONS OF SQUARE ROOTS")
    print("=" * 60)

    for d in [2, 3, 5, 7, 13, 23]:
        a0, period = continued_fraction_sqrt(d)
        print(f"sqrt({d}) = [{a0}; overline({', '.join(map(str, period))})]")

    print("\nFUNDAMENTAL PELL SOLUTIONS")
    print("=" * 60)

    for d in [2, 3, 5, 6, 7, 13]:
        x, y = pell_fundamental_solution(d)
        print(f"d = {d:>2}: ({x}, {y}), x^2 - {d}y^2 = {x * x - d * y * y}")

    print("\nFIRST PELL SOLUTIONS")
    print("=" * 60)

    d = 2
    for index, (x, y) in enumerate(pell_solutions(d, 6), start=1):
        print(f"{index}: ({x}, {y}), {x}^2 - {d}*{y}^2 = {x * x - d * y * y}")


if __name__ == "__main__":
    main()
