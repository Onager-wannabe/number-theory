# Jacobi Symbol

The Jacobi symbol is a generalisation of the Legendre symbol to any positive odd denominator.

## Definition

Let $$n$$ be a positive odd integer with prime factorisation

$$
n = p_1^{e_1}p_2^{e_2}\cdots p_r^{e_r}.
$$

The Jacobi symbol is defined by

$$
\left(\frac{a}{n}\right)
=
\prod_{i=1}^{r}
\left(\frac{a}{p_i}\right)^{e_i},
$$

where each factor on the right is a Legendre symbol.

For an odd prime $$p$$, the Legendre symbol is

$$
\left(\frac{a}{p}\right)
=
\begin{cases}
0 & p \mid a,\\
1 & a \text{ is a non-zero quadratic residue modulo }p,\\
-1 & \text{otherwise}.
\end{cases}
$$

The Jacobi symbol always belongs to $$\{-1,0,1\}$$.

## Calculation

Factoring the denominator is not necessary to calculate the Jacobi symbol. The implementation uses repeated reduction, removal of factors of two, and quadratic reciprocity.

The supplementary law for the factor two is

$$
\left(\frac{2}{n}\right)
=
(-1)^{(n^2-1)/8}.
$$

For positive odd $$a$$ and $$n$$, quadratic reciprocity gives

$$
\left(\frac{a}{n}\right)
\left(\frac{n}{a}\right)
=
(-1)^{\frac{a-1}{2}\frac{n-1}{2}}
$$

when $$a$$ and $$n$$ are coprime.

These identities allow the arguments to be exchanged and reduced in a manner similar to the Euclidean algorithm.

## Properties

For positive odd integers $$m$$ and $$n$$, and integers $$a$$ and $$b$$:

- Periodicity in the numerator:

  $$
  \left(\frac{a+kn}{n}\right)=\left(\frac{a}{n}\right).
  $$

- Multiplicativity in the numerator:

  $$
  \left(\frac{ab}{n}\right)
  =
  \left(\frac{a}{n}\right)
  \left(\frac{b}{n}\right).
  $$

- Multiplicativity in the denominator:

  $$
  \left(\frac{a}{mn}\right)
  =
  \left(\frac{a}{m}\right)
  \left(\frac{a}{n}\right).
  $$

  when $$m$$ and $$n$$ are coprime positive odd integers.

- If $$\gcd(a,n)>1$$, then the Jacobi symbol is zero.

## Jacobi Symbol Versus Legendre Symbol

When the denominator is an odd prime, the Jacobi symbol is exactly the Legendre symbol.

For composite denominators, however, a Jacobi symbol of 1 does not necessarily mean that the numerator is a quadratic residue modulo the denominator.

For example,

$$
\left(\frac{2}{15}\right)
=
\left(\frac{2}{3}\right)
\left(\frac{2}{5}\right)
=
(-1)(-1)=1.
$$

Nevertheless, 2 is not a quadratic residue modulo 15.

This distinction is important in algorithms such as primality tests.

## Examples

```python
from number_theory import jacobi_symbol

print(jacobi_symbol(2, 15))  # 1
print(jacobi_symbol(11, 15))  # -1
print(jacobi_symbol(3, 15))  # 0
print(jacobi_symbol(5, 21))  # 1
```

## API

```python
jacobi_symbol(a: int, n: int) -> int
```

Arguments:

- `a`: Integer numerator. Negative values are supported.
- `n`: Positive odd integer denominator.

Returns:

- `-1`, `0`, or `1`, according to the Jacobi symbol.

Raises:

- `TypeError` if either argument is not an integer or is a boolean.
- `ValueError` if the denominator is not a positive odd integer.

The implementation takes $$O(\log n)$$ arithmetic steps and uses $$O(1)$$ auxiliary space.
