# Quadratic Number Fields

## 1. Definition

A quadratic number field is a degree-two extension $K=\mathbb Q(\sqrt d)$,
where $d$ is a square-free integer different from 0 and 1.

Positive $d$ gives a real quadratic field; negative $d$ gives an imaginary quadratic field.

## 2. Ring of integers

The ring of integers is $\mathcal O_K=\mathbb Z[(1+\sqrt d)/2]$ when
$d\equiv1\pmod4$, and $\mathcal O_K=\mathbb Z[\sqrt d]$ otherwise.

The corresponding integral bases are $\{1,(1+\sqrt d)/2\}$ and
$\{1,\sqrt d\}$, respectively.

## 3. Field discriminant

The field discriminant is $\Delta_K=d$ when $d\equiv1\pmod4$,
and $\Delta_K=4d$ otherwise.

For an integral basis $\{\omega_1,\omega_2\}$, the discriminant is
the determinant of the trace matrix:
$\Delta_K=\det(\mathrm{Tr}_{K/\mathbb Q}(\omega_i\omega_j))$.

## 4. Examples

| Field | Integral basis | Discriminant |
|---|---|---:|
| $\mathbb Q(\sqrt2)$ | $\{1,\sqrt2\}$ | 8 |
| $\mathbb Q(\sqrt5)$ | $\{1,(1+\sqrt5)/2\}$ | 5 |
| $\mathbb Q(\sqrt{-1})$ | $\{1,\sqrt{-1}\}$ | -4 |
| $\mathbb Q(\sqrt{-3})$ | $\{1,(1+\sqrt{-3})/2\}$ | -3 |
| $\mathbb Q(\sqrt{-5})$ | $\{1,\sqrt{-5}\}$ | -20 |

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

The square-free test uses trial division up to the square root of the absolute input, giving worst-case time proportional to $\sqrt{|n|}$. The discriminant and integral-basis functions are dominated by this validation.

## 7. Further directions

The library supports fundamental units and ordinary and narrow class-group computations for real quadratic fields; see Sections 13–14. Class groups for imaginary quadratic fields are implemented through binary quadratic forms; see [Class Groups of Imaginary Quadratic Fields](class_groups.md).

## 8. Conjugation, Trace, and Norm

Let $K=\mathbb Q(\sqrt d)$, where $d$ is a square-free integer different
from 0 and 1. Every element of $K$ has a unique representation
$\alpha=a+b\sqrt d$, with $a,b\in\mathbb Q$.

In the implementation, an element is represented by the tuple `(a, b)`,
where each coefficient is an integer or a `fractions.Fraction`.
Floating-point coefficients are rejected to preserve exact arithmetic.
This is the representation in the power basis $1,\sqrt d$, not
necessarily in the integral basis of the ring of integers.

### Algebraic conjugation

The algebraic conjugate is obtained by replacing $\sqrt d$ with
$-\sqrt d$: $\overline{\alpha}=a-b\sqrt d$.
Conjugation is an involution,
$\overline{\overline{\alpha}}=\alpha$, and preserves addition and
multiplication:
$\overline{\alpha+\beta}=\overline{\alpha}+\overline{\beta}$ and
$\overline{\alpha\beta}=\overline{\alpha}\,\overline{\beta}$.

The function `quadratic_field_conjugate(d, element)` returns the tuple
representing the conjugate.

### Field trace

The field trace is the sum of an element and its conjugate:
$\mathrm{Tr}_{K/\mathbb Q}(\alpha)=\alpha+\overline{\alpha}=2a$.
Thus the trace always belongs to $\mathbb Q$. It is linear over
$\mathbb Q$:
$\mathrm{Tr}(\alpha+\beta)=\mathrm{Tr}(\alpha)+\mathrm{Tr}(\beta)$ and
$\mathrm{Tr}(q\alpha)=q\mathrm{Tr}(\alpha)$ for $q\in\mathbb Q$.

The function `quadratic_field_trace(d, element)` returns the trace.

### Field norm

The field norm is the product of an element and its conjugate:
$N_{K/\mathbb Q}(\alpha)=\alpha\overline{\alpha}
=(a+b\sqrt d)(a-b\sqrt d)=a^2-db^2$.
The norm is multiplicative:
$N(\alpha\beta)=N(\alpha)N(\beta)$.

For every non-zero element $\alpha=a+b\sqrt d$, its norm is non-zero.
Indeed, if $a^2-db^2=0$ and $b\ne0$, then
$d=(a/b)^2$, contradicting the fact that $d$ is square-free and
different from 1. Hence $b=0$, which also forces $a=0$. Thus the norm
can vanish only for the zero element.

The inverse of every non-zero element is therefore
$\alpha^{-1}=\overline{\alpha}/N(\alpha)$.

The function `quadratic_field_norm(d, element)` returns the norm.

### Addition, multiplication, and inversion

For $\alpha=a+b\sqrt d$ and $\beta=c+e\sqrt d$, addition is
coordinate-wise:
$\alpha+\beta=(a+c)+(b+e)\sqrt d$.

Multiplication uses $(\sqrt d)^2=d$:
$\alpha\beta=(ac+dbe)+(ae+bc)\sqrt d$.

The functions `quadratic_field_add(d, alpha, beta)` and
`quadratic_field_multiply(d, alpha, beta)` implement these operations
in rational power-basis coordinates. They accept integer and
`fractions.Fraction` coefficients and preserve integer results where
possible.

For every non-zero element, inversion is given by
$\alpha^{-1}=(a-b\sqrt d)/(a^2-db^2)$.

The function `quadratic_field_inverse(d, element)` implements this
formula using exact rational arithmetic. It returns a pair of
`fractions.Fraction` coefficients. Attempting to invert the zero
element raises `ValueError`.

### Example

Consider the field $\mathbb Q(\sqrt2)$ and the element
$\alpha=3+2\sqrt2$. Its conjugate is
$\overline{\alpha}=3-2\sqrt2$, its trace is
$\mathrm{Tr}(\alpha)=6$, and its norm is
$N(\alpha)=3^2-2\cdot2^2=1$.
Consequently, $\alpha^{-1}=\overline{\alpha}=3-2\sqrt2$.

### Public API

The following functions are available from both `number_theory` and
`number_theory.arithmetic`:

- `quadratic_field_add(d, alpha, beta)`
- `quadratic_field_multiply(d, alpha, beta)`
- `quadratic_field_inverse(d, element)`
- `quadratic_field_conjugate(d, element)`
- `quadratic_field_trace(d, element)`
- `quadratic_field_norm(d, element)`

These functions validate the radicand and the rational coefficients
supplied in their element arguments. Coefficients may be integers or
`fractions.Fraction` instances; floating-point values are rejected.
The inverse function also rejects the zero element.

## 9. Arithmetic in the Integral Basis

The power-basis representation used above is convenient for general field
elements. The ring of integers, however, is most naturally represented in its
integral basis.

Write an element as $\alpha=x+y\omega$, with $x,y\in\mathbb Z$, where
$\omega=(1+\sqrt d)/2$ if $d\equiv1\pmod4$, and $\omega=\sqrt d$
otherwise.

The implementation represents such an element by the integer tuple `(x, y)`.
This representation is distinct from the rational power-basis tuple used by
`quadratic_field_conjugate`, `quadratic_field_trace`, and
`quadratic_field_norm`.

### Addition

Addition is coordinate-wise:
$(x+y\omega)+(u+v\omega)=(x+u)+(y+v)\omega$.
In tuple form, $(x,y)+(u,v)=(x+u,y+v)$.

The function `quadratic_integer_add(d, alpha, beta)` implements this operation.

### Multiplication

When $d\equiv1\pmod4$, the integral basis generator satisfies
$\omega^2=\omega+(d-1)/4$. Consequently,
$(x+y\omega)(u+v\omega)
=(xu+\frac{d-1}{4}yv)+(xv+yu+yv)\omega$.
In tuple form, this becomes
$(x,y)(u,v)=(xu+\frac{d-1}{4}yv,\ xv+yu+yv)$.

When $d\not\equiv1\pmod4$, we have $\omega=\sqrt d$ and
$\omega^2=d$. Therefore,
$(x+y\omega)(u+v\omega)=(xu+dyv)+(xv+yu)\omega$,
or, in tuple form, $(x,y)(u,v)=(xu+dyv,xv+yu)$.

The function `quadratic_integer_multiply(d, alpha, beta)` implements
multiplication in the ring of integers. In both cases, the resulting
coordinates are integers.

### Conjugation, trace, and norm

The same algebraic operations can be expressed directly in integral-basis
coordinates.

If $d\equiv1\pmod4$, then $\overline{\omega}=1-\omega$. It follows that
$\overline{x+y\omega}=(x+y)-y\omega$, so conjugation maps
$(x,y)\mapsto(x+y,-y)$. The trace and norm are
$\mathrm{Tr}(\alpha)=2x+y$ and
$N(\alpha)=x^2+xy+\frac{1-d}{4}y^2$.

If $d\not\equiv1\pmod4$, then $\overline{\omega}=-\omega$, giving
$\overline{x+y\omega}=x-y\omega$. In this case,
$\mathrm{Tr}(\alpha)=2x$ and $N(\alpha)=x^2-dy^2$.

The functions `quadratic_integer_conjugate(d, element)`,
`quadratic_integer_trace(d, element)`, and
`quadratic_integer_norm(d, element)` implement these operations.

Conjugation preserves the ring of integers, while trace and norm take
integer values. The norm is multiplicative:
$N(\alpha\beta)=N(\alpha)N(\beta)$.

### Example

Consider $\mathbb Q(\sqrt5)$, whose integral basis is
$\{1,(1+\sqrt5)/2\}$. Let
$\omega=(1+\sqrt5)/2$, $\alpha=2+3\omega$, and
$\beta=-1+4\omega$.

Their sum is $\alpha+\beta=1+7\omega$, and their product is
$\alpha\beta=10+17\omega$.

The conjugate, trace, and norm of $\alpha$ are
$\overline{\alpha}=5-3\omega$, $\mathrm{Tr}(\alpha)=7$, and
$N(\alpha)=1$.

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

Let $K=\mathbb Q(\sqrt d)$ be a quadratic number field with fundamental
discriminant $D=\Delta_K$. For a rational prime $p$, the ideal generated
by $p$ in the ring of integers has one of three possible factorisations:

- **Ramified:** $(p)=\mathfrak p^2$.
- **Split:** $(p)=\mathfrak p_1\mathfrak p_2$, with distinct prime ideals.
- **Inert:** $(p)$ remains a prime ideal.

For odd primes, the classification is determined by the Legendre symbol
of the discriminant:
$\left(\frac Dp\right)=0$ if $p$ ramifies,
$1$ if $p$ splits, and $-1$ if $p$ is inert.

Because $p$ is prime, the Legendre symbol agrees with the Jacobi symbol
used by the implementation.

### The prime 2

The prime 2 requires a separate rule. For a fundamental quadratic
discriminant, $2\mid D$ implies that 2 ramifies,
$D\equiv1\pmod8$ implies that 2 splits, and
$D\equiv5\pmod8$ implies that 2 is inert.

These cases cover all quadratic field discriminants.

### Examples

In $\mathbb Q(\sqrt5)$, the discriminant is 5. The prime 5 ramifies,
the prime 11 splits because $\left(\frac5{11}\right)=1$, and the
prime 3 is inert because $\left(\frac5{3}\right)=-1$. The prime 2
is inert since $5\equiv5\pmod8$.

In $\mathbb Q(\sqrt{-1})$, the discriminant is -4. The prime 2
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

$K=\mathbb{Q}(\sqrt d)$

and let

$\alpha=a+b\sqrt d,\qquad a,b\in\mathbb{Q}.$

The minimal polynomial of an algebraic element over
$\mathbb{Q}$ is the unique monic irreducible polynomial
in $\mathbb{Q}[x]$ having that element as a root.

If $b=0$, the element is rational and its minimal polynomial is

$m_\alpha(x)=x-a.$

If $b\ne0$, the two Galois conjugates are

$\alpha=a+b\sqrt d, \qquad \overline{\alpha}=a-b\sqrt d.$

Their product gives

$m_\alpha(x)=(x-\alpha)(x-\overline{\alpha})=x^2-\mathrm{Tr}(\alpha)x+N(\alpha)$

Consequently,

$m_\alpha(x) =x^2-2ax+(a^2-db^2).$

The degree of the minimal polynomial is therefore either one or two.
In particular, it can be smaller than the degree of the ambient field.

### Examples

For $\alpha=3+2\sqrt7$, the minimal polynomial is

$x^2-6x-19.$

For the rational element $\alpha=3$ in the same field, it is

$x-3.$

For $\alpha=(1+\sqrt5)/2$, it is

$x^2-x-1.$

### Python API

`quadratic_field_minimal_polynomial(d, element)` returns the
coefficients of the monic minimal polynomial in ascending order,
as a tuple of `fractions.Fraction` values.

For example, the polynomial

$x^2-6x-19$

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
$x+y\frac{1+\sqrt d}{2} = \left(x+\frac y2\right)+\frac y2\sqrt d.$
For the other radicands, coordinates $(x,y)$ represent $x+y\sqrt d$.

### Python API

- `quadratic_field_is_integer(d, element)` tests whether an element represented in the power basis is an algebraic integer.
- `quadratic_field_to_integer_basis(d, element)` converts an integral element to its integral-basis coordinates. It rejects elements that are not algebraic integers.
- `quadratic_integer_to_field_basis(d, coordinates)` converts integral-basis coordinates back to the power-basis representation.

All operations use exact rational arithmetic.

### Example

In $\mathbb Q(\sqrt5)$, the element $\omega=(1+\sqrt5)/2$ is an algebraic integer. Its power-basis coordinates are $(1/2,1/2)$, while its integral-basis coordinates are $(0,1)$.

By contrast, $\sqrt5/2$ is not an algebraic integer.

## 13. Fundamental Units

A real quadratic field has infinitely many units in its ring of integers. Its unit group is generated by -1 and a fundamental unit. We choose the fundamental unit to be positive and greater than 1 under the embedding in which the square root of the radicand is positive.

For a positive square-free radicand $d > 1$, write the integral basis as $\{1,\omega\}$, where

$$
\omega =
\begin{cases}
(1+\sqrt d)/2, & d\equiv1\pmod4,\\
\sqrt d, & d\not\equiv1\pmod4.
\end{cases}
$$

The function `quadratic_field_fundamental_unit(d)` returns the integral-basis coordinates $(a,b)$ of the fundamental unit $a+b\omega$.

### Norm conditions

Every unit has norm $1$ or $-1$.

When $d\not\equiv1\pmod4$, write a unit as $p+q\sqrt d$. Its norm condition is

$p^2-dq^2=\pm1.$

When $d\equiv1\pmod4$, write it as $(p+q\sqrt d)/2$. The corresponding condition is

$p^2-dq^2=\pm4,$

with $p$ and $q$ of the same parity. The returned integral-basis coordinates are obtained from this representation by converting back to the basis $(1,\omega)$.

### Continued fractions

The implementation enumerates the intermediate convergents of the continued fraction of $\sqrt d$, including the ordinary convergent at the end of each step. Each candidate is tested using exact integer norm and parity conditions.

The completeness argument uses the generalised Pell theorem: if $d$ is a positive non-square integer and $p^2-dq^2=n$ with $|n|<\sqrt d$, then $p/q$ is a convergent of $\sqrt d$.

For a unit represented by $p+q\sqrt d$, the norm condition is $p^2-dq^2=\pm1$. Since $1<\sqrt d$, every such solution is a convergent.

When $d\equiv1\pmod4$, a unit may instead be represented by $(p+q\sqrt d)/2$, with $p$ and $q$ of the same parity and $p^2-dq^2=\pm4$. If $d\ge17$, then $4<\sqrt d$, so every such solution is also a convergent. The only positive square-free radicands congruent to 1 modulo 4 below 17 are 5 and 13, which can be checked directly. For $q=1$, the equation $p^2-d=\pm4$ gives the least solutions $(p,q)=(1,1)$ for $d=5$ and $(p,q)=(3,1)$ for $d=13$. For $q\ge2$, the corresponding unit is greater than $q\sqrt d/2\ge\sqrt d$, so neither case can give a smaller unit.

The convergents have increasing positive numerators and denominators. Thus their corresponding positive units increase as well. The algorithm examines these candidates in order, and the first one satisfying the norm and parity conditions is the least unit greater than one. The special solution for $d=5$ is included among the intermediate convergents examined by the algorithm.

All calculations use exact integer arithmetic; no floating-point approximation is required.

### Examples

In $\mathbb Q(\sqrt2)$, the fundamental unit is $1+\sqrt2$. Its norm is $-1$, and its integral-basis coordinates are $(1,1)$.

In $\mathbb Q(\sqrt5)$, the fundamental unit is $(1+\sqrt5)/2$. Its norm is $-1$, and its integral-basis coordinates are $(0,1)$.

In $\mathbb Q(\sqrt{19})$, the fundamental unit is $170+39\sqrt{19}$. Its norm is $1$, and its integral-basis coordinates are $(170,39)$.

### Python API

- `quadratic_field_fundamental_unit(d)` returns the coordinates of the fundamental unit in the integral basis of the real quadratic field.
- The radicand must be a positive square-free integer greater than 1.
- The function rejects imaginary quadratic fields and invalid radicands.
- The returned unit has norm $1$ or $-1$ and is greater than 1 under the positive real embedding.

## 14. Real Quadratic Class Groups

For a real quadratic field, the narrow ideal class group distinguishes ideals that are equivalent through multiplication by a totally positive element. The ordinary ideal class group does not impose this positivity condition.

Their orders are called the narrow class number $h^+$ and the ordinary class number $h$.

### Reduced indefinite forms

Let $D$ be the positive nonsquare discriminant of a real quadratic field. A binary quadratic form

$Q(x,y)=ax^2+bxy+cy^2$

has discriminant $D=b^2-4ac$.

The implementation enumerates reduced primitive indefinite forms using the convention

$0<b<\sqrt D,\qquad \sqrt D-b<2|a|<\sqrt D+b.$

Both signs of $a$ are included. The reduction successor maps each reduced form to the next form in its cycle.
Under the proper equivalence of primitive binary quadratic forms, these reduction cycles represent the narrow ideal classes.
For the ideal correspondence, put $\beta=(b+\sqrt D)/2$ and associate the scaled lattice

$$
I_Q=\lambda_a(a,\beta),\qquad
\lambda_a=
\begin{cases}
1,&a>0,\\
\sqrt D,&a<0.
\end{cases}
$$

For a successor form $(c,b',c')$, the reduction formula gives
$\beta'=-\overline{\beta}+mc$ for some integer $m$. Hence

$(c,\beta')= \frac{\overline{\beta}}{a}(a,\beta).$

Since $ac<0$, the signs of $a$ and $c$ are opposite. Including the
scaling factors, the multiplier between the scaled ideals is

$\frac{\lambda_c}{\lambda_a} \frac{\overline{\beta}}{a}.$

If $a>0$, this multiplier is negative under both real embeddings;
multiplying it by $-1$ makes it totally positive. If $a<0$, it is
already totally positive. Thus consecutive scaled ideals represent
the same narrow ideal class.

The public `QuadraticIdeal` representation stores the underlying
lattice only; it does not store a separate orientation.

### Narrow and ordinary class numbers

The narrow class number is the number of reduction cycles.

The relationship with the ordinary class number depends on the norm of the fundamental unit $\varepsilon$:

- If $N(\varepsilon)=-1$, then $h=h^+$.
- If $N(\varepsilon)=1$, then $h=h^+/2$.

Thus the fundamental unit determines whether the narrow and ordinary class numbers coincide.

### Examples

| Field | Fundamental unit norm | Cycle lengths | Narrow class number | Ordinary class number |
|---|---:|---|---:|---:|
| $\mathbb Q(\sqrt3)$ | 1 | (2, 2) | 2 | 1 |
| $\mathbb Q(\sqrt{10})$ | -1 | (6, 2) | 2 | 2 |
| $\mathbb Q(\sqrt{30})$ | 1 | (4, 2, 4, 2) | 4 | 2 |

### Python API

- `reduced_indefinite_binary_quadratic_forms(discriminant)` enumerates the reduced primitive indefinite forms of a positive nonsquare discriminant.
- `indefinite_quadratic_form_successor(form)` returns the successor of a reduced form in its reduction cycle.
- `real_quadratic_field_reduced_form_cycles(d)` returns the reduction cycles for the real quadratic field with radicand $d$.
- `real_quadratic_field_narrow_class_number(d)` returns the narrow ideal class number.
- `real_quadratic_field_class_number(d)` returns the ordinary ideal class number.
- `real_quadratic_form_to_ideal(d, form)` maps a primitive real quadratic form of the field discriminant to its associated integral ideal lattice. The returned `QuadraticIdeal` represents the lattice but does not store a separate orientation.

The functions are available from both `number_theory` and `number_theory.arithmetic`. The radicand-based functions require a positive square-free integer greater than 1.

### Example and benchmark

Run `examples/real_quadratic_class_group_example.py` to display fundamental units, reduction cycle lengths, and both class numbers for selected fields.

Run `benchmarks/benchmark_real_quadratic_class_groups.py` to measure the fundamental-unit, reduction-cycle, narrow-class-number, and ordinary-class-number computations.
