# MathJax rendering test

## Set definitions

$$
G_n= \bigl\lbrace a\in\lbrace 1,\ldots,n-1\rbrace: a^{2^{i_0}k}\equiv \pm1\pmod n \bigr\rbrace.
$$

$$
F_n= \bigl\lbrace a\in\lbrace 1,\ldots,n-1\rbrace: a^{n-1}\equiv 1\pmod n \bigr\rbrace.
$$

$$
H_n= \bigl\lbrace a\in U(n): a^{2^{i_0}k}\equiv \pm1 \pmod {p_\ell^{\alpha_\ell}} \text{ for every }\ell \bigr\rbrace.
$$

$$
\Phi_n(x) = \frac{x^n - 1}{\displaystyle\prod_{\substack{d \mid n \\ d < n}} \Phi_d(x)}.
$$

$\Phi_n(x) = \frac{x^n - 1}{\displaystyle\prod_{\substack{d \mid n \\ d < n}} \Phi_d(x)}$

$$
\Phi_n(x) = \frac{x^n - 1}{\displaystyle\prod_{\substack{d \mid n\\ d < n}} \Phi_d(x)}.
$$
### 7.2 Field trace

The field trace is the sum over all Galois embeddings:

$$
\mathrm{Tr}_{K_n/\mathbb{Q}}(\alpha) = \sum_{a\in(\mathbb{Z}/n\mathbb{Z})^\times}\sigma_a(\alpha).
$$

The result belongs to $\mathbb{Q}$.

### 7.3 Field norm

The field norm is the product over all Galois embeddings:

$$
\mathrm{N}_{K_n/\mathbb{Q}}(\alpha) = \prod_{a\in(\mathbb{Z}/n\mathbb{Z})^\times}\sigma_a(\alpha).
$$

The result also belongs to $\mathbb{Q}$.

For a rational element $r\in\mathbb{Q}$, these definitions
give

$$
\mathrm{Tr}_{K_n/\mathbb{Q}}(r) = \varphi(n)r,\qquad\mathrm{N}_{K_n/\mathbb{Q}}(r)=r^{\varphi(n)}.
$$

### 7.4 Examples

In the fifth cyclotomic field, the conjugates of $\zeta_5$ are

$$
\zeta_5,\quad
\zeta_5^2,\quad
\zeta_5^3,\quad
\zeta_5^4.
$$

Since

$$
1+\zeta_5+\zeta_5^2+\zeta_5^3+\zeta_5^4=0,
$$

we obtain

$$
\mathrm{Tr}_{K_5/\mathbb{Q}}(\zeta_5)=-1,\qquad\mathrm{N}_{K_5/\mathbb{Q}}(\zeta_5)=1.
$$

For $1-\zeta_5$, the trace is

$$
\mathrm{Tr}_{K_5/\mathbb{Q}}(1-\zeta_5)=5.
$$

Its norm is

$$
\mathrm{N}_{K_5/\mathbb{Q}}(1-\zeta_5)=\prod_{a=1}^{4}(1-\zeta_5^a)=\Phi_5(1)=5.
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
cyclotomic field operations. The case $n=1$ is supported and
corresponds to the trivial extension $\mathbb{Q}/\mathbb{Q}$.

### 7.6 Minimal polynomials

Let

$$
K_n=\mathbb{Q}(\zeta_n)
$$

and let $\alpha\in K_n$. The Galois group is identified with
the invertible residue classes modulo $n$. Its automorphisms
act by

$$
\sigma_a(\zeta_n)=\zeta_n^a,\qquad \gcd(a,n)=1.
$$

The minimal polynomial of $\alpha$ over $\mathbb{Q}$ is
the product over its distinct Galois conjugates:

$$
m_\alpha(x)=\prod_{\beta\in\mathrm{Orb}(\alpha)}(x-\beta),
$$

where

$$
\mathrm{Orb}(\alpha)=\{\sigma_a(\alpha):a\in(\mathbb{Z}/n\mathbb{Z})^\times\}
$$

is a set, so repeated conjugate values occur only once.

Since $K_n/\mathbb{Q}$ is a Galois extension, the number of
distinct conjugates of $\alpha$ equals
$[\mathbb{Q}(\alpha):\mathbb{Q}]$. Hence the polynomial above
is the minimal polynomial of $\alpha$ over $\mathbb{Q}$.

This distinction matters because different automorphisms can fix
the same element. The number of distinct conjugates is the degree
of the minimal polynomial and can be strictly smaller than
the degree $\varphi(n)$ of the ambient cyclotomic field.

For example, in $\mathbb{Q}(\zeta_5)$,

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
$\mathbb{Q}$ in ascending order, as a tuple of
`fractions.Fraction` values.

The implementation obtains the Galois conjugates, removes
duplicate field-element representations, and forms the product
of the corresponding linear factors using exact field arithmetic.
It verifies that the resulting coefficients are rational.

All calculations are exact. The function uses the same index
and coefficient validation rules as the other cyclotomic-field
operations. The case $n=1$ is supported.

