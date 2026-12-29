# Polynomial Invariants

This document introduces polynomial resultants and their implementation in the library.

## 1. Polynomial representation

Polynomials are represented by tuples of coefficients in ascending order of degree.

For example,

$$
f(x)=a_0+a_1x+\cdots+a_mx^m
$$

is represented by

```python
(a_0, a_1, ..., a_m)
```

The empty tuple represents the zero polynomial. Coefficients may be integers or rational numbers represented by `Fraction`.

## 2. The resultant

Let

$$
f(x)=a_mx^m+\cdots+a_0
$$

and

$$
g(x)=b_nx^n+\cdots+b_0
$$

be nonzero polynomials over the rational numbers.

Their resultant is the determinant of their Sylvester matrix:

$$
\mathrm{Res}(f,g)=\det(\mathrm{Syl}(f,g)).
$$

For two quadratic polynomials, the Sylvester matrix is

$$
\mathrm{Syl}(f,g)=\begin{pmatrix}a_2&a_1&a_0&0\\0&a_2&a_1&a_0\\b_2&b_1&b_0&0\\0&b_2&b_1&b_0\end{pmatrix}.
$$

The resultant is zero if and only if the polynomials have a common root over the algebraic closure.

The resultant satisfies the symmetry relation

$$
\mathrm{Res}(g,f)=(-1)^{mn}\mathrm{Res}(f,g).
$$

In particular, the resultant is symmetric when at least one polynomial has even degree.

## 3. Worked example: two linear polynomials

Consider

$$
f(x)=x-1
$$

and

$$
g(x)=x-2.
$$

Their coefficient tuples are:

```python
f = (-1, 1)
g = (-2, 1)
```

The Sylvester matrix is

$$
\begin{pmatrix}1&-1\\1&-2\end{pmatrix}.
$$

Its determinant is

$$
\mathrm{Res}(f,g)=1\cdot(-2)-1\cdot(-1)=-1.
$$

Thus,

$$
\mathrm{Res}(x-1,x-2)=-1.
$$

The result can be computed directly using the library:

```python
from number_theory import polynomial_resultant

f = (-1, 1)
g = (-2, 1)

print(polynomial_resultant(f, g))
```

Output:

```text
-1
```

## 4. Worked example: polynomials with a common root

Consider

$$
f(x)=x^2-1
$$

and

$$
g(x)=x-1.
$$

Since

$$
f(x)=(x-1)(x+1),
$$

the polynomials share the root $$x=1$$. Consequently,

$$
\mathrm{Res}(f,g)=0.
$$

The library calculation is:

```python
polynomial_resultant((-1, 0, 1), (-1, 1))
```

Output:

```text
0
```

## 5. Exact arithmetic and implementation

The public implementation computes the resultant using an exact integer subresultant polynomial remainder sequence. It does not construct the Sylvester matrix or use rational Gaussian elimination.

A separate determinant implementation is retained as a private reference algorithm for independent testing and benchmarking. It constructs the Sylvester matrix using rational coefficients and computes its determinant through Gaussian elimination.

Both implementations use exact arithmetic and introduce no floating-point approximations. For the determinant reference algorithm, polynomials of degrees $$m$$ and $$n$$ produce a Sylvester matrix of dimension $$(m+n)\times(m+n)$$. Its determinant computation has cubic arithmetic complexity in the matrix dimension, excluding the additional cost of rational-number operations.

The implementation handles constant polynomials separately. For nonzero constants $$c$$ and $$d$$,

$$
\mathrm{Res}(c,g)=c^{\deg(g)}
$$

and

$$
\mathrm{Res}(f,d)=d^{\deg(f)}.
$$

The resultant of two nonzero constant polynomials is defined as $$1$$. If either polynomial is zero, the resultant is defined as $$0$$.

## 6. Subresultant algorithm

The public implementation computes resultants using an integer
subresultant polynomial remainder sequence (PRS). This avoids the
rational Gaussian elimination required by a direct determinant
calculation and substantially reduces coefficient growth in the
tested higher-degree cases.

The input coefficients are converted to exact rational values.
Their denominators are cleared, and the resulting integer
polynomials are made primitive by removing their integer contents.
The subresultant PRS is computed using pseudo-remainders and exact
scalar divisions. Finally, the resultant is rescaled to account
for the removed contents and denominators.

The implementation uses integer arithmetic internally and does not
introduce floating-point approximations. The sign is adjusted when
the input degree ordering differs from the ordering used by the
subresultant recurrence, preserving the standard convention

$$
\mathrm{Res}(g,f)=(-1)^{\deg(f)\deg(g)}\mathrm{Res}(f,g).
$$

The determinant implementation is retained as a private,
independent reference algorithm for testing and benchmarking. It
is not used by the public function.

The public API can be used as follows:

    from fractions import Fraction
    from number_theory import polynomial_resultant

    f = (Fraction(1, 3), Fraction(2, 5), 1)
    g = (2, -3, 0, -2)

    print(polynomial_resultant(f, g))

The function returns an exact Fraction. Integer results are
represented as fractions with denominator one.

The subresultant algorithm is particularly advantageous as the
degrees increase. Its practical performance depends on coefficient
sizes as well as polynomial degrees; benchmark results are
documented in docs/benchmarks.md.

## 7. Polynomial discriminants

The discriminant measures whether a polynomial has repeated roots.
For a polynomial of degree $$n$$,

$$
f(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_0,
$$

with $$a_n\neq0$$, its discriminant is defined by

$$
\mathrm{Disc}(f)=
(-1)^{n(n-1)/2}\frac{\mathrm{Res}(f,f')}{a_n},
$$

where $$f'$$ is the formal derivative. The discriminant is zero
if and only if the polynomial has a repeated root over the
algebraic closure.

For a quadratic polynomial $$f(x)=ax^2+bx+c$$, this reduces to

$$
\mathrm{Disc}(f)=b^2-4ac.
$$

A positive, negative or zero quadratic discriminant corresponds
respectively to two distinct real roots, no real roots, or a
repeated real root.

### Worked example

Consider

$$
f(x)=x^2-1.
$$

Its derivative is $$f'(x)=2x$$, and its resultant is

$$
\mathrm{Res}(f,f')=-4.
$$

Since the degree is two and the leading coefficient is one,

$$
\mathrm{Disc}(f)=(-1)^1\frac{-4}{1}=4.
$$

The library calculation is:

```python
from number_theory import polynomial_discriminant

print(polynomial_discriminant((-1, 0, 1)))
```

Output:

```text
4
```

A repeated-root example is

$$
g(x)=(x-1)^3=x^3-3x^2+3x-1.
$$

Its discriminant is zero, as expected.

### API and conventions

The public function `polynomial_discriminant` accepts a tuple of
integer or `Fraction` coefficients in ascending order of degree.
It returns an exact `Fraction`, with no floating-point arithmetic.

The empty tuple and any tuple representing the zero polynomial
have discriminant zero. A nonzero constant polynomial has
discriminant one. Trailing zero coefficients are ignored, and
degree-one polynomials have discriminant one.

For positive degree, the implementation differentiates the
normalised polynomial and reuses the exact public resultant
implementation. Consequently, the discriminant calculation
inherits the resultant implementation's rational input handling
and subresultant algorithm.

A worked executable example is available at
`examples/polynomial_discriminant.py`. Performance measurements
against SymPy are documented in `docs/benchmarks.md`.
