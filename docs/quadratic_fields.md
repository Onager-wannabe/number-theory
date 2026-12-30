# Quadratic Number Fields

## 1. Definition

A quadratic number field is a degree-two extension

$$
K=\mathbb Q(\sqrt d),
$$

where d is a square-free integer different from 0 and 1.

Positive d gives a real quadratic field; negative d gives an imaginary quadratic field.

## 2. Ring of integers

The ring of integers is

$$
\mathcal O_K= \begin{cases} \mathbb Z[(1+\sqrt d)/2],&d\equiv1\pmod4,\\ \mathbb Z[\sqrt d],&d\not\equiv1\pmod4. \end{cases}
$$

The corresponding integral bases are $$\{1,(1+\sqrt d)/2\}$$ and $$\{1,\sqrt d\}$$.

## 3. Field discriminant

The field discriminant is

$$
\Delta_K= \begin{cases} d,&d\equiv1\pmod4,\\ 4d,&d\not\equiv1\pmod4. \end{cases}
$$

For an integral basis $$\{\omega_1,\omega_2\}$$, the discriminant is the determinant of the trace matrix:

$$
\Delta_K=\det\left(\mathrm{Tr}_{K/\mathbb Q}(\omega_i\omega_j)\right).
$$

## 4. Examples

| Field | Integral basis | Discriminant |
|---|---|---:|
| $$\mathbb Q(\sqrt2)$$ | $$\{1,\sqrt2\}$$ | 8 |
| $$\mathbb Q(\sqrt5)$$ | $$\{1,(1+\sqrt5)/2\}$$ | 5 |
| $$\mathbb Q(\sqrt{-1})$$ | $$\{1,\sqrt{-1}\}$$ | -4 |
| $$\mathbb Q(\sqrt{-3})$$ | $$\{1,(1+\sqrt{-3})/2\}$$ | -3 |
| $$\mathbb Q(\sqrt{-5})$$ | $$\{1,\sqrt{-5}\}$$ | -20 |

## 5. Python API

The module `number_theory.arithmetic.quadratic_field` provides:

- `is_squarefree(n)`
- `quadratic_field_discriminant(d)`
- `quadratic_field_integral_basis(d)`
- `quadratic_field_add(d, alpha, beta)`
- `quadratic_field_multiply(d, alpha, beta)`
- `quadratic_field_inverse(d, element)`
- `quadratic_field_conjugate(d, element)`
- `quadratic_field_trace(d, element)`
- `quadratic_field_norm(d, element)`

For example, `quadratic_field_discriminant(5)` returns 5, while `quadratic_field_discriminant(2)` returns 8.

The radicand must be square-free and different from zero and one. Invalid types raise `TypeError`; invalid radicands raise `ValueError`.

## 6. Complexity

The square-free test uses trial division up to the square root of the absolute input, giving worst-case time proportional to $$\sqrt{|n|}$$. The discriminant and integral-basis functions are dominated by this validation.

## 7. Further directions

Possible extensions include units and Dirichlet's unit theorem, and class groups for real quadratic fields. Class groups for imaginary quadratic fields are implemented through binary quadratic forms; see [Class Groups of Imaginary Quadratic Fields](class_groups.md).

## 8. Conjugation, Trace, and Norm

Let

$$
K = \mathbb{Q}(\sqrt{d}),
$$

where $$d$$ is a square-free integer different from $$0$$ and $$1$$. Every element of $$K$$ can be written uniquely as

$$
\alpha = a + b\sqrt{d}, \qquad a,b\in\mathbb{Q}.
$$

In the implementation, an element is represented by the tuple `(a, b)`, where each coefficient is an integer or a `fractions.Fraction`. Floating-point coefficients are rejected to preserve exact arithmetic. This is the representation in the power basis $$1,\sqrt{d}$$, not necessarily in the integral basis of the ring of integers.

### Algebraic conjugation

The algebraic conjugate of $$\alpha$$ is obtained by replacing $$\sqrt{d}$$ with $$-\sqrt{d}$$:

$$
\overline{\alpha}=a-b\sqrt{d}.
$$

Conjugation is an involution:

$$
\overline{\overline{\alpha}}=\alpha.
$$

It also preserves addition and multiplication:

$$
\overline{\alpha+\beta} =\overline{\alpha}+\overline{\beta}, \qquad \overline{\alpha\beta} =\overline{\alpha}\,\overline{\beta}.
$$

The function `quadratic_field_conjugate(d, element)` returns the tuple representing the conjugate.

### Field trace

The field trace is the sum of an element and its conjugate:

$$
\mathrm{Tr}_{K/\mathbb{Q}}(\alpha) =\alpha+\overline{\alpha} =2a.
$$

Thus the trace always belongs to $$\mathbb{Q}$$. It is linear over $$\mathbb{Q}$$:

$$
\mathrm{Tr}(\alpha+\beta) =\mathrm{Tr}(\alpha)+\mathrm{Tr}(\beta),
$$

and

$$
\mathrm{Tr}(q\alpha) =q\mathrm{Tr}(\alpha) \qquad (q\in\mathbb{Q}).
$$

The function `quadratic_field_trace(d, element)` returns the trace.

### Field norm

The field norm is the product of an element and its conjugate:

$$
N_{K/\mathbb{Q}}(\alpha) =\alpha\overline{\alpha} =(a+b\sqrt{d})(a-b\sqrt{d}) =a^2-db^2.
$$

The norm is multiplicative:

$$
N(\alpha\beta)=N(\alpha)N(\beta).
$$

For every non-zero element $$\alpha=a+b\sqrt{d}$$, its norm is non-zero. To see this, suppose that

$$
a^2-db^2=0.
$$

If $$b\neq 0$$, this would imply $$d=(a/b)^2$$, contradicting the fact that $$d$$ is square-free and different from 1. Hence $$b=0$$, which also gives $$a=0$$. Thus the norm can vanish only for the zero element.

The inverse of every non-zero element is therefore

$$
\alpha^{-1} =\frac{\overline{\alpha}}{N(\alpha)}.
$$

The function `quadratic_field_norm(d, element)` returns the norm.

### Addition, multiplication, and inversion

For two elements

$$
\alpha=a+b\sqrt d, \qquad \beta=c+e\sqrt d,
$$

addition is coordinate-wise:

$$
\alpha+\beta=(a+c)+(b+e)\sqrt d.
$$

Multiplication uses the relation $$(\sqrt d)^2=d$$:

$$
\alpha\beta=(ac+dbe)+(ae+bc)\sqrt d.
$$

The functions `quadratic_field_add(d, alpha, beta)` and
`quadratic_field_multiply(d, alpha, beta)` implement these operations
in rational power-basis coordinates. They accept integer and
`fractions.Fraction` coefficients and preserve integer results where
possible.

For every non-zero element, inversion is given by

$$
\alpha^{-1} = \frac{a-b\sqrt d}{a^2-db^2}.
$$

The function `quadratic_field_inverse(d, element)` implements this
formula using exact rational arithmetic. It returns a pair of
`fractions.Fraction` coefficients. Attempting to invert the zero
element raises `ValueError`.

### Example

Consider the field $$\mathbb{Q}(\sqrt{2})$$ and the element

$$
\alpha=3+2\sqrt{2}.
$$

Its conjugate is

$$
\overline{\alpha}=3-2\sqrt{2},
$$

its trace is

$$
\mathrm{Tr}(\alpha)=6,
$$

and its norm is

$$
N(\alpha)=3^2-2\cdot 2^2=1.
$$

Consequently,

$$
\alpha^{-1}=\overline{\alpha}=3-2\sqrt{2}.
$$

### Public API

The following functions are available from both `number_theory` and `number_theory.arithmetic`:

- `quadratic_field_add(d, alpha, beta)`
- `quadratic_field_multiply(d, alpha, beta)`
- `quadratic_field_inverse(d, element)`
- `quadratic_field_conjugate(d, element)`
- `quadratic_field_trace(d, element)`
- `quadratic_field_norm(d, element)`

These functions validate the radicand and the rational coefficients supplied in their element arguments. Coefficients may be integers or `fractions.Fraction` instances; floating-point values are rejected. The inverse function also rejects the zero element.

## 9. Arithmetic in the Integral Basis

The power-basis representation used above is convenient for general field
elements. The ring of integers, however, is most naturally represented in its
integral basis.

Write an element as

$$
\alpha=x+y\omega, \qquad x,y\in\mathbb{Z},
$$

where

$$
\omega= \begin{cases} (1+\sqrt{d})/2, & d\equiv 1\pmod 4,\\ \sqrt{d}, & d\not\equiv 1\pmod 4. \end{cases}
$$

The implementation represents such an element by the integer tuple `(x, y)`.
This representation is distinct from the rational power-basis tuple used by
`quadratic_field_conjugate`, `quadratic_field_trace`, and
`quadratic_field_norm`.

### Addition

Addition is coordinate-wise:

$$
(x+y\omega)+(u+v\omega) =(x+u)+(y+v)\omega.
$$

Thus the corresponding tuple operation is

$$
(x,y)+(u,v)=(x+u,y+v).
$$

The function `quadratic_integer_add(d, alpha, beta)` implements this operation.

### Multiplication

When $$d\equiv 1\pmod 4$$, the integral basis generator satisfies

$$
\omega^2=\omega+\frac{d-1}{4}.
$$

Consequently,

$$
(x+y\omega)(u+v\omega) = \left(xu+\frac{d-1}{4}yv\right) +(xv+yu+yv)\omega.
$$

In tuple form, this becomes

$$
(x,y)(u,v) = \left( xu+\frac{d-1}{4}yv,\, xv+yu+yv \right).
$$

When $$d\not\equiv 1\pmod 4$$, we have $$\omega=\sqrt d$$ and
$$\omega^2=d$$. Therefore,

$$
(x+y\omega)(u+v\omega) =(xu+dyv)+(xv+yu)\omega,
$$

or, in tuple form,

$$
(x,y)(u,v)=(xu+dyv,xv+yu).
$$

The function `quadratic_integer_multiply(d, alpha, beta)` implements
multiplication in the ring of integers. In both cases, the resulting
coordinates are integers.

### Conjugation, trace, and norm

The same algebraic operations can be expressed directly in integral-basis
coordinates.

If $$d\equiv 1\pmod 4$$, then

$$
\overline{\omega}=1-\omega.
$$

It follows that

$$
\overline{x+y\omega}=(x+y)-y\omega,
$$

so conjugation maps

$$
(x,y)\longmapsto(x+y,-y).
$$

The trace and norm are

$$
\mathrm{Tr}(\alpha)=2x+y
$$

and

$$
N(\alpha) =x^2+xy+\frac{1-d}{4}y^2.
$$

If $$d\not\equiv 1\pmod 4$$, then
$$\overline{\omega}=-\omega$$, giving

$$
\overline{x+y\omega}=x-y\omega.
$$

In this case,

$$
\mathrm{Tr}(\alpha)=2x, \qquad N(\alpha)=x^2-dy^2.
$$

The functions `quadratic_integer_conjugate(d, element)`,
`quadratic_integer_trace(d, element)`, and
`quadratic_integer_norm(d, element)` implement these operations.

Conjugation preserves the ring of integers, while trace and norm take
integer values. The norm is multiplicative:

$$
N(\alpha\beta)=N(\alpha)N(\beta).
$$

### Example

Consider $$\mathbb{Q}(\sqrt 5)$$, whose integral basis is

$$
\lbrace 1,\frac{1+\sqrt 5}{2}\rbrace.
$$

Let

$$
\omega=\frac{1+\sqrt 5}{2}, \qquad \alpha=2+3\omega, \qquad \beta=-1+4\omega.
$$

Their sum is

$$
\alpha+\beta=1+7\omega,
$$

and their product is

$$
\alpha\beta=10+17\omega.
$$

The conjugate, trace, and norm of $$\alpha$$ are

$$
\overline{\alpha}=5-3\omega, \qquad \mathrm{Tr}(\alpha)=7, \qquad N(\alpha)=1.
$$

In tuple representation, these results are respectively `(5, -3)`,
`7`, and `1`.

### Public API

The following functions are available from both `number_theory` and
`number_theory.arithmetic`:

- `quadratic_integer_add(d, alpha, beta)`
- `quadratic_integer_multiply(d, alpha, beta)`
- `quadratic_integer_conjugate(d, element)`
- `quadratic_integer_trace(d, element)`
- `quadratic_integer_norm(d, element)`

The radicand must satisfy the same conditions as the other quadratic-field
functions. Integral-basis elements must be tuples of length two containing
integers; Boolean values and non-integer coordinates are rejected.


## 10. Splitting of Rational Primes

Let $$K=\mathbb{Q}(\sqrt d)$$ be a quadratic number field with fundamental
discriminant $$D=\Delta_K$$. For a rational prime $$p$$, the ideal generated
by $$p$$ in the ring of integers has one of three possible factorisations:

- **Ramified:** $$ (p)=\mathfrak p^2 $$.
- **Split:** $$ (p)=\mathfrak p_1\mathfrak p_2 $$, with distinct prime ideals.
- **Inert:** $$ (p) $$ remains a prime ideal.

For odd primes, the classification is determined by the Legendre symbol
of the discriminant:

$$
\left(\frac{D}{p}\right)= \begin{cases} 0 & \text{if }p\text{ ramifies},\\ 1 & \text{if }p\text{ splits},\\ -1 & \text{if }p\text{ is inert}. \end{cases}
$$

Because $$p$$ is prime, the Legendre symbol agrees with the Jacobi symbol
used by the implementation.

### The prime 2

The prime 2 requires a separate rule. For a fundamental quadratic
discriminant:

$$
\begin{aligned} 2\mid D &\implies 2\text{ ramifies},\\ D\equiv1\pmod8 &\implies 2\text{ splits},\\ D\equiv5\pmod8 &\implies 2\text{ is inert}. \end{aligned}
$$

These cases cover all quadratic field discriminants.

### Examples

In $$\mathbb{Q}(\sqrt5)$$, the discriminant is 5. The prime 5 ramifies,
the prime 11 splits because $$\left(\frac{5}{11}\right)=1$$, and the
prime 3 is inert because $$\left(\frac{5}{3}\right)=-1$$. The prime 2
is inert since $$5\equiv5\pmod8$$.

In $$\mathbb{Q}(\sqrt{-1})$$, the discriminant is -4. The prime 2
ramifies, 5 splits, and 3 is inert.

### Python API

`quadratic_field_prime_splitting(d, p)` returns one of the strings
`"ramified"`, `"split"`, or `"inert"`. The radicand must satisfy the
usual quadratic-field conditions, and `p` must be a positive prime.
The function is exported from both `number_theory` and
`number_theory.arithmetic`.

The implementation uses the discriminant and the Jacobi symbol for odd
primes, and the discriminant modulo 8 for the prime 2. Its mathematical
basis is the splitting criterion for quadratic extensions.

## 11. Minimal polynomials

Let

$$
K=\mathbb{Q}(\sqrt d)
$$

and let

$$
\alpha=a+b\sqrt d,\qquad a,b\in\mathbb{Q}.
$$

The minimal polynomial of an algebraic element over
$$\mathbb{Q}$$ is the unique monic irreducible polynomial
in $$\mathbb{Q}[x]$$ having that element as a root.

If $$b=0$$, the element is rational and its minimal polynomial is

$$
m_\alpha(x)=x-a.
$$

If $$b\ne0$$, the two Galois conjugates are

$$
\alpha=a+b\sqrt d, \qquad \overline{\alpha}=a-b\sqrt d.
$$

Their product gives

$$
\begin{aligned} m_\alpha(x) &=(x-\alpha)(x-\overline{\alpha})\\ &=x^2-\mathrm{Tr}(\alpha)x+N(\alpha). \end{aligned}
$$

Consequently,

$$
m_\alpha(x) =x^2-2ax+(a^2-db^2).
$$

The degree of the minimal polynomial is therefore either one or two.
In particular, it can be smaller than the degree of the ambient field.

### Examples

For $$\alpha=3+2\sqrt7$$, the minimal polynomial is

$$
x^2-6x-19.
$$

For the rational element $$\alpha=3$$ in the same field, it is

$$
x-3.
$$

For $$\alpha=(1+\sqrt5)/2$$, it is

$$
x^2-x-1.
$$

### Python API

`quadratic_field_minimal_polynomial(d, element)` returns the
coefficients of the monic minimal polynomial in ascending order,
as a tuple of `fractions.Fraction` values.

For example, the polynomial

$$
x^2-6x-19
$$

is returned as

`(Fraction(-19), Fraction(-6), Fraction(1))`.

The function uses exact rational arithmetic. It validates the
radicand and element coefficients according to the same rules as
the other quadratic-field operations. Floating-point coefficients
and Boolean values are rejected.


## 12. Algebraic integers and integral-basis coordinates

The ring of integers of a quadratic field is a free abelian group of rank two. Its integral basis depends on the square-free radicand $d$.

For square-free $d\ne1$, the field is $K=\mathbb Q(\sqrt d)$. An integral basis is $\{1,(1+\sqrt d)/2\}$ when $d\equiv1\pmod4$, and $\{1,\sqrt d\}$ otherwise.

Write an element in the power basis as $\alpha=a+b\sqrt d$, where $a,b\in\mathbb Q$.

If $d\equiv1\pmod4$, the element is an algebraic integer if and only if $a-b\in\mathbb Z$ and $2b\in\mathbb Z$. In this case its coordinates in the integral basis are $(a-b,2b)$.

For the other square-free radicands, integrality is equivalent to $a,b\in\mathbb Z$, and the integral-basis coordinates are simply $(a,b)$.

The inverse coordinate conversion is also available. When $d\equiv1\pmod4$, coordinates $(x,y)$ represent
$$
x+y\frac{1+\sqrt d}{2}
=
\left(x+\frac y2\right)+\frac y2\sqrt d.
$$
For the other radicands, coordinates $(x,y)$ represent $x+y\sqrt d$.

### Python API

- `quadratic_field_is_integer(d, element)` tests whether an element represented in the power basis is an algebraic integer.
- `quadratic_field_to_integer_basis(d, element)` converts an integral element to its integral-basis coordinates. It rejects elements that are not algebraic integers.
- `quadratic_integer_to_field_basis(d, coordinates)` converts integral-basis coordinates back to the power-basis representation.

All operations use exact rational arithmetic.

### Example

In $\mathbb Q(\sqrt5)$, the element $\omega=(1+\sqrt5)/2$ is an algebraic integer. Its power-basis coordinates are $(1/2,1/2)$, while its integral-basis coordinates are $(0,1)$.

By contrast, $\sqrt5/2$ is not an algebraic integer.
