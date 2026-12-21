# Legendre Symbol

## Definition

The Legendre symbol describes whether an integer is a quadratic residue modulo an odd prime.

For an integer `a` and an odd prime `p`, the Legendre symbol is defined as

$$
\left(\frac{a}{p}\right) =
\begin{cases}
0 & \text{if } p \mid a,\\
1 & \text{if } a \text{ is a quadratic residue modulo } p,\\
-1 & \text{if } a \text{ is a quadratic non-residue modulo } p.
\end{cases}
$$

A quadratic residue modulo `p` is an integer congruent to a square modulo `p`.
That is, `a` is a quadratic residue if there exists an integer `x` such that

$$
x^2 \equiv a \pmod p.
$$

## Euler's Criterion

For an odd prime `p`, Euler's criterion gives an efficient way to determine
the Legendre symbol:

$$
\left(\frac{a}{p}\right)
\equiv a^{(p-1)/2} \pmod p.
$$

The modular result is interpreted as follows:

- `0` if the result is congruent to zero modulo `p`.
- `1` if the result is congruent to one modulo `p`.
- `-1` if the result is congruent to minus one modulo `p`.

## Properties

### Multiplicativity

The Legendre symbol is multiplicative in its numerator:

$$
\left(\frac{ab}{p}\right)
=
\left(\frac{a}{p}\right)
\left(\frac{b}{p}\right).
$$

### Periodicity

The value depends only on the numerator modulo `p`:

$$
\left(\frac{a+kp}{p}\right)
=
\left(\frac{a}{p}\right)
$$

for every integer `k`.

### Special values

For every odd prime `p`:

$$
\left(\frac{1}{p}\right)=1
$$

and

$$
\left(\frac{0}{p}\right)=0.
$$

For the numerator `-1`:

$$
\left(\frac{-1}{p}\right)
=
(-1)^{(p-1)/2}.
$$

## Relationship to the Jacobi Symbol

The Legendre symbol is a special case of the Jacobi symbol.

When `p` is an odd prime:

$$
\left(\frac{a}{p}\right)_{\text{Legendre}}
=
\left(\frac{a}{p}\right)_{\text{Jacobi}}.
$$

For composite odd denominators, the Jacobi symbol is still defined, but
a value of `1` does not necessarily mean that the numerator is a quadratic
residue.

The Legendre symbol therefore requires an explicit primality check.

## Examples

For `p = 7`, the squares modulo seven are

$$
1^2 \equiv 1,\quad
2^2 \equiv 4,\quad
3^2 \equiv 2 \pmod 7.
$$

The non-zero quadratic residues are therefore `1`, `2`, and `4`.

Consequently:

$$
\left(\frac{2}{7}\right)=1
$$

$$
\left(\frac{3}{7}\right)=-1
$$

$$
\left(\frac{7}{7}\right)=0.
$$

## Python API

The library provides:

```python
from number_theory import legendre_symbol

print(legendre_symbol(2, 7))  # 1
print(legendre_symbol(3, 7))  # -1
print(legendre_symbol(7, 7))  # 0
print(legendre_symbol(-1, 7))  # -1
```

The denominator must be an odd prime.

### Errors

- `TypeError` is raised if either argument is not an integer or is a boolean.
- `ValueError` is raised if the denominator is not an odd prime.

## Implementation

The implementation validates the arguments, checks primality using
`is_prime`, and delegates the calculation to the existing `jacobi_symbol`
implementation.

This avoids duplicating the binary reciprocity algorithm.

## Complexity

The primality check uses trial division and takes

$$
O(\sqrt{p})
$$

divisor checks in the worst case.

The Jacobi-symbol calculation takes

$$
O(\log p)
$$

arithmetic steps.

The overall complexity is therefore dominated by the primality check.
