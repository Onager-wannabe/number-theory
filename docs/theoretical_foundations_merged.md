# Theoretical Foundations of Number Theory

## 1. Introduction

This document develops the mathematical foundations connecting quadratic
residues, quadratic reciprocity, Jacobi symbols and probabilistic primality
tests.

The progression is:

1. Quadratic residues and the Legendre symbol.
2. Euler's criterion and the supplementary laws.
3. Gauss's lemma.
4. The law of quadratic reciprocity.
5. The Jacobi symbol.
6. Carmichael numbers.
7. The Solovay–Strassen primality test.
8. The Miller–Rabin primality test.

The emphasis is on mathematical explanations and proofs rather than
implementation details. The corresponding API and implementation
documentation is maintained separately.

## 2. Divisibility and the Euclidean algorithm

For integers $$a$$ and $$b$$, not both zero, the greatest common divisor is the unique positive integer $$d$$ satisfying:

- $$d\mid a$$ and $$d\mid b$$;
- every common divisor of $$a$$ and $$b$$ divides $$d$$.

The Euclidean algorithm follows from the observation that

$$
\gcd(a,b)=\gcd(b,a\bmod b).
$$

Indeed, the common divisors of $$a$$ and $$b$$ are exactly the common divisors of $$b$$ and $$a-qb$$, for any integer $$q$$.

Repeated application gives a strictly decreasing sequence of non-negative remainders, so the algorithm terminates.

### 2.1 Bézout's identity

For any integers $$a,b$$, not both zero, there exist integers $$x,y$$ such that

$$
ax+by=\gcd(a,b).
$$

The extended Euclidean algorithm computes such coefficients.

If $$\gcd(a,n)=1$$, Bézout's identity gives

$$
ax+ny=1.
$$

Reducing modulo $$n$$,

$$
ax\equiv1\pmod n.
$$

Thus $$x$$ is a modular inverse of $$a$$ modulo $$n$$.

Conversely, if an inverse exists, then $$ax\equiv1\pmod n$$ implies that every common divisor of $$a$$ and $$n$$ divides 1. Hence the inverse exists if and only if

$$
\gcd(a,n)=1.
$$

## 3. Modular arithmetic and exponentiation

Congruence modulo $$n$$ is defined by

$$
a\equiv b\pmod n
\quad\Longleftrightarrow\quad
n\mid(a-b).
$$

Congruence is compatible with addition and multiplication. In particular,

$$
a\equiv b\pmod n
\quad\Longrightarrow\quad
a^k\equiv b^k\pmod n
$$

for every non-negative integer $$k$$.

### 3.1 Binary exponentiation

Write the exponent in binary:

$$
k=\sum_{i=0}^{r}\varepsilon_i2^i,
\qquad \varepsilon_i\in\{0,1\}.
$$

Then

$$
a^k=\prod_{i=0}^{r}(a^{2^i})^{\varepsilon_i}.
$$

Repeated squaring computes the powers $$a^{2^i}$$, reducing modulo $$n$$ after each multiplication.

This gives modular exponentiation in logarithmically many multiplications with respect to the exponent.

## 4. Prime numbers and the multiplicative group

If $$p$$ is prime, every non-zero residue modulo $$p$$ has a multiplicative inverse.

The non-zero residue classes therefore form a finite group:

$$
\mathbb F_p^\times
=
\{1,2,\ldots,p-1\}.
$$

Its order is

$$
|\mathbb F_p^\times|=p-1.
$$

A fundamental theorem states that this group is cyclic. Consequently, it has a generator $$g$$ such that every non-zero residue can be written as a power of $$g$$.

This cyclic structure is central to the theory of quadratic residues and primality tests.

## 5. Fermat's little theorem and Euler's theorem

### 5.1 Fermat's little theorem

If $$p$$ is prime and $$p\nmid a$$, then

$$
a^{p-1}\equiv1\pmod p.
$$

One proof uses the fact that multiplication by $$a$$ permutes the non-zero residues modulo $$p$$.

Multiplying all residues before and after this permutation gives

$$
a^{p-1}(p-1)!\equiv(p-1)!\pmod p.
$$

Since $$p$$ does not divide $$(p-1)!$$, cancellation gives the result.

### 5.2 Euler's theorem

Let $$n\geq1$$, and suppose $$\gcd(a,n)=1$$. Then

$$
a^{\varphi(n)}\equiv1\pmod n.
$$

The proof uses the finite multiplicative group of units modulo $$n$$ and Lagrange's theorem: the order of every element divides the order of the group.

For prime $$p$$,

$$
\varphi(p)=p-1,
$$

so Euler's theorem reduces to Fermat's little theorem.

## 6. Quadratic residues modulo a prime

Let p be an odd prime.

An integer a is a quadratic residue modulo p if there exists an integer x
such that

$$
x^2 \equiv a \pmod p.
$$

If no such x exists, a is a quadratic non-residue modulo p.

We consider non-zero residue classes modulo p. The multiplicative group

$$
\mathbb{F}_p^\times
$$

contains p - 1 elements.

Consider the map

$$
f:\mathbb{F}_p^\times\longrightarrow\mathbb{F}_p^\times,
\qquad f(x)=x^2.
$$

If

$$
x^2\equiv y^2\pmod p,
$$

then

$$
(x-y)(x+y)\equiv0\pmod p.
$$

Since p is prime,

$$
x\equiv y\pmod p
\quad\text{or}\quad
x\equiv-y\pmod p.
$$

Thus every value in the image has exactly two preimages, x and -x.

Consequently, there are exactly

$$
\frac{p-1}{2}
$$

non-zero quadratic residues modulo p, and equally many non-residues.

## 7. The Legendre symbol

For an odd prime p, the Legendre symbol is defined by

$$
\left(\frac{a}{p}\right)=
\begin{cases}
0, & p\mid a,\\
1, & a\text{ is a quadratic residue modulo }p,\\
-1, & a\text{ is a quadratic non-residue modulo }p.
\end{cases}
$$

### 7.1 Multiplicativity

For integers a and b,

$$
\left(\frac{ab}{p}\right)
=
\left(\frac{a}{p}\right)
\left(\frac{b}{p}\right).
$$

One way to see this is to use Euler's criterion.

### 7.2 Euler's criterion

For an integer a not divisible by p,

$$
\boxed{
\left(\frac{a}{p}\right)
\equiv a^{(p-1)/2}\pmod p.
}
$$

By Fermat's little theorem,

$$
a^{p-1}\equiv1\pmod p.
$$

Therefore, the value of

$$
a^{(p-1)/2}
$$

must be either 1 or -1 modulo p.

The value is 1 precisely when a is a square modulo p. Indeed, if
a = x², then

$$
a^{(p-1)/2}=x^{p-1}\equiv1\pmod p.
$$

Conversely, the polynomial

$$
X^{(p-1)/2}-1
$$

has at most (p - 1)/2 roots modulo p. All non-zero quadratic residues
are roots, and there are exactly that many. Hence there are no other
roots.

Multiplicativity follows immediately by raising ab to the power
(p - 1)/2.

### 7.3 The value at -1

Euler's criterion gives

$$
\left(\frac{-1}{p}\right)
\equiv(-1)^{(p-1)/2}\pmod p.
$$

Thus

$$
\boxed{
\left(\frac{-1}{p}\right)
=
(-1)^{(p-1)/2}.
}
$$

In particular, -1 is a quadratic residue modulo p if and only if

$$
p\equiv1\pmod4.
$$

### 7.4 The value at 2

The supplementary law for 2 is

$$
\boxed{
\left(\frac{2}{p}\right)
=
(-1)^{(p^2-1)/8}.
}
$$

Equivalently,

$$
\left(\frac{2}{p}\right)=1
$$

when

$$
p\equiv1\text{ or }7\pmod8,
$$

and

$$
\left(\frac{2}{p}\right)=-1
$$

when

$$
p\equiv3\text{ or }5\pmod8.
$$

This result follows from Gauss's lemma by counting the residues
2, 4, ..., p - 1 and determining how many exceed p/2.

## 8. Gauss's lemma

Let p be an odd prime and let a be an integer not divisible by p.

Set

$$
m=\frac{p-1}{2}.
$$

For each k from 1 to m, let r_k be the least positive residue of ak
modulo p.

Let nu denote the number of these residues satisfying

$$
r_k>\frac p2.
$$

Gauss's lemma states that

$$
\boxed{
\left(\frac{a}{p}\right)=(-1)^\nu.
}
$$

### 8.1 Proof

Define

$$
s_k=
\begin{cases}
r_k, & r_k<p/2,\\
p-r_k, & r_k>p/2.
\end{cases}
$$

The values s_k form a permutation of

$$
1,2,\ldots,m.
$$

To see this, suppose two values s_i and s_j were equal. Then

$$
ai\equiv aj\pmod p
$$

or

$$
ai\equiv-aj\pmod p.
$$

Since a is invertible modulo p, this implies

$$
i\equiv j\pmod p
$$

or

$$
i\equiv-j\pmod p.
$$

For 1 <= i,j <= m, the second possibility is impossible, and the first
implies i = j.

Therefore,

$$
\prod_{k=1}^{m}s_k=m!.
$$

For each of the nu residues greater than p/2, replacing r_k by p - r_k
introduces a factor of -1 modulo p. Hence

$$
\prod_{k=1}^{m}r_k
\equiv(-1)^\nu m!\pmod p.
$$

On the other hand,

$$
\prod_{k=1}^{m}r_k
\equiv a^m m!\pmod p.
$$

Since m! is invertible modulo p,

$$
a^m\equiv(-1)^\nu\pmod p.
$$

Euler's criterion now gives

$$
\left(\frac{a}{p}\right)=(-1)^\nu.
$$

This proves Gauss's lemma.

## 9. The law of quadratic reciprocity

For distinct odd primes p and q, the law of quadratic reciprocity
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
congruent to 3 modulo 4, in which case they have opposite signs.

### 9.1 A floor-sum formula

Let p be an odd prime, q an odd positive integer not divisible by p,
and set

$$
m=\frac{p-1}{2}.
$$

Write

$$
qk=pQ_k+r_k,
$$

where r_k is the least positive residue of qk modulo p.

The integers

$$
s_k=\min(r_k,p-r_k)
$$

form a permutation of 1, ..., m.

Let nu be the number of residues r_k greater than p/2.

Since p is odd, modulo 2 we have

$$
\sum_{k=1}^{m}r_k
\equiv
\sum_{k=1}^{m}s_k+\nu.
$$

But

$$
\sum_{k=1}^{m}s_k
=
\sum_{k=1}^{m}k.
$$

Summing the equations qk = pQ_k + r_k gives

$$
q\sum_{k=1}^{m}k
=
p\sum_{k=1}^{m}Q_k+
\sum_{k=1}^{m}r_k.
$$

Both p and q are odd. Reducing modulo 2 therefore yields

$$
\sum_{k=1}^{m}k
\equiv
\sum_{k=1}^{m}Q_k+
\sum_{k=1}^{m}k+\nu
\pmod2.
$$

Consequently,

$$
\nu\equiv
\sum_{k=1}^{m}Q_k
\pmod2.
$$

Since

$$
Q_k=\left\lfloor\frac{qk}{p}\right\rfloor,
$$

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

### 9.2 The lattice-point identity

For distinct odd primes p and q,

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

To understand this identity, consider the integer lattice points in
the rectangle

$$
1\leq k\leq\frac{p-1}{2},
\qquad
1\leq\ell\leq\frac{q-1}{2}.
$$

There are

$$
\frac{p-1}{2}\frac{q-1}{2}
$$

such points.

The first floor sum counts the points satisfying

$$
\ell<\frac{qk}{p},
$$

and the second counts those satisfying

$$
k<\frac{p\ell}{q}.
$$

No point lies on the line qk = p ell, because p and q are distinct
primes and the indicated ranges exclude their multiples.

Thus every point is counted exactly once.

### 9.3 Completing the proof

Applying the floor-sum formula to both Legendre symbols gives

$$
\left(\frac{q}{p}\right)
\left(\frac{p}{q}\right)
=
(-1)^{
\frac{p-1}{2}\frac{q-1}{2}
}.
$$

This proves quadratic reciprocity.

## 10. The Jacobi symbol

Let n be a positive odd integer with prime factorisation

$$
n=\prod_{i=1}^{r}p_i^{e_i}.
$$

The Jacobi symbol is defined by

$$
\boxed{
\left(\frac{a}{n}\right)
=
\prod_{i=1}^{r}
\left(\frac{a}{p_i}\right)^{e_i}.
}
$$

For prime n, the Jacobi symbol is the Legendre symbol.

For composite n, it retains important algebraic properties:

- Multiplicativity in the numerator.
- Multiplicativity in the denominator.
- A supplementary law for -1.
- A supplementary law for 2.
- A reciprocity law.

In particular, for positive odd coprime integers m and n,

$$
\left(\frac{m}{n}\right)
\left(\frac{n}{m}\right)
=
(-1)^{\frac{m-1}{2}\frac{n-1}{2}}.
$$

The supplementary law for 2 becomes

$$
\left(\frac{2}{n}\right)
=
(-1)^{(n^2-1)/8}.
$$

### 10.1 A crucial limitation

For composite n,

$$
\left(\frac{a}{n}\right)=1
$$

does not necessarily imply that a is a square modulo n.

For example,

$$
\left(\frac{2}{15}\right)
=
\left(\frac{2}{3}\right)
\left(\frac{2}{5}\right)
=(-1)(-1)=1.
$$

However, 2 is not a square modulo 15.

The squares modulo 15 are

$$
0,1,4,9,10.
$$

Thus the Jacobi symbol is not, in general, a test for quadratic
residuosity modulo a composite denominator.

## 11. Carmichael numbers

A composite positive integer n is a Carmichael number if

$$
a^{n-1}\equiv1\pmod n
$$

for every integer a relatively prime to n.

Such numbers pass Fermat's primality test for every admissible base.

Korselt's criterion states that a composite integer n is a Carmichael
number if and only if:

1. n is squarefree.
2. For every prime p dividing n,

   $$
   p-1\mid n-1.
   $$

### 11.1 The example 561

We have

$$
561=3\cdot11\cdot17.
$$

It is squarefree, and

$$
2\mid560,\qquad
10\mid560,\qquad
16\mid560.
$$

Therefore 561 is a Carmichael number.

It demonstrates that Fermat's primality test can be fooled by every
coprime base, even though the number is composite.

Carmichael numbers are consequently important examples when studying
probabilistic primality tests.

## 12. The Solovay–Strassen primality test

Let n be an odd integer greater than 2, and let a be relatively prime
to n.

The Solovay–Strassen test compares

$$
a^{(n-1)/2}\pmod n
$$

with the Jacobi symbol

$$
\left(\frac{a}{n}\right)\pmod n.
$$

If

$$
a^{(n-1)/2}
\not\equiv
\left(\frac{a}{n}\right)
\pmod n,
$$

then n is definitely composite.

A base satisfying the equality is called an Euler–Jacobi liar.

### 12.1 Why primes always pass

If n is prime, Euler's criterion gives

$$
a^{(n-1)/2}
\equiv
\left(\frac{a}{n}\right)
\pmod n.
$$

Thus every prime passes for every admissible base.

### 12.2 The error bound

For every odd composite n, at most half of the invertible residue
classes modulo n are Euler–Jacobi liars.

Consequently, with r independent uniformly chosen admissible bases,

$$
\boxed{
\Pr(\text{false acceptance})\leq2^{-r}.
}
$$

### 12.3 Group-theoretic proof of the bound

Let

$$
U(n)=(\mathbb Z/n\mathbb Z)^\times
$$

and define

$$
m=\frac{n-1}{2},
\qquad
\chi(a)=\left(\frac{a}{n}\right).
$$

For a in U(n), define

$$
h(a)=a^m\chi(a)^{-1}\pmod n.
$$

Both exponentiation by m and the Jacobi symbol are multiplicative.
Therefore h is a group homomorphism.

The set of Euler–Jacobi liars is precisely

$$
L=\ker h.
$$

Hence L is a subgroup of U(n).

We now show that L is a proper subgroup when n is composite.

**Case 1: n is not squarefree.**

Choose a prime power p^e exactly dividing n, with e >= 2.

By the Chinese remainder theorem, choose b satisfying

$$
b\equiv1+p^{e-1}\pmod{p^e}
$$

and

$$
b\equiv1\pmod{n/p^e}.
$$

This b is relatively prime to n.

Since b is congruent to 1 modulo every prime divisor of n,

$$
\chi(b)=1.
$$

The binomial theorem gives

$$
b^m
\equiv
1+mp^{e-1}
\pmod{p^e}.
$$

Since p does not divide m, this is not congruent to 1 modulo p^e.

Thus

$$
b^m\not\equiv\chi(b)\pmod n,
$$

so b is not in L.

**Case 2: n is squarefree.**

Since n is composite, it has at least two distinct prime divisors.
Choose two of them, p and q.

Choose a quadratic non-residue c modulo p. By the Chinese remainder
theorem, choose b such that

$$
b\equiv c\pmod p
$$

and

$$
b\equiv1
$$

modulo every other prime divisor of n.

Then

$$
\chi(b)=-1.
$$

However, modulo q,

$$
b^m\equiv1\pmod q.
$$

Since q is odd, 1 and -1 are distinct modulo q. Hence

$$
b^m\not\equiv\chi(b)\pmod n.
$$

Again b is not in L.

We have proved that L is a proper subgroup of U(n).

Every proper subgroup of a finite group has index at least 2.
Therefore

$$
|L|\leq\frac{\varphi(n)}2.
$$

This proves the bound.

For an implementation that samples integers from 2 through n - 1
and rejects non-coprime bases, the same upper bound of 1/2 applies:
the identity residue 1 is a liar but is not sampled, and all
non-units are rejected.

For r independent rounds, the probability of passing every round
is at most

$$
\left(\frac12\right)^r=2^{-r}.
$$

## 13. Miller–Rabin primality test

Let n be an odd integer greater than 2.

Write

$$
n-1=2^s d,
\qquad d\text{ odd}.
$$

For a base a relatively prime to n, calculate

$$
x_0=a^d\pmod n
$$

and then repeatedly square:

$$
x_{j+1}=x_j^2\pmod n.
$$

The base passes if

$$
x_0\equiv1\pmod n
$$

or if

$$
x_j\equiv-1\pmod n
$$

for some j satisfying 0 <= j < s.

Otherwise, the base proves that n is composite.

### 13.1 Why primes always pass

Suppose n is prime.

By Fermat's little theorem,

$$
a^{n-1}\equiv1\pmod n.
$$

Therefore

$$
x_s=a^{2^s d}\equiv1\pmod n.
$$

If x_0 is not 1, consider the first index j for which

$$
x_j\equiv1\pmod n.
$$

Then x_{j-1} is a square root of 1 modulo n, but it is not 1.
Since n is prime, the only other possibility is

$$
x_{j-1}\equiv-1\pmod n.
$$

Thus every admissible base passes when n is prime.

### 13.2 Example: 341

Consider

$$
341=11\cdot31.
$$

We have

$$
340=4\cdot85.
$$

For base a = 2,

$$
2^{85}\equiv32\pmod{341}.
$$

Squaring gives

$$
32^2=1024\equiv1\pmod{341}.
$$

But

$$
32\not\equiv1\pmod{341}
$$

and

$$
32\not\equiv-1\pmod{341}.
$$

Thus 2 is a strong witness to the compositeness of 341.

### 13.3 The strong-liar bound

The fundamental theorem for Miller–Rabin states that, for every
odd composite n, at most one quarter of the invertible residue
classes modulo n are strong liars.

Therefore, for r independent uniformly chosen admissible bases,

$$
\boxed{
\Pr(\text{false acceptance})\leq4^{-r}.
}
$$

The proof requires a more detailed count of compatible power orders
in the prime-power components of n.

The Chinese remainder theorem decomposes

$$
U(n)\cong
\prod_i U(p_i^{e_i}).
$$

A strong liar must satisfy the Miller–Rabin power-chain condition
in every component, and the components must reach -1 at the same
stage. This synchronisation is the essential restriction.

**Proof status:** The theorem and its structural explanation are
recorded here, but the complete counting proof of the one-quarter
bound has not yet been established in this project. It should be
added only after a fully rigorous derivation.

## 14. Cyclic groups and the structure of Miller–Rabin

For an odd prime $$p$$, the group

$$
U(p)=\mathbb F_p^\times
$$

is cyclic of order $$p-1$$.

For an odd prime power $$p^e$$, the group

$$
U(p^e)
$$

is also cyclic, with order

$$
\varphi(p^e)=p^{e-1}(p-1).
$$

If

$$
N=2^t u,\qquad u\text{ odd},
$$

then a cyclic group of order $$N$$ contains exactly

$$
2^{\min(j,t)}
$$

solutions to

$$
x^{2^j}=1.
$$

In particular, it contains exactly

$$
\begin{cases}
1,&j=0,\\
2^{j-1},&1\leq j\leq t
\end{cases}
$$

elements of exact order $$2^j$$.

These counts are useful when analysing the repeated-squaring sequence in Miller–Rabin.

### 14.1 The Chinese remainder theorem for unit groups

If $$\gcd(m,n)=1$$, the Chinese remainder theorem gives

$$
U(mn)\cong U(m)\times U(n).
$$

More generally, if

$$
n=\prod_{i=1}^{t}p_i^{e_i},
$$

then

$$
\boxed{
U(n)\cong\prod_{i=1}^{t}U(p_i^{e_i}).
}
$$

A congruence modulo $$n$$ therefore holds exactly when it holds in every prime-power component.

For Miller–Rabin, this means that the local power sequences must satisfy the acceptance condition simultaneously.

This is the key structural difference between prime and composite moduli.

## 15. Comparison of the primality tests

| Test | Main mathematical tool | Error bound per round |
|---|---|---:|
| Fermat | Fermat's little theorem | No universal bound of this form |
| Solovay–Strassen | Jacobi symbol and Euler's criterion | $$1/2$$ |
| Miller–Rabin | Repeated squaring and element orders | $$1/4$$ |

For independent rounds, the corresponding upper bounds are:

$$
\text{Solovay--Strassen: }2^{-r}
$$

and

$$
\text{Miller--Rabin: }4^{-r}.
$$

Both tests have one-sided error:

- A composite result is conclusive.
- A probable-prime result is not, in general, a proof of primality.

## 16. Further mathematical directions

The material developed here leads naturally to several further topics:

1. A complete proof of the Miller–Rabin one-quarter bound.
2. Cyclic groups and the structure of finite multiplicative groups.
3. The Chinese remainder theorem in greater depth.
4. Carmichael numbers and Korselt's criterion.
5. Deterministic primality testing and the AKS theorem.
6. Quadratic reciprocity and its applications in computational number theory.

## 17. Summary of the mathematical relationships

The main ideas form the following chain:

1. The Euclidean algorithm provides gcds and modular inverses.
2. Modular exponentiation makes large powers computationally practical.
3. Finite multiplicative groups explain Fermat's and Euler's theorems.
4. Quadratic residues lead to the Legendre symbol and Euler's criterion.
5. Gauss's lemma gives a combinatorial method for evaluating Legendre symbols.
6. Floor sums and lattice-point counting lead to quadratic reciprocity.
7. The Jacobi symbol extends these computational rules to odd composite denominators.
8. Solovay–Strassen uses the Jacobi symbol to construct probabilistic compositeness tests.
9. Carmichael numbers demonstrate the limitations of Fermat's test.
10. Miller–Rabin uses repeated squaring and the structure of multiplicative groups to obtain a stronger probabilistic test.
11. The Chinese remainder theorem explains how the behaviour modulo prime-power factors combines modulo a composite integer.

These results connect elementary number theory, finite group theory and efficient algorithms.

## 18. Suggested references

- G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*.
- Kenneth H. Rosen, *Elementary Number Theory and Its Applications*.
- Ivan Niven, Herbert S. Zuckerman and Hugh L. Montgomery, *An Introduction to the Theory of Numbers*.
- Richard Crandall and Carl Pomerance, *Prime Numbers: A Computational Perspective*.

The references provide further treatments of quadratic reciprocity, Jacobi symbols, Carmichael numbers and probabilistic primality testing.

## 19. Related project documentation

- ` — Legendre symbol and its computational properties.
- ` — primality algorithms and their implementation.
- ` — primality-test implementations.
