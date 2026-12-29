# Cyclotomic Polynomials and Fields

## 1. Definition

The nth cyclotomic polynomial is

$$
\Phi_n(x)= \prod_{\substack{1\leq k\leq n\\ \gcd(k,n)=1}} \left(x-e^{2\pi i k/n}\right).
$$

Its roots are precisely the primitive nth roots of unity.

The polynomial is monic, belongs to $$\mathbb{Z}[x]$$, and has degree

$$
\deg\Phi_n=\varphi(n).
$$

## 2. Fundamental identity

The roots of $$x^n-1$$ are partitioned according to their exact
multiplicative orders. Consequently,

$$
x^n-1=\prod_{d\mid n}\Phi_d(x).
$$

This gives the recursive construction

$$
\Phi_n(x) = \frac{x^n - 1}{\displaystyle\prod_{\substack{d \mid n\\ d < n}} \Phi_d(x)}.
$$

The division is exact in $$\mathbb{Z}[x]$$.

## 3. Examples

$$
\Phi_1(x) = x - 1.
$$

$$
\Phi_2(x) = x + 1.
$$

$$
\Phi_3(x) = x^2 + x + 1.
$$

$$
\Phi_4(x) = x^2 + 1.
$$

$$
\Phi_5(x) = x^4 + x^3 + x^2 + x + 1.
$$

$$
\Phi_6(x) = x^2 - x + 1.
$$

## 4. Python API

`cyclotomic_polynomial(n)` returns the coefficients in increasing
order of powers of $$x$$. For example, the result for $$\Phi_5$$ is
`(1, 1, 1, 1, 1)`.

The index must be a positive integer. The implementation uses exact
integer polynomial division and has no external runtime dependencies.


## 5. Irreducibility over the rationals

**Theorem.** For every positive integer $$n$$, the cyclotomic
polynomial $$\Phi_n(x)$$ is irreducible over $$\mathbb{Q}$$.

**Proof.** Let $$\zeta$$ be a primitive nth root of unity, and let
$$f(x)$$ be its monic minimal polynomial over $$\mathbb{Q}$$.
Since $$\zeta$$ is a root of $$\Phi_n$$, Gauss's lemma implies that
$$f\in\mathbb{Z}[x]$$ and that $$f$$ divides $$\Phi_n$$ in
$$\mathbb{Z}[x]$$.

We first show that, whenever $$p$$ is a prime not dividing $$n$$,
$$\zeta^p$$ is also a root of $$f$$.

Suppose otherwise. Since $$\zeta^p$$ is still a primitive nth root
of unity, it is a root of $$\Phi_n$$. Let $$g$$ be a distinct
monic irreducible factor of $$\Phi_n$$ having $$\zeta^p$$ as a root.
Then $$f\ne g$$.

Because $$g(\zeta^p)=0$$, we have $$f(x)\mid g(x^p)$$ in
$$\mathbb{Z}[x]$$. Reducing modulo $$p$$ and using the Frobenius
identity gives

$$
\overline{g(x^p)}=\overline{g(x)}^{\,p}.
$$

Thus the reductions of $$f$$ and $$g$$ modulo $$p$$ have a
non-constant common factor.

But $$f g$$ divides $$\Phi_n$$, and $$\Phi_n$$ divides
$$x^n-1$$. Consequently, $$x^n-1$$ would have a repeated factor
over the field $$\mathbb{F}_p$$.

This is impossible: the derivative is

$$
\frac{d}{dx}(x^n-1)=nx^{n-1},
$$

which is relatively prime to $$x^n-1$$ modulo $$p$$ because
$$p\nmid n$$. Hence $$x^n-1$$ is squarefree modulo $$p$$.

The preceding argument applies to any primitive nth root of
unity that is a root of $$f$$. Consequently, if $$\alpha$$ is such a
root and $$p$$ is a prime not dividing $$n$$, then $$\alpha^p$$ is
also a root of $$f$$.

Now let $$a$$ be any positive integer relatively prime to $$n$$.
Every prime divisor of $$a$$ is coprime to $$n$$. Applying this result
repeatedly shows that $$\zeta^a$$ is a root of $$f$$.

These are precisely all the primitive nth roots of unity. There
are $$\varphi(n)$$ of them, so

$$
\deg f\geq\varphi(n)=\deg\Phi_n.
$$

Since $$f$$ divides $$\Phi_n$$, equality follows and

$$
f(x)=\Phi_n(x).
$$

Therefore $$\Phi_n$$ is irreducible over $$\mathbb{Q}$$. $$\square$$

**Consequence.** If $$\zeta_n$$ is a primitive nth root of unity,
then its minimal polynomial over $$\mathbb{Q}$$ is $$\Phi_n$$.
In particular,

$$
[\mathbb{Q}(\zeta_n):\mathbb{Q}]=\varphi(n).
$$

## 6. Cyclotomic fields and exact arithmetic

Let $$\zeta_n$$ be a primitive nth root of unity. The nth cyclotomic
field is

$$
\mathbb{Q}(\zeta_n).
$$

Since the minimal polynomial of $$\zeta_n$$ is $$\Phi_n(x)$$, we have

$$
\mathbb{Q}(\zeta_n) \cong \mathbb{Q}[x]/(\Phi_n(x)).
$$

Every element has a unique representation

$$
a_0+a_1\zeta_n+\cdots+ a_{\varphi(n)-1}\zeta_n^{\varphi(n)-1}, \qquad a_i\in\mathbb{Q}.
$$

The defining relation is $$\Phi_n(\zeta_n)=0$$. Every polynomial
expression can therefore be reduced to degree strictly less than
$$\varphi(n)$$.

### 6.1 Exact coefficient representation

An element is represented by a tuple of rational coefficients in
increasing order of powers. For example, the tuple

    (Fraction(1, 2), Fraction(2), Fraction(-1, 3))

represents

$$
\frac12+2\zeta_n-\frac13\zeta_n^2.
$$

The zero element is represented canonically by
`(Fraction(0),)`. Trailing zero coefficients are removed.

Only integers and `fractions.Fraction` values are accepted.
Floating-point arithmetic is excluded to preserve exactness.

### 6.2 Python API

- `cyclotomic_field_degree(n)` returns
  $$[\mathbb{Q}(\zeta_n):\mathbb{Q}]=\varphi(n).$$
- `cyclotomic_field_reduce(n, coefficients)` reduces a polynomial
  modulo $$\Phi_n(x)$$.
- `cyclotomic_field_add(n, alpha, beta)` adds two field elements.
- `cyclotomic_field_multiply(n, alpha, beta)` multiplies two field
  elements and reduces the result modulo $$\Phi_n(x)$$.

All four functions return exact rational results. Field elements
are represented as tuples of `Fraction` values.

The index $$n$$ must be a positive integer. Boolean values are not
accepted as integers. Coefficient arguments must be tuples containing
integers or `Fraction` values.

### 6.3 Multiplicative inverses

Let $$\alpha=f(\zeta_n)$$ be a non-zero element of
$$\mathbb{Q}(\zeta_n)$$. Since $$\Phi_n(x)$$ is irreducible
over $$\mathbb{Q}$$ and $$f$$ represents a non-zero residue class,
their polynomial greatest common divisor is one:

$$
\gcd(f(x),\Phi_n(x))=1.
$$

The extended Euclidean algorithm over $$\mathbb{Q}[x]$$ therefore
produces polynomials $$u(x),v(x)\in\mathbb{Q}[x]$$ satisfying

$$
u(x)f(x)+v(x)\Phi_n(x)=1.
$$

Evaluating at $$x=\zeta_n$$ gives

$$
u(\zeta_n)f(\zeta_n)=1,
$$

so $$u(\zeta_n)$$ is the multiplicative inverse of
$$\alpha$$. The implementation computes this identity using exact
rational polynomial arithmetic and reduces the result modulo
$$\Phi_n(x)$$.

The public function `cyclotomic_field_inverse(n, alpha)` rejects the
zero element with `ValueError`. The case $$n=1$$ is also supported.

### 6.4 Example: the fifth cyclotomic field

For a primitive fifth root of unity,

$$
\Phi_5(x)=x^4+x^3+x^2+x+1.
$$

Thus

$$
\zeta_5^4=-1-\zeta_5-\zeta_5^2-\zeta_5^3.
$$

The field has degree

$$
[\mathbb{Q}(\zeta_5):\mathbb{Q}]=4.
$$

Furthermore,

$$
\zeta_5^2\zeta_5^3=\zeta_5^5=1.
$$

These relations are obtained exactly by polynomial reduction.

### 6.5 Algebraic structure

The quotient $$\mathbb{Q}[x]/(\Phi_n(x))$$ is a field because
$$\Phi_n(x)$$ is irreducible over $$\mathbb{Q}$$. Its operations
satisfy the usual field laws: associativity, commutativity,
distributivity, and the existence of additive and multiplicative
identities and multiplicative inverses for non-zero elements.

The implementation provides exact degree computation, polynomial
reduction, addition, multiplication, Galois conjugates, field traces
and norms. Multiplicative inverses are implemented using the polynomial
extended Euclidean algorithm; see Section 6.3.

## 7. Galois conjugates, trace and norm

Let $$K_n=\mathbb{Q}(\zeta_n)$$, where $$\zeta_n$$ is a
primitive nth root of unity. The field is a Galois extension of
$$\mathbb{Q}$$. Its Galois group consists of the automorphisms

$$
\sigma_a(\zeta_n)=\zeta_n^a, \qquad a\in(\mathbb{Z}/n\mathbb{Z})^\times.
$$

Here $$(\mathbb{Z}/n\mathbb{Z})^\times$$ denotes the
multiplicative group of invertible residue classes modulo $$n$$.
There are exactly $$\varphi(n)$$ such automorphisms.

### 7.1 Galois conjugates

Every element $$\alpha\in K_n$$ can be written as

$$
\alpha=f(\zeta_n), \qquad f(x)\in\mathbb{Q}[x], \quad \deg f<\varphi(n).
$$

Its Galois conjugates are

$$
\sigma_a(\alpha)=f(\zeta_n^a), \qquad a\in(\mathbb{Z}/n\mathbb{Z})^\times.
$$

Each conjugate is reduced modulo $$\Phi_n(x)$$ to obtain its
canonical coefficient representation. The implementation retains
repeated values: distinct automorphisms may produce the same
conjugate, and each embedding must be counted when computing trace
and norm.

The conjugates are returned in the order of the integers
$$a=1,\ldots,n$$ satisfying $$\gcd(a,n)=1$$.

### 7.2 Field trace

The field trace is the sum over all Galois embeddings:

$$
\mathrm{Tr}_{K_n/\mathbb{Q}}(\alpha) = \sum_{a\in(\mathbb{Z}/n\mathbb{Z})^\times} \sigma_a(\alpha).
$$

The result belongs to $$\mathbb{Q}$$.

### 7.3 Field norm

The field norm is the product over all Galois embeddings:

$$
\mathrm{N}_{K_n/\mathbb{Q}}(\alpha) = \prod_{a\in(\mathbb{Z}/n\mathbb{Z})^\times} \sigma_a(\alpha).
$$

The result also belongs to $$\mathbb{Q}$$.

For a rational element $$r\in\mathbb{Q}$$, these definitions
give

$$
\mathrm{Tr}_{K_n/\mathbb{Q}}(r) =\varphi(n)r, \qquad \mathrm{N}_{K_n/\mathbb{Q}}(r) =r^{\varphi(n)}.
$$

### 7.4 Examples

In the fifth cyclotomic field, the conjugates of $$\zeta_5$$ are

$$
\zeta_5,\quad \zeta_5^2,\quad \zeta_5^3,\quad \zeta_5^4.
$$

Since

$$
1+\zeta_5+\zeta_5^2+\zeta_5^3+\zeta_5^4=0,
$$

we obtain

$$
\mathrm{Tr}_{K_5/\mathbb{Q}}(\zeta_5)=-1, \qquad \mathrm{N}_{K_5/\mathbb{Q}}(\zeta_5)=1.
$$

For $$1-\zeta_5$$, the trace is

$$
\mathrm{Tr}_{K_5/\mathbb{Q}}(1-\zeta_5)=5.
$$

Its norm is

$$
\mathrm{N}_{K_5/\mathbb{Q}}(1-\zeta_5) =\prod_{a=1}^{4}(1-\zeta_5^a) =\Phi_5(1)=5.
$$

### 7.5 Python API

- `cyclotomic_field_conjugates(n, alpha)` returns all Galois
  conjugates as a tuple of canonical field-element tuples.
- `cyclotomic_field_trace(n, alpha)` returns the field trace as a
  `Fraction`.
- `cyclotomic_field_norm(n, alpha)` returns the field norm as a
  `Fraction`.

All calculations use exact rational arithmetic. The index and
coefficient validation rules are the same as for the other
cyclotomic field operations. The case $$n=1$$ is supported and
corresponds to the trivial extension $$\mathbb{Q}/\mathbb{Q}$$.

### 7.6 Minimal polynomials

Let

$$
K_n=\mathbb{Q}(\zeta_n)
$$

and let $$\alpha\in K_n$$. The Galois group is identified with
the invertible residue classes modulo $$n$$. Its automorphisms
act by

$$
\sigma_a(\zeta_n)=\zeta_n^a, \qquad \gcd(a,n)=1.
$$

The minimal polynomial of $$\alpha$$ over $$\mathbb{Q}$$ is
the product over its distinct Galois conjugates:

$$
m_\alpha(x) = \prod_{\beta\in\mathrm{Orb}(\alpha)} (x-\beta),
$$

where

$$
\mathrm{Orb}(\alpha) = \{\sigma_a(\alpha):a\in(\mathbb{Z}/n\mathbb{Z})^\times\}
$$

is a set, so repeated conjugate values occur only once.

Since $$K_n/\mathbb{Q}$$ is a Galois extension, the number of
distinct conjugates of $$\alpha$$ equals
$$[\mathbb{Q}(\alpha):\mathbb{Q}]$$. Hence the polynomial above
is the minimal polynomial of $$\alpha$$ over $$\mathbb{Q}$$.

This distinction matters because different automorphisms can fix
the same element. The number of distinct conjugates is the degree
of the minimal polynomial and can be strictly smaller than
the degree $$\varphi(n)$$ of the ambient cyclotomic field.

For example, in $$\mathbb{Q}(\zeta_5)$$,

$$
\alpha=\zeta_5+\zeta_5^{-1}
$$

has only two distinct conjugates. Its minimal polynomial is

$$
x^2+x-1,
$$

although the ambient field has degree four.

Other examples include

$$
m_{\zeta_8}(x) = x^4 + 1.
$$

$$
m_{\zeta_8+\zeta_8^{-1}}(x) = x^2 - 2.
$$

$$
m_{\zeta_{12}+\zeta_{12}^{-1}}(x) = x^2 - 3.
$$

### 7.7 Python API

`cyclotomic_field_minimal_polynomial(n, alpha)` returns the
coefficients of the monic minimal polynomial over
$$\mathbb{Q}$$ in ascending order, as a tuple of
`fractions.Fraction` values.

The implementation obtains the Galois conjugates, removes
duplicate field-element representations, and forms the product
of the corresponding linear factors using exact field arithmetic.
It verifies that the resulting coefficients are rational.

All calculations are exact. The function uses the same index
and coefficient validation rules as the other cyclotomic-field
operations. The case $$n=1$$ is supported.


## 8. Algebraic integers

Let $$\\zeta_n=e^{2\\pi i/n}$$ be a primitive $$n$$th root of
unity. The ring of integers of the cyclotomic field is
$$
\\mathcal O_{\\mathbb Q(\\zeta_n)}=\\mathbb Z[\\zeta_n].
$$

The minimal polynomial of $$\\zeta_n$$ is the cyclotomic polynomial
$$\\Phi_n(x)$$, which is monic and has integer coefficients.
Consequently, the canonical reduced power basis
$$
1,\\zeta_n,\\ldots,\\zeta_n^{\\varphi(n)-1}
$$
is an integral basis.

Every field element is represented by a polynomial of degree less
than $$\\varphi(n)$$ with rational coefficients:
$$
\\alpha= a_0+a_1\\zeta_n+\\cdots+
a_{\\varphi(n)-1}\\zeta_n^{\\varphi(n)-1}.
$$

It follows that $$\\alpha$$ is an algebraic integer if and only if
all coefficients in this reduced representation are integers:
$$
a_j\\in\\mathbb Z
\\qquad
(0\\le j<\\varphi(n)).
$$

Reduction modulo $$\\Phi_n(x)$$ is essential: it ensures that the
coefficient test is applied to the canonical representative of the
field element.

### Example: the fifth cyclotomic field

The primitive fifth root of unity is
$$
\\zeta_5=e^{2\\pi i/5}
=\\cos(2\\pi/5)+i\\sin(2\\pi/5).
$$
It satisfies
$$
\\zeta_5^5=1,
\\qquad
\\zeta_5\\ne1,
$$
and has minimal polynomial
$$
\\Phi_5(x)=x^4+x^3+x^2+x+1.
$$

Thus $$\\zeta_5$$ is an algebraic integer, whereas the rational
element $$1/2$$ is not.

### Python API

`cyclotomic_field_is_integer(n, alpha)` reduces the supplied
coefficient representation modulo the cyclotomic polynomial and
checks whether every coefficient of the reduced representative is
an integer.

The function uses exact rational arithmetic and the same validation
rules as the other cyclotomic-field operations.
