# Cyclotomic Polynomials and Fields

## 1. Definition

The nth cyclotomic polynomial is

$$
\Phi_n(x)=
\prod_{\substack{1\leq k\leq n\ \gcd(k,n)=1}}
\left(x-e^{2\pi i k/n}\right).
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
\Phi_n(x)=
\frac{x^n-1}
{\displaystyle\prod_{\substack{d\mid n\d<n}}\Phi_d(x)}.
$$

The division is exact in $$\mathbb{Z}[x]$$.

## 3. Examples

$$
\begin{aligned}
\Phi_1(x)&=x-1,\
\Phi_2(x)&=x+1,\
\Phi_3(x)&=x^2+x+1,\
\Phi_4(x)&=x^2+1,\
\Phi_5(x)&=x^4+x^3+x^2+x+1,\
\Phi_6(x)&=x^2-x+1.
\end{aligned}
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

We conclude that $$\zeta^p$$ is a root of $$f$$ for every prime
$$p\nmid n$$.

Now let $$a$$ be any positive integer relatively prime to $$n$$.
Every prime divisor of $$a$$ is coprime to $$n$$. Applying the
preceding result repeatedly shows that $$\zeta^a$$ is a root of
$$f$$.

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
\mathbb{Q}(\zeta_n) \cong
\mathbb{Q}[x]/(\Phi_n(x)).
$$

Every element has a unique representation

$$
a_0+a_1\zeta_n+\cdots+
a_{\varphi(n)-1}\zeta_n^{\varphi(n)-1},
\qquad a_i\in\mathbb{Q}.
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

### 6.3 Example: the fifth cyclotomic field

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

### 6.4 Algebraic structure

The quotient $$\mathbb{Q}[x]/(\Phi_n(x))$$ is a field because
$$\Phi_n(x)$$ is irreducible over $$\mathbb{Q}$$. Its operations
satisfy the usual field laws: associativity, commutativity,
distributivity, and the existence of additive and multiplicative
identities and multiplicative inverses for non-zero elements.

The implementation currently provides exact degree computation,
polynomial reduction, addition and multiplication. Conjugation,
field traces, norms, inverses and Galois automorphisms are natural
subsequent extensions.
