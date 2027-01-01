# Class Groups of Imaginary Quadratic Fields

## 1. Scope

This document describes the class-group implementation for imaginary quadratic fields. It covers reduced positive-definite binary quadratic forms, Dirichlet composition, class numbers, invariant factors, and the connection with quadratic ideal classes. The library also computes ordinary and narrow class numbers for real quadratic fields, but does not yet determine their full class-group structure.

Let

$$
K=\mathbb Q(\sqrt d),
$$

where $d$ is a negative square-free integer, and let $\mathcal O_K$ be its ring of integers. Its field discriminant is denoted by $D_K$.

The binary-form class-group implementation described here is restricted to imaginary quadratic fields. The separate computation of ordinary and narrow class numbers for real quadratic fields does not provide their full class-group structure. The library also lacks a general class-group algorithm for arbitrary number fields and a general infrastructure for ideal-class arithmetic.

## 2. Ideal class group

A non-zero fractional ideal of $\mathcal O_K$ is an $\mathcal O_K$-submodule of $K$ that becomes an integral ideal after multiplication by a suitable non-zero integer.

Two non-zero fractional ideals are equivalent if one is a non-zero principal multiple of the other. The equivalence classes form an abelian group under ideal multiplication:

$$
\operatorname{Cl}(\mathcal O_K)
=
\{\text{non-zero fractional ideals}\}/\{\text{principal fractional ideals}\}.
$$

The identity is the class of $\mathcal O_K$. The order of this finite group is the class number:

$$
h_K=|\operatorname{Cl}(\mathcal O_K)|.
$$

For imaginary quadratic fields, the class number is finite. It measures the failure of unique factorisation of algebraic integers into irreducibles: a non-trivial class group implies that the ring of integers is not a unique factorisation domain.

## 3. Binary quadratic forms

A binary quadratic form is an expression

$$
f(x,y)=ax^2+bxy+cy^2,
$$

with integer coefficients. Its discriminant is

$$
D=b^2-4ac.
$$

For a negative discriminant, the form is positive definite precisely when $a>0$ and $D<0$.

A form is primitive if

$$
\gcd(a,b,c)=1.
$$

For a quadratic field, the relevant discriminant is the fundamental field discriminant $D_K$. Proper equivalence is equivalence under substitutions by matrices in $\operatorname{SL}_2(\mathbb Z)$.

The proper equivalence classes of primitive positive-definite forms of discriminant $D_K$ correspond to the ideal classes of $\mathcal O_K$. Consequently, their number is the class number.

## 4. Reduced forms

The implementation represents a form by a tuple $(a,b,c)$. A primitive positive-definite form is reduced when

$$
|b|\leq a\leq c,
$$

with the boundary convention that $b\geq0$ whenever either $|b|=a$ or $a=c$.

Every proper equivalence class of positive-definite forms contains exactly one reduced form under this convention.

The discriminant equation gives

$$
4ac=b^2+|D_K|.
$$

Together with the reduction inequalities, this yields the finite search bound

$$
1\leq a\leq\left\lfloor\sqrt{\frac{|D_K|}{3}}\right\rfloor.
$$

The reduced forms can therefore be enumerated exactly. Their number is the class number.

## 5. Composition

The group operation on proper form classes is Gauss composition, also called Dirichlet composition. The implementation accepts two primitive positive-definite forms of the same negative discriminant.

When their leading coefficients are not coprime, the algorithm first applies a determinant-one substitution to one form so that its transformed leading coefficient is coprime to the leading coefficient of the other. It then uses the resulting congruences to construct a composed form and reduces that form to its canonical representative.

The search for the substitution terminates. To see why, let $a$ be the first leading coefficient and let $g$ be the second form. For every prime $p$ dividing $a$, primitivity of $g$ ensures that there is a pair $(u,v)$ modulo $p$ for which $g(u,v)$ is non-zero modulo $p$. The Chinese remainder theorem combines these choices into a pair modulo the product of the distinct prime divisors of $a$. This pair can be lifted to a coprime integer pair: after choosing a non-zero first coordinate, the second coordinate can be varied within its congruence class to avoid the finitely many prime divisors of the first coordinate that do not divide $a$. The resulting primitive pair $(p,r)$ satisfies $\gcd(a,g(p,r))=1$. It therefore occurs in the exhaustive square-shell search used by the implementation.

The output is a reduced form representing the product class. The operation is associative and commutative on proper equivalence classes; the principal form represents the identity, and the inverse class is represented by the form with the opposite middle coefficient, followed by reduction if necessary.

The public function is `quadratic_form_compose(first, second)`. Its inputs must be primitive positive-definite forms with equal discriminants.

## 6. Class numbers and invariant factors

The class number is obtained by counting the reduced forms. The function `quadratic_field_reduced_forms(radicand)` returns those forms, while `quadratic_field_class_number(radicand)` returns their number.

The finite abelian class group has a decomposition into cyclic groups whose orders can be chosen to satisfy the invariant-factor divisibility condition:

$$
d_1\mid d_2\mid\cdots\mid d_r.
$$

Thus the group is isomorphic to

$$
\mathbb Z/d_1\mathbb Z
\times\cdots\times
\mathbb Z/d_r\mathbb Z.
$$

Factors equal to one are omitted. The trivial group is represented by the empty tuple.

The implementation determines these factors from the orders of the elements represented by the reduced forms. For each prime $p$ dividing the class number, it counts the elements annihilated by multiplication by $p^k$. If the group has $p$-primary cyclic factors of orders $p^{\lambda_i}$, then

$$
|G[p^k]|=p^{\sum_i\min(k,\lambda_i)}.
$$

The successive differences of the base-$p$ logarithms determine how many cyclic factors have exponent at least $k$. The resulting primary factors are padded with factors of order one and combined across primes to obtain the invariant factors.

The public function `quadratic_field_class_group_invariants(radicand)` returns the invariant factors as a tuple.

## 7. Connection with quadratic ideals

The implementation also maps a primitive positive-definite form of field discriminant $D_K$ to an integral ideal in the quadratic ring of integers.

The convention used is the ideal generated by

$$
a\quad\text{and}\quad\frac{b+\sqrt{D_K}}{2}.
$$

The coordinates are converted to the integral basis $(1,\omega)$ used by the ideal implementation. This map allows the form-class operation to be checked against ideal-class multiplication.

The public function is `quadratic_form_to_ideal(radicand, form)`. The ideal arithmetic and lattice representation are described in [Ideals in Quadratic Integer Rings](ideals.md).

## 8. Examples

The following table gives representative class groups. The discriminant is the field discriminant, not necessarily the radicand.

| Radicand $d$ | Field discriminant $D_K$ | Class number | Invariant factors | Class group |
|---:|---:|---:|---:|---|
| $-1$ | $-4$ | 1 | $()$ | Trivial |
| $-5$ | $-20$ | 2 | $(2)$ | $C_2$ |
| $-15$ | $-15$ | 2 | $(2)$ | $C_2$ |
| $-23$ | $-23$ | 3 | $(3)$ | $C_3$ |
| $-21$ | $-84$ | 4 | $(2,2)$ | $C_2\times C_2$ |
| $-47$ | $-47$ | 5 | $(5)$ | $C_5$ |
| $-163$ | $-163$ | 1 | $()$ | Trivial |

For example, the class group of $\mathbb Q(\sqrt{-21})$ has order four but is not cyclic:

$$
\operatorname{Cl}(\mathcal O_{\mathbb Q(\sqrt{-21})})
\cong C_2\times C_2.
$$

This illustrates why the class number alone does not determine the group structure.

## 9. Python API

The relevant public functions are:

- `reduced_positive_definite_binary_quadratic_forms(discriminant)`
- `quadratic_field_reduced_forms(radicand)`
- `quadratic_form_compose(first, second)`
- `quadratic_field_class_number(radicand)`
- `quadratic_field_class_group_invariants(radicand)`
- `quadratic_form_to_ideal(radicand, form)`

The field-level functions require a negative square-free radicand. The lower-level form enumeration and composition functions operate on the supplied discriminant or forms and validate their mathematical conditions.

Run the test suite with `.venv/bin/python -m pytest -q tests/test_quadratic_forms.py`.

## 10. Limitations and further work

The current implementation focuses on imaginary quadratic fields and exact binary quadratic form arithmetic. It does not yet provide:

- The full group structure and invariant factors of real quadratic class groups.
- General ideal-class algorithms for number fields of degree greater than two.
- A general-purpose composition and reduction framework for arbitrary ideal representations.
- Analytic class-number formulae or regulator computations.

These are separate extensions and should not be inferred from the current quadratic implementation.
