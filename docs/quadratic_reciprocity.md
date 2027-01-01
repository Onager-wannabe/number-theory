# Quadratic Reciprocity

## 1. Introduction

Quadratic reciprocity is one of the central theorems of elementary number
theory. It describes the relationship between the solvability of the two
congruences $x^2 \equiv p \pmod q$ and
$y^2 \equiv q \pmod p$, where $p$ and $q$ are distinct odd primes.

The theorem is expressed naturally using the Legendre symbol. Its proof
will be developed through quadratic residues, Euler's criterion, Gauss's
lemma, and a lattice-point identity.

The final sections introduce the Jacobi symbol, which extends the
reciprocity law to positive odd composite denominators.

## 2. Quadratic residues modulo a prime

Let $p$ be an odd prime.

An integer $a$ is a quadratic residue modulo $p$ if there exists an
integer $x$ such that $x^2 \equiv a \pmod p$.
Otherwise, $a$ is a quadratic non-residue modulo $p$.

We first consider non-zero residue classes. The multiplicative group
$\mathbb F_p^\times$ contains $p-1$ elements. Consider the map
$f:\mathbb F_p^\times\longrightarrow\mathbb F_p^\times$ given by
$f(x)=x^2$. If $x^2\equiv y^2\pmod p$, then
$(x-y)(x+y)\equiv0\pmod p$. Since $p$ is prime, this implies
$x\equiv y\pmod p$ or $x\equiv-y\pmod p$.

Thus every value in the image has exactly two preimages, $x$ and $-x$.
These are distinct because $p$ is odd and $x$ is non-zero.

Consequently, there are exactly $(p-1)/2$ non-zero quadratic residues modulo $p$, and equally many non-residues.

## 3. The Legendre symbol

For an odd prime $p$, the Legendre symbol is defined by

$$
\left(\frac{a}{p}\right)=
\begin{cases}
0, & p\mid a,\\
1, & a\text{ is a non-zero quadratic residue modulo }p,\\
-1, & a\text{ is a quadratic non-residue modulo }p.
\end{cases}
$$

The symbol depends only on the residue class of $a$ modulo $p$.

### 3.1 Euler's criterion

For an integer $a$ not divisible by $p$, Euler's criterion states that

$$
\boxed{
\left(\frac{a}{p}\right)
\equiv a^{(p-1)/2}\pmod p.
}
$$

By Fermat's little theorem, $a^{p-1}\equiv1\pmod p$.

Therefore $a^{(p-1)/2}$ is a square root of $1$ modulo $p$, so it
must be congruent to either $1$ or $-1$.

If $a=x^2$ modulo $p$, then
$a^{(p-1)/2}=x^{p-1}\equiv1\pmod p$.

Conversely, suppose that $a^{(p-1)/2}\equiv1\pmod p$.
Then $a$ is a root of the polynomial $X^{(p-1)/2}-1$
over $\mathbb F_p. A non-zero polynomial of degree $(p-1)/2$ over a
field has at most $(p-1)/2$ roots. All non-zero quadratic residues are
roots, and there are exactly that many. Hence there are no other roots.

This proves Euler's criterion.

### 3.2 Multiplicativity

For all integers $a$ and $b$,

$$
\boxed{
\left(\frac{ab}{p}\right)
=
\left(\frac{a}{p}\right)
\left(\frac{b}{p}\right).
}
$$

When neither integer is divisible by $p$, this follows from Euler's
criterion:
$(ab)^{(p-1)/2}\equiv a^{(p-1)/2}b^{(p-1)/2}\pmod p$.

If either integer is divisible by $p$, both sides are zero.

### 3.3 The supplementary law for $-1$

Euler's criterion gives
$\left(\frac{-1}{p}\right)\equiv(-1)^{(p-1)/2}\pmod p$.

Since both sides are in $\{-1,1\}$, this gives the exact equality

$$
\boxed{
\left(\frac{-1}{p}\right)=(-1)^{(p-1)/2}.
}
$$

In particular, $-1$ is a quadratic residue modulo $p$ if and only if
$p\equiv1\pmod4$.

### 3.4 The supplementary law for $2$

The second supplementary law is

$$
\boxed{
\left(\frac{2}{p}\right)
=
(-1)^{(p^2-1)/8}.
}
$$

Equivalently,

$$
\left(\frac{2}{p}\right)=
\begin{cases}
1, & p\equiv1,7\pmod8,\\
-1, & p\equiv3,5\pmod8.
\end{cases}
$$

We will derive this formula from Gauss's lemma in Section 4.2.

## 4. Gauss's lemma

Let $p$ be an odd prime and let $a$ be an integer not divisible by $p$.
Set $m=\frac{p-1}{2}$.

For each $k=1,\ldots,m$, let $r_k$ be the least positive residue of
$ak$ modulo $p$.

Let $\nu$ be the number of these residues satisfying

$$
r_k>\frac p2.
$$

Gauss's lemma states that

$$
\boxed{
\left(\frac{a}{p}\right)=(-1)^\nu.
}
$$

### 4.1 Proof of Gauss's lemma

Define

$$
s_k=
\begin{cases}
r_k, & r_k<p/2,\\
p-r_k, & r_k>p/2.
\end{cases}
$$

The values $s_k$ form a permutation of

$$
1,2,\ldots,m.
$$

To prove this, suppose that $s_i=s_j$. Then

$$
ai\equiv aj\pmod p
$$

or

$$
ai\equiv-aj\pmod p.
$$

Since $a$ is invertible modulo $p$, this implies

$$
i\equiv j\pmod p
\quad\text{or}\quad
i\equiv-j\pmod p.
$$

The first possibility implies $i=j$, because $1\leq i,j\leq m<p$.
The second would imply $p\mid(i+j)$, which is impossible because

$$
2\leq i+j\leq2m=p-1.
$$

Thus the values are distinct and must form the stated permutation.
Consequently,

$$
\prod_{k=1}^{m}s_k=m!.
$$

For each of the $\nu$ residues greater than $p/2$, replacing $r_k$ by
$p-r_k$ introduces a factor of $-1$ modulo $p$. Hence

$$
\prod_{k=1}^{m}r_k
\equiv(-1)^\nu m!\pmod p.
$$

On the other hand,

$$
\prod_{k=1}^{m}r_k
\equiv a^m m!\pmod p.
$$

Since $m!$ is invertible modulo $p$, cancellation gives

$$
a^m\equiv(-1)^\nu\pmod p.
$$

Euler's criterion now yields

$$
\left(\frac{a}{p}\right)=(-1)^\nu.
$$

This proves Gauss's lemma.

### 4.2 Derivation of the supplementary law for $2$

Apply Gauss's lemma with $a=2$. The least positive residues are
$2,4,6,\ldots,2m$. The number $\nu$ of these residues greater than
$p/2$ is $\nu=m-\left\lfloor\frac p4\right\rfloor$.

Writing the odd prime $p$ in its four possible residue classes modulo
$8$ gives

$$
\begin{array}{c|c|c}
p\bmod8 & \nu & (-1)^\nu\\
\hline
1 & \text{even} & 1\\
3 & \text{odd} & -1\\
5 & \text{odd} & -1\\
7 & \text{even} & 1
\end{array}
$$

The parity in the last column agrees with
$(-1)^{(p^2-1)/8}$. Therefore

$$
\left(\frac{2}{p}\right)=(-1)^{(p^2-1)/8}.
$$

This proves the supplementary law.

## 5. The law of quadratic reciprocity

For distinct odd primes $p$ and $q$, the law of quadratic reciprocity
states that

$$
\boxed{
\left(\frac{p}{q}\right)
\left(\frac{q}{p}\right)
=
(-1)^{\frac{p-1}{2}\frac{q-1}{2}}.
}
$$

Thus the two Legendre symbols are equal unless both primes are
congruent to $3$ modulo $4$. In that case, they have opposite signs.

We prove the theorem using Gauss's lemma and a lattice-point identity.

### 5.1 A floor-sum formula

Let $p$ be an odd prime, and let $q$ be a positive odd integer not
divisible by $p$. Set $m=(p-1)/2$. Write
$qk=pQ_k+r_k$, where $r_k$ is the least positive residue of $qk$
modulo $p$. As in the proof of Gauss's lemma, the integers
$s_k=\min(r_k,p-r_k)$ form a permutation of $1,\ldots,m$.

Let $\nu$ be the number of residues $r_k$ greater than $p/2$.
Since $p$ is odd, modulo $2$ we have

$$
\sum_{k=1}^{m}r_k
\equiv
\sum_{k=1}^{m}s_k+\nu.
$$

But $\sum_{k=1}^{m}s_k=\sum_{k=1}^{m}k$.

Summing the equations $qk=pQ_k+r_k$ gives

$$
q\sum_{k=1}^{m}k
=
p\sum_{k=1}^{m}Q_k+\sum_{k=1}^{m}r_k.
$$

Both $p$ and $q$ are odd. Reducing modulo $2$ therefore yields

$$
\sum_{k=1}^{m}k
\equiv
\sum_{k=1}^{m}Q_k+\sum_{k=1}^{m}k+\nu
\pmod2.
$$

Consequently,

$$
\nu\equiv\sum_{k=1}^{m}Q_k\pmod2.
$$

Since $Q_k=\left\lfloor\frac{qk}{p}\right\rfloor$,
Gauss's lemma gives

$$
\boxed{
\left(\frac{q}{p}\right)
=
(-1)^{
\sum_{k=1}^{(p-1)/2}
\left\lfloor qk/p\right\rfloor
}.
}
$$

### 5.2 The lattice-point identity

For distinct odd primes $p$ and $q$, we have

$$
\begin{aligned}
&\sum_{k=1}^{(p-1)/2}
\left\lfloor\frac{qk}{p}\right\rfloor\\
&\quad+
\sum_{\ell=1}^{(q-1)/2}
\left\lfloor\frac{p\ell}{q}\right\rfloor
=
\frac{p-1}{2}\frac{q-1}{2}.
\end{aligned}
$$

Consider the integer lattice points in the rectangle defined by
$1\leq k\leq(p-1)/2$ and $1\leq\ell\leq(q-1)/2$.
There are $(p-1)(q-1)/4$ such points.

The first floor sum counts the points satisfying
$\ell<qk/p$, and the second counts those satisfying $k<p\ell/q$.

No point lies on the line $qk=p\ell$. Indeed, since $p$ and $q$
are distinct primes, this equality would force $p\mid k$ and
$q\mid\ell$, which is impossible in the indicated ranges.

Every lattice point is therefore counted exactly once. This proves
the identity.

### 5.3 Completing the proof

Applying the floor-sum formula to both Legendre symbols gives

$$
\left(\frac{q}{p}\right)
\left(\frac{p}{q}\right)
=
(-1)^{
\sum_{k=1}^{(p-1)/2}\lfloor qk/p\rfloor
+
\sum_{\ell=1}^{(q-1)/2}\lfloor p\ell/q\rfloor
}.
$$

The lattice-point identity makes the exponent equal to
$(p-1)(q-1)/4$. Hence

$$
\boxed{
\left(\frac{p}{q}\right)
\left(\frac{q}{p}\right)
=
(-1)^{\frac{p-1}{2}\frac{q-1}{2}}.
}
$$

This completes the proof of quadratic reciprocity.

## 6. The Jacobi symbol

The Jacobi symbol extends the Legendre symbol to every positive odd
denominator.

Let $n$ be a positive odd integer with prime factorisation
$n=\prod_{i=1}^{r}p_i^{e_i}$.

The Jacobi symbol is defined by

$$
\boxed{
\left(\frac{a}{n}\right)
=
\prod_{i=1}^{r}
\left(\frac{a}{p_i}\right)^{e_i}.
}
$$

For prime $n$, the Jacobi symbol is exactly the Legendre symbol.

For composite $n$, it retains important algebraic properties:
multiplicativity in both numerator and denominator, periodicity in the
numerator, supplementary laws for $-1$ and $2$, and a quadratic
reciprocity law.

In particular, for positive odd coprime integers $m$ and $n$,

$$
\boxed{
\left(\frac{m}{n}\right)
\left(\frac{n}{m}\right)
=
(-1)^{\frac{m-1}{2}\frac{n-1}{2}}.
}
$$

This follows by factoring $m$ and $n$ into prime powers and applying
quadratic reciprocity to each pair of distinct prime factors. The
parity of the resulting exponent is determined by the residue classes
of $m$ and $n$ modulo $4$.

The supplementary law for $2$ becomes

$$
\boxed{
\left(\frac{2}{n}\right)=(-1)^{(n^2-1)/8}.
}
$$

### 6.1 A crucial limitation

For composite $n$, $\left(\frac{a}{n}\right)=1$ does not
necessarily imply that $a$ is a square modulo $n$.

For example,

$$
\left(\frac{2}{15}\right)
=
\left(\frac{2}{3}\right)
\left(\frac{2}{5}\right)
=(-1)(-1)=1.
$$

However, $2$ is not a square modulo $15$. The squares modulo
$15$ are $0,1,4,9,10$.

Thus the Jacobi symbol is not, in general, a test for quadratic
residuosity modulo a composite denominator.

This distinction is important in primality-testing algorithms such as
Solovay–Strassen.

## 7. Worked examples

### 7.1 Applying quadratic reciprocity

Consider $\left(\frac{5}{11}\right)$. Since $5$ and $11$ are
distinct odd primes, quadratic reciprocity gives

$$
\left(\frac{5}{11}\right)
\left(\frac{11}{5}\right)
=
(-1)^{2\cdot5}=1.
$$

Therefore,

$$
\left(\frac{5}{11}\right)
=
\left(\frac{11}{5}\right)
=
\left(\frac{1}{5}\right)=1.
$$

Thus $5$ is a quadratic residue modulo $11$.

### 7.2 A Jacobi symbol that does not detect a square

As shown above,

$$
\left(\frac{2}{15}\right)=1,
$$

but $2$ is not a square modulo $15$.

This illustrates why the Jacobi symbol cannot replace the Legendre
symbol when the question is whether a number is a quadratic residue
modulo a composite denominator.

## 8. Computational connections

The Legendre and Jacobi symbols provide exact arithmetic tools for
studying quadratic residues.

The library exposes the following functions:

- `legendre_symbol(a, p)`: computes the Legendre symbol for an odd
  prime denominator.
- `jacobi_symbol(a, n)`: computes the Jacobi symbol for a positive
  odd denominator.

The Legendre-symbol implementation validates that its denominator is
an odd prime and then delegates the calculation to the Jacobi-symbol
implementation. The Jacobi algorithm uses repeated reduction,
supplementary laws, and quadratic reciprocity; it does not factor the
denominator.

See [Legendre Symbol](legendre.md) and [Jacobi Symbol](jacobi.md)
for API details, validation rules, implementation notes, and examples.

The theory also connects directly to primality testing. In particular,
the Solovay–Strassen test uses the Jacobi symbol to compare a modular
exponentiation with a symbol value. The limitation in Section 6.1
explains why this comparison can detect compositeness but does not
make the Jacobi symbol a general quadratic-residuosity test.

See [Primality Testing](primality.md) for the related algorithms.

## 9. Further reading

- [Elementary Number Theory](elementary_number_theory.md)
- [Legendre Symbol](legendre.md)
- [Jacobi Symbol](jacobi.md)
- [Primality Testing](primality.md)
- [Finite Groups](finite_groups.md)
