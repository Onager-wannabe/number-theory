# Minimal Polynomials in Number Fields

This chapter develops the connection between minimal polynomials,
Galois orbits, and the degree of algebraic numbers. It illustrates
the theory in quadratic and cyclotomic fields and describes the
library's exact computational scope.

Related topics include [quadratic fields](quadratic_fields.md),
[cyclotomic fields](cyclotomic_fields.md), and
[number fields](number_fields.md).

## 23. Minimal polynomials in number fields

An algebraic number is a root of a non-zero polynomial with
rational coefficients. Its minimal polynomial over
$\mathbb{Q}$ is the unique monic irreducible polynomial
of least degree having that number as a root.

Suppose that $K/\mathbb{Q}$ is a finite Galois extension
and $\alpha\in K$. The Galois group acts on $\alpha$,
and its orbit is the set of conjugates

$$
\mathrm{Orb}(\alpha) = \{\sigma(\alpha):\sigma\in\mathrm{Gal}(K/\mathbb{Q})\}.
$$

The minimal polynomial is

$$
m_\alpha(x) = \prod_{\beta\in\mathrm{Orb}(\alpha)}(x-\beta).
$$

The product is taken over distinct conjugate values. Its degree
is the size of the orbit, equivalently the index of the stabiliser
of $\alpha$ in the Galois group:

$$
[\mathbb{Q}(\alpha):\mathbb{Q}] = |\mathrm{Orb}(\alpha)| = \frac{|\mathrm{Gal}(K/\mathbb{Q})|} {|\mathrm{Stab}(\alpha)|}.
$$

Thus an element need not generate its ambient field. Its minimal
polynomial can have smaller degree than the extension degree.

### Quadratic fields

For

$$
K=\mathbb{Q}(\sqrt d), \qquad \alpha=a+b\sqrt d,
$$

the conjugation map sends

$$
\alpha\longmapsto\overline{\alpha}=a-b\sqrt d.
$$

If $b=0$, the element is rational and its minimal polynomial
is $x-a$. Otherwise its two conjugates give

$$
\begin{aligned} m_\alpha(x) &=(x-\alpha)(x-\overline{\alpha})\\ &=x^2-\mathrm{Tr}(\alpha)x+N(\alpha). \end{aligned}
$$

This connects minimal polynomials directly to the trace and norm
of a quadratic field element.

### Cyclotomic fields

For

$$
K_n=\mathbb{Q}(\zeta_n),
$$

the Galois group consists of the automorphisms

$$
\sigma_a(\zeta_n)=\zeta_n^a, \qquad \gcd(a,n)=1.
$$

For an element $\alpha\in K_n$, its minimal polynomial is
the product over the distinct values of $\sigma_a(\alpha)$.
Repeated values must not be repeated as factors: they correspond
to different automorphisms that produce the same conjugate.

For example,

$$
\alpha=\zeta_5+\zeta_5^{-1}
$$

has two distinct conjugates in a field of degree four. Its
minimal polynomial is

$$
m_\alpha(x)=x^2+x-1.
$$

### Exact computation

The library implements these constructions for represented
elements in quadratic and cyclotomic fields. Coefficients are
computed using rational arithmetic, without numerical
approximations.

The implementation is deliberately limited to these existing
field representations. It does not provide a general
minimal-polynomial algorithm for arbitrary algebraic numbers
or arbitrary number fields.

Related implementation details and examples are documented in
[Quadratic fields](quadratic_fields.md) and
[Cyclotomic fields](cyclotomic_fields.md).
