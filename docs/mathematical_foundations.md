# Theoretical Foundations of Number Theory

## 1. Introduction

This document develops the mathematical foundations of several central
topics in elementary and computational number theory. It presents the
underlying definitions, theorems, structural connections and detailed
proofs that explain why the algorithms and arithmetic functions in the
library work.

The material progresses from fundamental properties of integers to
more advanced results concerning finite groups, quadratic residues and
primality testing.

The main topics are:

1. **Divisibility and modular arithmetic:** divisibility, the Euclidean
   algorithm, Bézout's identity, modular inverses and binary
   exponentiation.
2. **Prime numbers and multiplicative groups:** finite groups of units,
   Fermat's little theorem and Euler's theorem.
3. **Quadratic residues:** the Legendre symbol, Euler's criterion,
   supplementary laws and Gauss's lemma.
4. **Quadratic reciprocity:** the law of quadratic reciprocity and its
   proof using floor sums and lattice-point counting.
5. **The Jacobi symbol:** its definition, algebraic properties,
   reciprocity law and limitations for composite moduli.
6. **Carmichael numbers:** Fermat pseudoprimes, Korselt's criterion and
   a complete proof of the criterion.
7. **Probabilistic primality testing:** the mathematical foundations
   of the Solovay–Strassen and Miller–Rabin tests, including their
   error bounds and group-theoretic proofs.
8. **Finite cyclic groups and congruence systems:** the structure of
   multiplicative groups, the Chinese remainder theorem and its
   generalisation to non-coprime moduli.
9. **Multiplicative orders and primitive roots:** order divisibility,
   order-reduction, the characterisation of moduli admitting primitive
   roots and the number of primitive roots.

The emphasis is on mathematical understanding and rigorous proofs
rather than implementation details or benchmark results. Those topics
are documented separately in the library's API, algorithm and
benchmark documentation.

The sections are intended to form a connected mathematical development:
group theory explains exponentiation modulo integers, quadratic
reciprocity leads to the Jacobi symbol, and the structure of finite
groups provides the tools needed to analyse primality tests,
multiplicative orders and primitive roots.

## 2. Divisibility and the Euclidean algorithm

For integers $$a$$ and $$b$$, not both zero, the greatest common divisor is the unique positive integer $$d$$ satisfying:

- $$d\mid a$$ and $$d\mid b$$;
- every common divisor of $$a$$ and $$b$$ divides $$d$$.

The Euclidean algorithm follows from the observation that

$$
\gcd(a,b)=\gcd(b,a\bmod b).
$$

Indeed, the common divisors of $$a$$ and $$b$$ are exactly the common divisors of $$b$$ and $$a-qb$$, for any integer $$q$$.

Replacing the inputs by their absolute values if necessary, repeated application gives a strictly decreasing sequence of non-negative remainders until the remainder is zero. Thus the algorithm terminates.

### 2.1 Bézout's identity

For any integers $$a,b$$, not both zero, there exist integers $$x,y$$ such that

$$
ax+by=\gcd(a,b).
$$

The extended Euclidean algorithm computes such coefficients.

Let $$n>1$$. If $$\gcd(a,n)=1$$, Bézout's identity gives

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
a\equiv b\pmod n \quad\Longleftrightarrow\quad n\mid(a-b).
$$

Congruence is compatible with addition and multiplication. In particular,

$$
a\equiv b\pmod n \quad\Longrightarrow\quad a^k\equiv b^k\pmod n
$$

for every non-negative integer $$k$$.

### 3.1 Binary exponentiation

Write the exponent in binary:

$$
k=\sum_{i=0}^{r}\varepsilon_i2^i, \qquad \varepsilon_i\in\lbrace0,1\rbrace.
$$

Then

$$
a^k=\prod_{i=0}^{r}(a^{2^i})^{\varepsilon_i}.
$$

Repeated squaring computes the powers $$a^{2^i}$$, reducing modulo $$n$$ after each multiplication.

For $$k\geq1$$, this requires $$O(\log k)$$ modular multiplications. The case $$k=0$$ is handled separately by returning $$1\bmod n$$.

**Applications**

Binary exponentiation is particularly important when computing large powers modulo an integer. Instead of constructing the potentially enormous integer $$a^k$$, the intermediate results are reduced modulo $$n$$ throughout the computation.

The library provides this functionality through `modular_pow(base, exponent, modulus)`. Modular exponentiation is also a fundamental operation in several primality-testing algorithms, including Fermat's test, Solovay–Strassen and Miller–Rabin. It is widely used in public-key cryptography, for example in RSA and Diffie–Hellman key exchange.

Thus, binary exponentiation is not merely an optimisation: it makes computations involving very large exponents computationally feasible.
## 4. Prime numbers and the multiplicative group

If $$p$$ is prime, every non-zero residue modulo $$p$$ has a multiplicative inverse.

The non-zero residue classes form the multiplicative group of the finite field $$\mathbb F_p$$:

$$
\mathbb F_p^\times = \lbrace1,2,\ldots,p-1\rbrace.
$$

Its order is

$$
|\mathbb F_p^\times|=p-1.
$$

**Theorem.** The multiplicative group of every finite field is cyclic. Consequently, this group has a generator $$g$$ such that every non-zero residue can be written as a power of $$g$$.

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

Let $$n>1$$, and suppose $$\gcd(a,n)=1$$. Then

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
f:\mathbb{F}_p^\times\longrightarrow\mathbb{F}_p^\times, \qquad f(x)=x^2.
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
x\equiv y\pmod p \quad\text{or}\quad x\equiv-y\pmod p.
$$

Thus every value in the image has exactly two preimages, $$x$$ and $$-x$$. Since $$p$$ is odd and $$x$$ is non-zero, these two preimages are distinct. Hence the map is exactly two-to-one.

Consequently, there are exactly

$$
\frac{p-1}{2}
$$

non-zero quadratic residues modulo p, and equally many non-residues.

## 7. The Legendre symbol

For an odd prime p, the Legendre symbol is defined by

$$
\left(\frac{a}{p}\right)= \begin{cases} 0, & p\mid a,\\ 1, & a\text{ is a quadratic residue modulo }p,\\ -1, & a\text{ is a quadratic non-residue modulo }p. \end{cases}
$$

### 7.1 Multiplicativity

For integers a and b,

$$
\left(\frac{ab}{p}\right) = \left(\frac{a}{p}\right) \left(\frac{b}{p}\right).
$$

One way to see this is to use Euler's criterion.

### 7.2 Euler's criterion

For an integer a not divisible by p,

$$
\boxed{ \left(\frac{a}{p}\right) \equiv a^{(p-1)/2}\pmod p. }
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
\left(\frac{-1}{p}\right) \equiv(-1)^{(p-1)/2}\pmod p.
$$

Thus

$$
\boxed{ \left(\frac{-1}{p}\right) = (-1)^{(p-1)/2}. }
$$

In particular, -1 is a quadratic residue modulo p if and only if

$$
p\equiv1\pmod4.
$$

### 7.4 The value at 2

The supplementary law for 2 is

$$
\boxed{ \left(\frac{2}{p}\right) = (-1)^{(p^2-1)/8}. }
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
\boxed{ \left(\frac{a}{p}\right)=(-1)^\nu. }
$$

### 8.1 Proof

Define

$$
s_k= \begin{cases} r_k, & r_k<p/2,\\ p-r_k, & r_k>p/2. \end{cases}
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

The first possibility implies $$i=j$$ because $$1\leq i,j\leq m<p$$.
The second would imply $$p\mid(i+j)$$, which is impossible because
$$2\leq i+j\leq2m=p-1$$.

Therefore,

$$
\prod_{k=1}^{m}s_k=m!.
$$

For each of the nu residues greater than p/2, replacing r_k by p - r_k
introduces a factor of -1 modulo p. Hence

$$
\prod_{k=1}^{m}r_k \equiv(-1)^\nu m!\pmod p.
$$

On the other hand,

$$
\prod_{k=1}^{m}r_k \equiv a^m m!\pmod p.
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
\boxed{ \left(\frac{p}{q}\right) \left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2}\frac{q-1}{2}}. }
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
\sum_{k=1}^{m}r_k \equiv \sum_{k=1}^{m}s_k+\nu.
$$

But

$$
\sum_{k=1}^{m}s_k = \sum_{k=1}^{m}k.
$$

Summing the equations qk = pQ_k + r_k gives

$$
q\sum_{k=1}^{m}k = p\sum_{k=1}^{m}Q_k+ \sum_{k=1}^{m}r_k.
$$

Both p and q are odd. Reducing modulo 2 therefore yields

$$
\sum_{k=1}^{m}k \equiv \sum_{k=1}^{m}Q_k+ \sum_{k=1}^{m}k+\nu \pmod2.
$$

Consequently,

$$
\nu\equiv \sum_{k=1}^{m}Q_k \pmod2.
$$

Since

$$
Q_k=\left\lfloor\frac{qk}{p}\right\rfloor,
$$

Gauss's lemma gives

$$
\boxed{ \left(\frac{q}{p}\right) = (-1)^{ \sum_{k=1}^{(p-1)/2} \left\lfloor qk/p\right\rfloor }. }
$$

### 9.2 The lattice-point identity

For distinct odd primes p and q,

$$
\begin{aligned} &\sum_{k=1}^{(p-1)/2} \left\lfloor\frac{qk}{p}\right\rfloor\\ &\quad+ \sum_{\ell=1}^{(q-1)/2} \left\lfloor\frac{p\ell}{q}\right\rfloor = \frac{p-1}{2}\frac{q-1}{2}. \end{aligned}
$$

To understand this identity, consider the integer lattice points in
the rectangle

$$
1\leq k\leq\frac{p-1}{2}, \qquad 1\leq\ell\leq\frac{q-1}{2}.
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
\left(\frac{q}{p}\right) \left(\frac{p}{q}\right) = (-1)^{ \frac{p-1}{2}\frac{q-1}{2} }.
$$

This proves quadratic reciprocity.

## 10. The Jacobi symbol

Let n be a positive odd integer with prime factorisation

$$
n=\prod_{i=1}^{r}p_i^{e_i}.
$$

The Jacobi symbol is defined by

$$
\boxed{ \left(\frac{a}{n}\right) = \prod_{i=1}^{r} \left(\frac{a}{p_i}\right)^{e_i}. }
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
\left(\frac{m}{n}\right) \left(\frac{n}{m}\right) = (-1)^{\frac{m-1}{2}\frac{n-1}{2}}.
$$

The supplementary law for 2 becomes

$$
\left(\frac{2}{n}\right) = (-1)^{(n^2-1)/8}.
$$

### 10.1 A crucial limitation

For composite n,

$$
\left(\frac{a}{n}\right)=1
$$

does not necessarily imply that a is a square modulo n.

For example,

$$
\left(\frac{2}{15}\right) = \left(\frac{2}{3}\right) \left(\frac{2}{5}\right) =(-1)(-1)=1.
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
number if and only if n is squarefree and, for every prime p dividing n,
p-1 divides n-1.

### 11.1 Proof of Korselt's criterion

We prove both directions of the criterion.

#### Necessity

Suppose that $$n$$ is a Carmichael number. Thus $$n$$ is
composite and

$$
a^{n-1}\equiv1\pmod n
$$

for every integer $$a$$ relatively prime to $$n$$.

We first prove that $$n$$ is squarefree.

Suppose, to the contrary, that $$p^e\parallel n$$ for some
prime $$p$$ and exponent $$e=v_p(n)\geq2$$. Choose an integer
$$a$$ satisfying

$$
a\equiv1+p^{e-1}\pmod{p^e}
$$

and

$$
a\equiv1\pmod{q^f}
$$

for every other prime power $$q^f$$ exactly dividing $$n$$.
The Chinese remainder theorem guarantees such an integer.
It is relatively prime to $$n$$.

Put $$k=n-1$$. Since $$p\mid n$$, we have $$p\nmid k$$.
By the binomial theorem,

$$
(1+p^{e-1})^k \equiv1+kp^{e-1}\pmod{p^e}.
$$

Indeed, every term of degree at least two is divisible by
$$p^{2e-2}$$, and $$2e-2\geq e$$.

Since $$p\nmid k$$, the term $$kp^{e-1}$$ is not divisible by
$$p^e$$. Consequently,

$$
a^{n-1}\not\equiv1\pmod{p^e},
$$

contradicting the Carmichael property. Hence $$n$$ is squarefree.

Now let $$p$$ be any prime divisor of $$n$$. We show that

$$
p-1\mid n-1.
$$

Let $$x$$ be any non-zero residue modulo $$p$$. By the Chinese
remainder theorem, there exists an integer $$a$$ such that

$$
a\equiv x\pmod p
$$

and

$$
a\equiv1\pmod q
$$

for every other prime divisor $$q$$ of $$n$$.

Since $$n$$ is squarefree, these congruences cover all prime
divisors of $$n$$. In particular, $$a$$ is relatively prime to
$$n$$. The Carmichael property therefore gives

$$
x^{n-1}\equiv a^{n-1}\equiv1\pmod p.
$$

This holds for every non-zero residue $$x$$ modulo $$p$$.

The multiplicative group of non-zero residues modulo a prime
$$p$$ is cyclic of order $$p-1$$. It therefore contains an
element of order $$p-1$$. Applying the preceding congruence to
such a generator shows that

$$
p-1\mid n-1.
$$

This proves the necessity of both conditions.

#### Sufficiency

Conversely, suppose that $$n$$ is composite and squarefree, and
that

$$
p-1\mid n-1
$$

for every prime divisor $$p$$ of $$n$$.

Let $$a$$ be any integer relatively prime to $$n$$. For each
prime divisor $$p$$ of $$n$$, Fermat's little theorem gives

$$
a^{p-1}\equiv1\pmod p.
$$

Since $$p-1\mid n-1$$, there is a positive integer $$k_p$$
such that

$$
n-1=k_p(p-1).
$$

It follows that

$$
a^{n-1} = \left(a^{p-1}\right)^{k_p} \equiv1\pmod p.
$$

Thus

$$
a^{n-1}\equiv1\pmod p
$$

for every prime divisor $$p$$ of $$n$$.

Because $$n$$ is squarefree, its prime divisors are pairwise
coprime and their product is $$n$$. The Chinese remainder
theorem now implies

$$
a^{n-1}\equiv1\pmod n.
$$

Since this holds for every integer $$a$$ relatively prime to
$$n$$, the number $$n$$ is a Carmichael number.

We have proved both directions, completing the proof of
Korselt's criterion. $$\square$$

### 11.2 The example 561

We have

$$
561=3\cdot11\cdot17.
$$

It is squarefree, and

$$
2\mid560,\qquad 10\mid560,\qquad 16\mid560.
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
a^{(n-1)/2} \not\equiv \left(\frac{a}{n}\right) \pmod n,
$$

then n is definitely composite.

A base satisfying the equality is called an Euler–Jacobi liar.

### 12.1 Why primes always pass

If n is prime, Euler's criterion gives

$$
a^{(n-1)/2} \equiv \left(\frac{a}{n}\right) \pmod n.
$$

Thus every prime passes for every admissible base.

### 12.2 The error bound

For every odd composite n, at most half of the invertible residue
classes modulo n are Euler–Jacobi liars.

Consequently, with r independent uniformly chosen admissible bases,

$$
\boxed{ \Pr(\text{false acceptance})\leq2^{-r}. }
$$

### 12.3 Group-theoretic proof of the bound

Let

$$
U(n)=(\mathbb Z/n\mathbb Z)^\times
$$

and define

$$
m=\frac{n-1}{2}, \qquad \chi(a)=\left(\frac{a}{n}\right).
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
b^m \equiv 1+mp^{e-1} \pmod{p^e}.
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
n-1=2^s d, \qquad d\text{ odd}.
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

We now prove the fundamental one-quarter bound for the Miller–Rabin
test. The proof follows Keith Conrad's treatment of the Monier–Rabin
theorem.

**Theorem.** Let $$n>1$$ be an odd composite integer. The proportion
of integers in

$$
\lbrace2,\ldots,n-2\rbrace
$$

that are strong liars for $$n$$ is strictly less than

$$
\frac14.
$$

Equivalently, more than three quarters of the admissible bases are
Miller–Rabin witnesses.

Write

$$
n-1=2^e k,
$$

where $$e\geq 1$$ and $$k$$ is odd. A base $$a$$ is a strong liar
precisely when

$$
a^k\equiv 1\pmod n
$$

or

$$
a^{2^i k}\equiv -1\pmod n
$$

for some $$i\in\lbrace0,\ldots,e-1\rbrace$$.

We first count strong liars among all integers from $$1$$ to
$$n-1$$. Let $$G$$ denote the number of such liars. Since neither
$$1$$ nor $$n-1$$ is a witness, the number of witnesses is unchanged
when we restrict the range to $$2,\ldots,n-2$$.

#### Case 1: A prime power

Suppose

$$
n=p^\alpha,
$$

where $$p$$ is an odd prime and $$\alpha\geq 2$$.

A strong liar must be invertible modulo $$p^\alpha$$. Its
multiplicative order therefore divides both $$p^\alpha-1$$ and

$$
\varphi(p^\alpha)=p^{\alpha-1}(p-1).
$$

Since $$p$$ does not divide $$p^\alpha-1$$,

$$
\gcd\bigl(p^\alpha-1,\varphi(p^\alpha)\bigr)=p-1.
$$

Hence the order divides $$p-1$$, and therefore

$$
a^{p-1}\equiv 1\pmod {p^\alpha}.
$$

Conversely, suppose that

$$
a^{p-1}\equiv 1\pmod {p^\alpha}.
$$

Since $$p-1$$ divides $$p^\alpha-1=2^e k$$, we have

$$
a^{2^e k}\equiv 1\pmod {p^\alpha}.
$$

Consider the Miller–Rabin power sequence

$$
a^k,\ a^{2k},\ldots,a^{2^e k} \pmod {p^\alpha}.
$$

Let $$j$$ be the smallest index for which

$$
a^{2^j k}\equiv 1\pmod {p^\alpha}.
$$

If $$j=0$$, the base passes immediately. If $$j>0$$, the
preceding term is a square root of $$1$$ modulo $$p^\alpha$$,
but is not congruent to $$1$$. For an odd prime power, the only
square roots of $$1$$ are $$1$$ and $$-1$$. Indeed, if
$$x^2\equiv1\pmod {p^\alpha}$$, then $$p^\alpha$$ divides
$$(x-1)(x+1)$$. Since the greatest common divisor of these two
factors divides $$2$$ and $$p$$ is odd, the full power
$$p^\alpha$$ must divide one of the factors. Thus
$$x\equiv1$$ or $$x\equiv-1\pmod {p^\alpha}$$. Consequently,

$$
a^{2^{j-1}k}\equiv -1\pmod {p^\alpha},
$$

and the base passes the Miller–Rabin test.

The strong liars are therefore exactly the solutions of

$$
a^{p-1}\equiv 1\pmod {p^\alpha}.
$$

There are exactly $$p-1$$ such solutions.

To see this, first take $$\alpha=1$$. Fermat's little theorem shows
that every non-zero residue modulo $$p$$ is a solution, giving
exactly $$p-1$$ solutions.

Now suppose the result holds for exponent $$\alpha$$. Every solution modulo $$p^\alpha$$ has exactly $$p$$ possible lifts modulo $$p^{\alpha+1}$$, of the form

$$
a'=a+cp^\alpha,
$$

where $$c$$ is determined modulo $$p$$.

Choose an integer representative $$a$$ of the solution
modulo $$p^\alpha$$, and write

$$
a^{p-1}=1+p^\alpha M.
$$

By the binomial theorem,

$$
(a+cp^\alpha)^{p-1} = a^{p-1}+(p-1)a^{p-2}cp^\alpha + \sum_{j=2}^{p-1} \binom{p-1}{j}a^{p-1-j}c^jp^{j\alpha}.
$$

Every term in the sum is divisible by $$p^{2\alpha}$$, and
$$2\alpha\geq\alpha+1$$. Hence

$$
(a+cp^\alpha)^{p-1} \equiv a^{p-1}+(p-1)a^{p-2}cp^\alpha \pmod {p^{\alpha+1}}.
$$

Thus the lift is a solution precisely when

$$
M+(p-1)a^{p-2}c\equiv 0\pmod p.
$$

Since $$a$$ is not divisible by $$p$$, the coefficient of $$c$$ is
invertible modulo $$p$$. There is therefore exactly one possible
value of $$c$$ modulo $$p$$.

Each solution has a unique lift, so induction gives exactly
$$p-1$$ solutions modulo $$p^\alpha$$.

Consequently, the proportion of strong liars in the full interval
$$1,\ldots,n-1$$ is

$$
\frac{p-1}{p^\alpha-1} = \frac{1}{1+p+\cdots+p^{\alpha-1}} \leq \frac{1}{p+1} \leq \frac14.
$$

Equality can occur only when

$$
p=3,\qquad \alpha=2,\qquad n=9.
$$

#### Case 2: At least two distinct prime factors

Suppose that $$n$$ is not a prime power.

Choose the largest integer

$$
i_0\in\lbrace0,\ldots,e-1\rbrace
$$

for which there exists an integer $$a_0$$ satisfying

$$
a_0^{2^{i_0}k}\equiv -1\pmod n.
$$

Such an integer exists because $$i_0=0$$ is possible by taking
$$a_0=-1$$.

Define

$$
G_n= \bigl\lbrace a\in\lbrace1,\ldots,n-1\rbrace: a^{2^{i_0}k}\equiv \pm1\pmod n \bigr\rbrace.
$$

To see that this is a subgroup, consider the homomorphism
$$
U(n)\longrightarrow U(n),\qquad a\longmapsto a^{2^{i_0}k}.
$$
The set $$\lbrace1,-1\rbrace$$ is a subgroup of $$U(n)$$, and
$$G_n$$ is its inverse image under this homomorphism. Thus
$$G_n$$ is a subgroup of $$U(n)$$. It contains every strong liar:

- If $$a^k\equiv 1\pmod n$$, then
  $$a^{2^{i_0}k}\equiv 1\pmod n$$.
- If $$a^{2^i k}\equiv -1\pmod n$$ for some admissible $$i$$,
  maximality of $$i_0$$ implies $$i\leq i_0$$. Repeated squaring
  then gives either $$-1$$ or $$1$$ at the index $$i_0$$.

Thus every strong liar belongs to $$G_n$$.

We next show that $$G_n$$ is a proper subgroup. Choose a prime
power dividing $$n$$ and write

$$
n=p^\alpha n',
$$

where

$$
\gcd(p,n')=1,\qquad p^\alpha>1,\qquad n'>1.
$$

By the Chinese remainder theorem, choose an integer $$b$$ satisfying

$$
b\equiv a_0\pmod {p^\alpha}, \qquad b\equiv 1\pmod {n'}.
$$

Since $$a_0$$ is invertible modulo $$n$$, so is $$b$$. Moreover,

$$
b^{2^{i_0}k}\equiv -1\pmod {p^\alpha}
$$

and

$$
b^{2^{i_0}k}\equiv 1\pmod {n'}.
$$

Since both moduli are greater than one, these congruences show that
the power is congruent to neither $$1$$ nor $$-1$$ modulo $$n$$.
Hence

$$
b\notin G_n.
$$

Therefore $$G_n$$ is a proper subgroup of the invertible residue
classes modulo $$n$$.

We now distinguish two possibilities.

#### Case 2a: $$n$$ is not a Carmichael number

Define

$$
F_n= \bigl\lbrace a\in\lbrace1,\ldots,n-1\rbrace: a^{n-1}\equiv 1\pmod n \bigr\rbrace.
$$

The set $$F_n$$ is a subgroup of the invertible residue classes.
Since every element of $$G_n$$ has its
$$2^{i_0}k$$-th power equal to $$\pm1$$, squaring gives

$$
a^{2^{i_0+1}k}\equiv 1\pmod n.
$$

The exponent $$2^{i_0+1}k$$ divides $$n-1$$, so

$$
G_n\subseteq F_n.
$$

We therefore have subgroup inclusions

$$
U(n)\supseteq F_n\supseteq G_n,
$$

where $$U(n)$$ denotes the group of invertible residue classes
modulo $$n$$.

Both inclusions are strict.

The first is strict because $$n$$ is not a Carmichael number:
by definition, at least one invertible residue class fails
Fermat's congruence.

The second is strict because the element $$b$$ constructed above
belongs to $$F_n$$: its relevant power is $$-1$$ modulo
$$p^\alpha$$ and $$1$$ modulo $$n'$$, so its square is
congruent to $$1$$ modulo both factors. However, $$b$$ does not
belong to $$G_n$$.

A proper subgroup has index at least two. Consequently,

$$
\frac{\varphi(n)}{|F_n|}\geq 2
$$

and

$$
\frac{|F_n|}{|G_n|}\geq 2.
$$

Multiplying gives

$$
\frac{\varphi(n)}{|G_n|}\geq 4.
$$

#### Case 2b: $$n$$ is a Carmichael number

By Korselt's criterion, a Carmichael number is squarefree.
It cannot have exactly two distinct prime factors. Indeed, if
$$n=pq$$ with distinct primes $$p,q$$, Korselt's criterion
would give
$$
p-1\mid pq-1,\qquad q-1\mid pq-1.
$$
Reducing the first divisibility relation modulo $$p-1$$ gives
$$p-1\mid q-1$$. The second gives $$q-1\mid p-1$$.
Hence $$p-1=q-1$$, contradicting $$p\ne q$$.
Therefore a Carmichael number has at least three distinct prime
factors. Write

$$
n=p_1^{\alpha_1}\cdots p_r^{\alpha_r}, \qquad r\geq 3,
$$

where the primes are distinct.

Define

$$
H_n= \bigl\lbrace a\in U(n): a^{2^{i_0}k}\equiv \pm1 \pmod {p_\ell^{\alpha_\ell}} \text{ for every }\ell \bigr\rbrace.
$$

The map
$$
U(n)\longrightarrow U(n),\qquad a\longmapsto a^{2^{i_0}k}
$$
is a homomorphism. The set of elements whose image has each
prime-power component equal to either $$1$$ or $$-1$$ is the
inverse image of the subgroup $$\lbrace\pm1\rbrace^r$$. Thus
$$H_n$$ is a subgroup of $$U(n)$$. Moreover,
$$
U(n)\supseteq H_n\supseteq G_n.
$$

Consider the homomorphism

$$
f:H_n\longrightarrow \lbrace\pm1\rbrace^r
$$

defined by

$$
f(a)= \left( a^{2^{i_0}k}\bmod p_1^{\alpha_1}, \ldots, a^{2^{i_0}k}\bmod p_r^{\alpha_r} \right).
$$

We claim that this homomorphism is surjective.

By symmetry, it suffices to obtain the sign vector

$$
(-1,1,\ldots,1).
$$

The Chinese remainder theorem gives an integer $$b$$ satisfying

$$
b\equiv a_0\pmod {p_1^{\alpha_1}}
$$

and

$$
b\equiv 1\pmod {p_\ell^{\alpha_\ell}} \qquad (\ell\geq 2).
$$

Since

$$
a_0^{2^{i_0}k}\equiv -1\pmod n,
$$

we obtain

$$
b^{2^{i_0}k}\equiv -1 \pmod {p_1^{\alpha_1}}
$$

and

$$
b^{2^{i_0}k}\equiv 1 \pmod {p_\ell^{\alpha_\ell}} \qquad (\ell\geq 2).
$$

Thus the required sign vector belongs to the image. The sign
vectors with a single negative component generate
$$\lbrace\pm1\rbrace^r$$, proving surjectivity.

It follows that

$$
|f(H_n)|=2^r.
$$

On the other hand, every element of $$G_n$$ has the same sign
modulo every prime-power component. Hence

$$
f(G_n)= \lbrace(1,\ldots,1),(-1,\ldots,-1)\rbrace,
$$

which has order two.

Let
$$
D=\lbrace(1,\ldots,1),(-1,\ldots,-1)\rbrace \subseteq\lbrace\pm1\rbrace^r.
$$
By the Chinese remainder theorem, an element of $$H_n$$ has
its $$2^{i_0}k$$-th power congruent to $$1$$ modulo every
prime-power factor of $$n$$ if and only if that power is
congruent to $$1$$ modulo $$n$$. The same statement holds
with $$-1$$ in place of $$1$$. Consequently,
$$
G_n=f^{-1}(D).
$$
In particular, the restriction of $$f$$ to $$G_n$$ has image
exactly $$D$$ and kernel equal to the kernel of $$f$$.
Applying the homomorphism theorem to these two restrictions
gives
$$
|G_n|=|\ker f|\,|D|=2|\ker f|
$$
and
$$
|H_n|=|\ker f|\,|f(H_n)| =2^r|\ker f|.
$$
Therefore
$$
\frac{|H_n|}{|G_n|} = \frac{2^r}{2} = 2^{r-1} \geq 4.
$$

Since $$H_n\subseteq U(n)$$, we conclude that

$$
\frac{\varphi(n)}{|G_n|}\geq 4.
$$

#### Completing the counting argument

In both cases where $$n$$ has at least two distinct prime factors,
we have proved

$$
\frac{\varphi(n)}{|G_n|}\geq 4.
$$

Since $$n$$ is composite,

$$
\varphi(n)<n-1.
$$

All strong liars belong to $$G_n$$. Therefore

$$
\frac{\left|\lbrace a\in\lbrace1,\ldots,n-1\rbrace: a\text{ is a strong liar}\rbrace\right|}{n-1} \leq \frac{|G_n|}{n-1} < \frac{|G_n|}{\varphi(n)} \leq \frac14.
$$

Together with the prime-power case, this proves that the proportion
of strong liars in the full interval is at most one quarter.

Finally, let $$W$$ be the number of Miller–Rabin witnesses in
$$1,\ldots,n-1$$. We have

$$
\frac{W}{n-1}\geq\frac34.
$$

The integers $$1$$ and $$n-1$$ are always nonwitnesses, so all
witnesses lie in $$2,\ldots,n-2$$. The number of witnesses in this
smaller interval is therefore still $$W$$. Hence

$$
\frac{W}{n-3} > \frac{W}{n-1} \geq \frac34.
$$

Thus the proportion of strong liars among the admissible bases is
strictly less than one quarter, as claimed.

**Corollary (probabilistic error bound).** If each round independently
chooses a uniformly random base from $$2,\ldots,n-2$$, then for an
odd composite integer the probability that all $$r$$ rounds accept
is bounded by

$$
\boxed{ \Pr(\text{false acceptance})<4^{-r}. }
$$

The weaker bound $$4^{-r}$$ is conventionally quoted.

**Proof status:** The one-quarter theorem is now proved in full.
The argument covers prime powers, non-Carmichael composites and
Carmichael numbers. The exceptional equality in the full interval
occurs at $$n=9$$, but the admissible interval contains no strong
liars in that case, so the theorem for the actual test remains
strict.

**Reference:** Keith Conrad, *The Miller–Rabin Test*, Section 5,
Theorem 2.9 and its proof. The proof is based on the Monier–Rabin
bound.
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
\begin{cases} 1,&j=0,\\ 2^{j-1},&1\leq j\leq t \end{cases}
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
\boxed{ U(n)\cong\prod_{i=1}^{t}U(p_i^{e_i}). }
$$

A congruence modulo $$n$$ therefore holds exactly when it holds in every prime-power component.

For Miller–Rabin, this means that the local power sequences must satisfy the acceptance condition simultaneously.

This is the key structural difference between prime and composite moduli.

### 14.1.1 The generalised Chinese remainder theorem

The Chinese remainder theorem also applies when the moduli are not
pairwise coprime. The resulting compatibility condition is expressed
using greatest common divisors.

**Theorem (two congruences).** Let $$m,n$$ be positive integers and
let $$a,b$$ be integers. The system

$$
x\equiv a\pmod m,\qquad x\equiv b\pmod n
$$

has a solution if and only if

$$
\boxed{a\equiv b\pmod{\gcd(m,n)}.}
$$

When a solution exists, it is unique modulo

$$
\mathrm{lcm}(m,n).
$$

**Proof.** Put

$$
g=\gcd(m,n).
$$

Suppose first that a solution $$x$$ exists. Then there are integers
$$u,v$$ such that

$$
x=a+um=b+vn.
$$

Consequently,

$$
a-b=vn-um.
$$

Since $$g$$ divides both $$m$$ and $$n$$, it follows that

$$
g\mid(a-b).
$$

Thus the compatibility condition is necessary.

Conversely, suppose that

$$
g\mid(b-a).
$$

By Bézout's identity, there exist integers $$s,t$$ such that

$$
sm+tn=g.
$$

Write

$$
m'=m/g,\qquad n'=n/g,\qquad d=(b-a)/g.
$$

Dividing Bézout's identity by $$g$$ gives

$$
sm'+tn'=1.
$$

In particular,

$$
sm'\equiv1\pmod{n'}.
$$

We seek a solution of the form

$$
x=a+mk.
$$

The second congruence requires

$$
mk\equiv b-a\pmod n.
$$

After division by $$g$$, this becomes

$$
m'k\equiv d\pmod{n'}.
$$

The integer $$s$$ is an inverse of $$m'$$ modulo $$n'$$, so we may
choose

$$
k\equiv ds\pmod{n'}.
$$

This constructs a solution. If $$n'=1$$, the congruence modulo
$$n'$$ imposes no restriction and we may take $$k=0$$.

The difference between any two solutions is divisible by both
$$m$$ and $$n$$, and hence by their least common multiple. Conversely,
adding any multiple of $$\mathrm{lcm}(m,n)$$ to a solution
preserves both congruences. Therefore the solution is unique modulo

$$
\mathrm{lcm}(m,n)=mn'.
$$

This proves the theorem.

**Theorem (finitely many congruences).** Let
$$n_1,\ldots,n_r$$ be positive integers and let
$$a_1,\ldots,a_r$$ be integers. The system

$$
x\equiv a_i\pmod{n_i}, \qquad 1\leq i\leq r,
$$

has a solution if and only if every pair satisfies

$$
\boxed{ a_i\equiv a_j\pmod{\gcd(n_i,n_j)} }
$$

for all $$i,j$$. When a solution exists, it is unique modulo

$$
\boxed{ N=\mathrm{lcm}(n_1,\ldots,n_r). }
$$

**Proof.** Necessity follows immediately from the two-congruence
theorem.

For sufficiency, we use induction on the number of congruences.
The assertion is immediate for one congruence, and the two-congruence
theorem establishes the case of two.

Suppose that the first $$r-1$$ congruences have been combined into

$$
x\equiv A\pmod M,
$$

where

$$
M=\mathrm{lcm}(n_1,\ldots,n_{r-1}).
$$

We must show that this combined congruence is compatible with

$$
x\equiv a_r\pmod{n_r}.
$$

For every $$i<r$$, the combined congruence implies
This identity can be verified using prime valuations. For any prime
$$p$$, write

$$
v_i=v_p(n_i),\qquad v=v_p(n_r).
$$

Then

$$
\begin{aligned} v_p\left(\gcd(\mathrm{lcm}(n_1,\ldots,n_{r-1}),n_r)\right) &=\min\left(\max_{i\lt r}v_i,v\right)\\ &=\max_{i\lt r}\min(v_i,v)\\ &=v_p\left(\mathrm{lcm}_{i\lt r}\gcd(n_i,n_r)\right). \end{aligned}
$$

Since the prime valuations agree for every prime, the two positive
integers are equal.
$$
A\equiv a_i\pmod{n_i}.
$$

By the pairwise compatibility assumption,

$$
a_i\equiv a_r\pmod{\gcd(n_i,n_r)}.
$$

It follows that

$$
A\equiv a_r\pmod{\gcd(n_i,n_r)}
$$

for every $$i<r$$.

The identity

$$
\gcd\left(\mathrm{lcm}(n_1,\ldots,n_{r-1}),n_r\right) = \mathrm{lcm}_{1\leq i<r}\gcd(n_i,n_r)
$$

then gives

$$
A\equiv a_r\pmod{\gcd(M,n_r)}.
$$

The two-congruence theorem therefore allows us to combine the
accumulated congruence with the final one. The new combined modulus
is

$$
\mathrm{lcm}(M,n_r)=N.
$$

This completes the induction. Uniqueness modulo $$N$$ follows
because the difference between any two solutions must be divisible
by every $$n_i$$, and hence by their least common multiple.

**Computational construction.** The proof gives an iterative
algorithm. Suppose the current solution is

$$
x\equiv A\pmod M
$$

and the next congruence is

$$
x\equiv b\pmod n.
$$

Compute Bézout coefficients

$$
sM+tn=g,\qquad g=\gcd(M,n).
$$

If

$$
g\nmid(b-A),
$$

the system is inconsistent. Otherwise, put

$$
n'=n/g,\qquad d=(b-A)/g.
$$

The update is

$$
k\equiv ds\pmod{n'}
$$

and

$$
\boxed{ A_{\mathrm{new}}=(A+Mk)\bmod(Mn'). }
$$

The new modulus is

$$
M_{\mathrm{new}}=Mn'=\mathrm{lcm}(M,n).
$$

Thus each iteration preserves the accumulated congruences while
normalising the solution to the range

$$
0\leq A_{\mathrm{new}}<M_{\mathrm{new}}.
$$

**Connection to the Python implementation.** The function
`chinese_remainder_theorem(remainders, moduli)` implements this
construction using the library's `extended_gcd` function. It accepts
positive moduli that need not be pairwise coprime, normalises negative
remainders, and returns the pair

$$
(\text{solution},\text{combined modulus}).
$$

An inconsistent system raises `ValueError`. The implementation
therefore covers both the classical CRT and its generalised form.

### 14.2 Why the multiplicative group of a finite field is cyclic

We prove a more general result.

**Theorem.** Every finite subgroup of the multiplicative group of a field is cyclic.

**Proof.** Let $$G$$ be a finite subgroup of the multiplicative group of a field. For each $$a\in G$$, let $$\mathrm{ord}(a)$$ denote its multiplicative order.

Define

$$
m=\mathrm{lcm}\lbrace\mathrm{ord}(a):a\in G\rbrace.
$$

We first show that there exists an element of $$G$$ of order exactly $$m$$.

Write the prime factorisation of $$m$$ as

$$
m=q_1^{r_1}\cdots q_s^{r_s}.
$$

For each prime power $$q_i^{r_i}$$, the definition of the least common multiple guarantees that there is an element $$a_i\in G$$ whose order is divisible by $$q_i^{r_i}$$.

Write

$$
\mathrm{ord}(a_i)=q_i^{r_i}c_i,
$$

where $$q_i$$ does not divide $$c_i$$. Set

$$
b_i=a_i^{c_i}.
$$

The order of a power of an element gives

$$
\mathrm{ord}(b_i) = \frac{\mathrm{ord}(a_i)} {\gcd(\mathrm{ord}(a_i),c_i)} = q_i^{r_i}.
$$

Since the group is abelian, the product

$$
b=b_1\cdots b_s
$$

has order equal to the product of the pairwise coprime orders of its factors. Thus

$$
\mathrm{ord}(b) = q_1^{r_1}\cdots q_s^{r_s} = m.
$$

Now every element $$a\in G$$ satisfies

$$
a^m=1,
$$

because its order divides $$m$$. Hence every element of $$G$$ is a root of the polynomial

$$
X^m-1.
$$

A non-zero polynomial of degree $$m$$ over a field has at most $$m$$ roots. Consequently,

$$
|G|\leq m.
$$

On the other hand, Lagrange's theorem implies that every element order divides $$|G|$$. Therefore their least common multiple also divides $$|G|$$:

$$
m\mid |G|.
$$

In particular,

$$
m\leq |G|.
$$

Combining the two inequalities gives

$$
|G|=m.
$$

We have already constructed an element of order $$m$$. Its cyclic subgroup therefore has $$m=|G|$$ elements and must equal $$G$$. Thus $$G$$ is cyclic. $$\square$$

**Application to finite fields.** The non-zero elements of the finite field $$\mathbb F_p$$ form a finite subgroup of its multiplicative group. The theorem therefore gives

$$
U(p)=\mathbb F_p^\times \cong C_{p-1}.
$$

In particular, there exists a primitive root modulo every prime $$p$$.

### 14.3 Multiplicative order

Let $$n\geq 2$$ and let $$a$$ be an integer satisfying
$$\gcd(a,n)=1$$.

The **multiplicative order** of $$a$$ modulo $$n$$ is the smallest
positive integer $$k$$ such that

$$
a^k\equiv 1\pmod n.
$$

It is denoted by

$$
\mathrm{ord}_n(a).
$$

The order exists because Euler's theorem guarantees that

$$
a^{\varphi(n)}\equiv 1\pmod n.
$$

Consequently,

$$
1\leq \mathrm{ord}_n(a)\leq\varphi(n).
$$

**Theorem.** The multiplicative order of an invertible residue class
divides the order of the group:

$$
\mathrm{ord}_n(a)\mid\varphi(n).
$$

**Proof.** The invertible residue classes modulo $$n$$ form a finite
group $$U(n)$$ of order $$\varphi(n)$$. The cyclic subgroup generated
by the residue class of $$a$$ has exactly
$$\mathrm{ord}_n(a)$$ elements. By Lagrange's theorem, the order
of this subgroup divides the order of the whole group. Hence

$$
\mathrm{ord}_n(a)\mid\varphi(n).
$$

$$\square$$

Since the Carmichael function is the exponent of the finite group
$$U(n)$$, it gives a potentially sharper upper bound:

$$
\mathrm{ord}_n(a)\mid\lambda(n).
$$

In particular, the multiplicative order can be calculated by starting
with $$\lambda(n)$$ and repeatedly removing prime factors while
preserving the congruence to one.

**Order-reduction algorithm.** Let

$$
m=\lambda(n).
$$

For each prime divisor $$q$$ of $$m$$, repeatedly replace $$m$$ by
$$m/q$$ whenever

$$
a^{m/q}\equiv 1\pmod n.
$$

When no further reduction is possible, the resulting value is exactly
$$\mathrm{ord}_n(a)$$.

**Proof of correctness.** Let the true order be

$$
d=\mathrm{ord}_n(a).
$$

Initially, $$d\mid m$$ because $$d\mid\lambda(n)$$. Suppose the current
value satisfies $$d\mid m$$.

If

$$
a^{m/q}\equiv 1\pmod n,
$$

then the definition of the order implies

$$
d\mid m/q.
$$

Thus the invariant $$d\mid m$$ is preserved by every successful
reduction.

At termination, suppose that $$d<m$$. Then $$m/d>1$$, so some prime
$$q$$ divides $$m/d$$. It follows that $$d\mid m/q$$, which implies

$$
a^{m/q}\equiv 1\pmod n.
$$

This contradicts termination. Therefore $$d=m$$, proving that the
algorithm returns the exact multiplicative order. $$\square$$

### 14.4 Primitive roots

An integer $$g$$ coprime to $$n$$ is called a **primitive root modulo
$$n$$** if its multiplicative order is equal to the order of the
entire unit group:

$$
\mathrm{ord}_n(g)=\varphi(n).
$$

Equivalently, the powers of $$g$$ generate every invertible residue
class modulo $$n$$:

$$
U(n)=\lbrace1,g,g^2,\ldots,g^{\varphi(n)-1}\rbrace.
$$

Thus a primitive root exists precisely when the multiplicative group
$$U(n)$$ is cyclic.

**Theorem (existence of primitive roots).** For an integer $$n\geq 2$$,
a primitive root modulo $$n$$ exists if and only if

$$
n=2,\quad n=4,\quad n=p^k,\quad\text{or}\quad n=2p^k,
$$

where $$p$$ is an odd prime and $$k\geq 1$$.

**Proof.**

We use the Chinese remainder theorem and the structure of unit groups
modulo prime powers.

First, for an odd prime $$p$$, the group $$U(p^k)$$ is cyclic. The
group $$U(2)$$ is trivial, and $$U(4)$$ is cyclic of order two.
Consequently, each of the following groups is cyclic:

- $$U(2)$$;
- $$U(4)$$;
- $$U(p^k)$$ for odd prime $$p$$;
- $$U(2p^k)$$, since the Chinese remainder theorem gives
  $$U(2p^k)\cong U(2)\times U(p^k)\cong U(p^k)$$.

This proves existence for all the stated moduli.

We now prove necessity. Write the prime factorisation of $$n$$ as

$$
n=2^t\prod_{i=1}^{r}p_i^{e_i},
$$

where the $$p_i$$ are distinct odd primes.

If $$t\geq 3$$, then $$U(2^t)$$ is not cyclic. Indeed, the
congruence

$$
x^2\equiv 1\pmod{2^t}
$$

has at least four distinct solutions:

$$
x\equiv 1,\quad -1,\quad 1+2^{t-1},\quad -1+2^{t-1} \pmod{2^t}.
$$

All four are distinct when $$t\geq 3$$, and each has square
congruent to one modulo $$2^t$$. However, a cyclic group of even
order has exactly two elements whose square is the identity.
Therefore $$U(2^t)$$ cannot be cyclic.

If $$r\geq 2$$, the Chinese remainder theorem expresses $$U(n)$$
as a direct product containing the factors
$$U(p_i^{e_i})$$. Each such factor is cyclic and has even order,
since

$$
\lvert U(p_i^{e_i})\rvert = p_i^{e_i-1}(p_i-1).
$$

Choose two distinct odd prime factors. Their corresponding cyclic
groups have even orders, say $$A$$ and $$B$$. Their direct product
has exponent $$\mathrm{lcm}(A,B)$$, which is strictly smaller
than its order $$AB$$ because $$\gcd(A,B)\geq 2$$. Hence this
product is not cyclic. Under the Chinese remainder decomposition,
the product embeds into $$U(n)$$ by taking the identity element
in every other factor. It is therefore a subgroup of $$U(n)$$.
Since every subgroup of a cyclic group is cyclic, $$U(n)$$
cannot be cyclic either.

Finally, suppose that $$r=1$$ and $$t=2$$. Then

$$
U(n)\cong U(4)\times U(p_1^{e_1}).
$$

Both factors have even order, so this direct product is not cyclic.

The only remaining possibilities are $$n=2$$, $$n=4$$,
$$n=p^k$$, and $$n=2p^k$$. This proves the theorem. $$\square$$

### 14.5 The number of primitive roots

**Theorem.** If primitive roots modulo $$n$$ exist, then the number
of distinct primitive roots modulo $$n$$ is

$$
\boxed{\varphi(\varphi(n))}.
$$

**Proof.** Suppose that $$g$$ is a primitive root modulo $$n$$,
and write $$m=\varphi(n)$$. Every element of $$U(n)$$ can then be
written uniquely as

$$
g^j,\qquad 0\leq j<m.
$$

The order of a power of an element gives

$$
\mathrm{ord}_n(g^j) = \frac{m}{\gcd(j,m)}.
$$

Thus $$g^j$$ is a primitive root if and only if

$$
\gcd(j,m)=1.
$$

If $$m>1$$, the residue classes modulo $$m$$ that are relatively
prime to $$m$$ are represented uniquely by the integers
$$1\leq j\leq m$$. The endpoint $$j=m$$ is not relatively prime
to $$m$$, so this interval gives exactly the same representatives
as the usual interval $$1\leq j<m$$. By the definition of Euler's
totient function, their number is

$$
\varphi(m)=\varphi(\varphi(n)).
$$

If $$m=1$$, then $$n=2$$ and the unit group consists only of the
identity element. It has exactly one primitive root, namely $$1$$,
and this agrees with $$\varphi(1)=1$$.

Hence the number of primitive roots is exactly
$$\varphi(\varphi(n))$$. $$\square$$

This proof also gives a way to construct all primitive roots once
one primitive root is known:

$$
\boxed{ \lbrace g^j:1\leq j\leq\varphi(n),\ \gcd(j,\varphi(n))=1\rbrace. }
$$

For $$\varphi(n)>1$$, the selected exponents represent distinct
residue classes modulo $$\varphi(n)$$, and therefore give distinct
primitive roots. For $$n=2$$, the construction gives the single
root $$g^1\equiv 1\pmod 2$$.

### 14.6 Computational interpretation

The preceding results lead directly to three algorithms in the
library.

**Multiplicative order.** The function
`multiplicative_order(a, modulus)` uses $$\lambda(n)$$ as an initial
exponent and reduces it by prime factors, using modular exponentiation
to test whether a reduction is valid.

**Primitive-root test.** The function
`is_primitive_root(a, modulus)` checks whether the multiplicative
order is equal to $$\varphi(n)$$. A residue class that is not
invertible is not a primitive root.

**Enumeration of primitive roots.** The function
`primitive_roots(modulus)` first uses the existence criterion to
determine whether the unit group is cyclic. If it is, the algorithm
finds one generator and constructs all the others using the
coprime-exponent characterisation above.

For example, modulo $$7$$ we have

$$
\varphi(7)=6
$$

and the primitive roots are

$$
\lbrace3,5\rbrace.
$$

Their number is

$$
\varphi(6)=2.
$$

Modulo $$8$$ no primitive root exists, since $$8$$ is not among the
moduli in the existence theorem. Indeed,

$$
U(8)=\lbrace1,3,5,7\rbrace
$$

is not cyclic: every element has order at most two.

These results connect the abstract structure of finite groups with
the concrete algorithms used to calculate multiplicative orders and
primitive roots.

## 15. Prime-adic valuations

### 15.1 Definition and basic properties

Let $$p$$ be a prime and let $$n$$ be a non-zero integer. The
p-adic valuation of $$n$$ is

$$
v_p(n)=\max\lbrace k\geq 0:p^k\mid n\rbrace.
$$

We also define

$$
v_p(0)=+\infty.
$$

The sign of an integer does not affect its valuation. For example,

$$
72=2^3\cdot 3^2,
$$

so

$$
v_2(72)=3,\qquad v_3(72)=2.
$$

The valuation satisfies

$$
v_p(ab)=v_p(a)+v_p(b)
$$

for all integers $$a,b$$, with the usual convention for infinity.
It also satisfies

$$
v_p(a+b)\geq\min\lbrace v_p(a),v_p(b)\rbrace.
$$

If the two valuations are different, equality holds.

To see the last statement, suppose that
$$v_p(a)<v_p(b)$$. Write

$$
a=p^r u,\qquad b=p^s v,
$$

where $$p\nmid u,v$$ and $$r<s$$. Then

$$
a+b=p^r(u+p^{s-r}v).
$$

The expression in parentheses is not divisible by $$p$$.
Therefore $$v_p(a+b)=r$$.

### 15.2 Legendre's formula

For a non-negative integer $$n$$ and a prime $$p$$, the valuation
of the factorial is

$$
v_p(n!)= \sum_{j=1}^{\infty} \left\lfloor\frac{n}{p^j}\right\rfloor.
$$

Only finitely many terms are non-zero.

**Proof.** Each multiple of $$p$$ contributes at least one factor
of $$p$$ to $$n!$$. Each multiple of $$p^2$$ contributes one
additional factor. The same argument applies to higher powers.

There are exactly

$$
\left\lfloor\frac{n}{p^j}\right\rfloor
$$

multiples of $$p^j$$ among the integers from $$1$$ to $$n$$.
Summing these contributions counts every factor of $$p$$ exactly
once. This proves the formula. $$\square$$

There is also a useful digit-sum form. Write the base-$$p$$
expansion of $$n$$ as

$$
n=a_0+a_1p+\cdots+a_mp^m,
$$

where $$0\leq a_i<p$$. Define

$$
s_p(n)=a_0+a_1+\cdots+a_m.
$$

Then

$$
\boxed{v_p(n!)=\frac{n-s_p(n)}{p-1}}.
$$

**Proof.** By Legendre's formula,

$$
v_p(n!)= \sum_{j=1}^{m} \left\lfloor\frac{n}{p^j}\right\rfloor.
$$

The base-$$p$$ expansion gives

$$
\left\lfloor\frac{n}{p^j}\right\rfloor = \sum_{i=j}^{m}a_i p^{i-j}.
$$

Reversing the order of summation yields

$$
v_p(n!) = \sum_{i=1}^{m}a_i(1+p+\cdots+p^{i-1}).
$$

Using the geometric sum,

$$
v_p(n!) = \sum_{i=1}^{m}a_i\frac{p^i-1}{p-1} = \frac{n-s_p(n)}{p-1}.
$$

This proves the identity. $$\square$$

### 15.3 Valuations of binomial coefficients

For $$0\leq k\leq n$$,

$$
\binom{n}{k}=\frac{n!}{k!(n-k)!}.
$$

Taking valuations gives

$$
\boxed{ v_p\binom{n}{k} = v_p(n!)-v_p(k!)-v_p((n-k)!). }
$$

Substituting Legendre's formula gives

$$
v_p\binom{n}{k} = \sum_{j=1}^{\infty} \left( \left\lfloor\frac{n}{p^j}\right\rfloor - \left\lfloor\frac{k}{p^j}\right\rfloor - \left\lfloor\frac{n-k}{p^j}\right\rfloor \right).
$$

The digit-sum formula gives another expression:

$$
\boxed{ v_p\binom{n}{k} = \frac{s_p(k)+s_p(n-k)-s_p(n)}{p-1}. }
$$

### 15.4 Kummer's theorem

**Theorem (Kummer).** The exponent of a prime $$p$$ in
$$\binom{n}{k}$$ equals the number of carries when adding
$$k$$ and $$n-k$$ in base $$p$$.

**Proof.** Consider the base-$$p$$ addition of $$k$$ and $$n-k$$.
Let $$c_i$$ denote the carry from digit position $$i$$ to
position $$i+1$$. Set $$c_{-1}=0$$ and take all sufficiently
large carries to be zero.

Let $$x_i,y_i,z_i$$ be the digits of $$k,n-k,n$$ respectively.
At each position,

$$
x_i+y_i+c_{i-1}=z_i+pc_i.
$$

Extend the digit expansions by zeros. Since all sufficiently large
carries vanish, summing over all positions $$i\geq 0$$ gives

$$
s_p(k)+s_p(n-k)-s_p(n) = (p-1)\sum_i c_i.
$$

Each carry is either zero or one. Thus the sum on the right
counts the carries.

By the digit-sum formula,

$$
v_p\binom{n}{k} = \frac{s_p(k)+s_p(n-k)-s_p(n)}{p-1}.
$$

Consequently,

$$
v_p\binom{n}{k}=\sum_i c_i.
$$

This is exactly the number of carries. $$\square$$

### 15.5 Divisibility consequences

Kummer's theorem gives an immediate criterion:

$$
p\nmid\binom{n}{k}
$$

if and only if adding $$k$$ and $$n-k$$ in base $$p$$ produces
no carries.

More generally, the binomial coefficient is divisible by
$$p^r$$ if and only if the addition produces at least $$r$$
carries.

These results connect factorial valuations, base expansions
and divisibility properties of binomial coefficients.

The library implements these calculations through
`p_adic_valuation`, `factorial_valuation` and
`binomial_valuation`. See [Prime-adic valuations](valuation.md)
for the API documentation.

## 16. Linear Diophantine equations

A linear Diophantine equation has the form

$$
ax+by=c,
$$

where all coefficients and unknowns are integers.

For $$(a,b)\ne(0,0)$$, an integer solution exists if and only if

$$
\gcd(a,b)\mid c.
$$

### 16.1 Existence criterion

Let $$g=\gcd(a,b)$$. Bézout\x27s identity gives integers $$u,v$$ such that

$$
au+bv=g.
$$

If $$ax+by=c$$ has a solution, then $$g$$ divides both terms on the left, so $$g\mid c$$.

Conversely, if $$g\mid c$$, write $$c=kg$$. Multiplying Bézout\x27s identity by $$k$$ gives

$$
a(ku)+b(kv)=c.
$$

Thus $$(ku,kv)$$ is a solution.

### 16.2 Particular solution

The extended Euclidean algorithm computes $$u,v$$ with $$au+bv=g$$. If $$g\mid c$$, a particular solution is

$$
x_0=u\frac{c}{g},\qquad y_0=v\frac{c}{g}.
$$

### 16.3 General solution

Let $$(x_0,y_0)$$ be a particular solution and put $$A=a/g$$ and $$B=b/g$$. Every other solution satisfies

$$
A(x-x_0)=-B(y-y_0).
$$

Since $$\gcd(A,B)=1$$, Euclid\x27s lemma implies that $$B\mid x-x_0$$. Hence $$x-x_0=Bt$$ for some integer $$t$$. Substitution gives $$y-y_0=-At$$.

Consequently, all solutions are

$$
x=x_0+\frac{b}{g}t,\qquad y=y_0-\frac{a}{g}t,\qquad t\in\mathbb Z.
$$

Substitution verifies that every such pair is a solution. The preceding argument proves that there are no others.

### 16.4 Zero coefficients

If $$a=b=0$$, every pair is a solution when $$c=0$$, and no solution exists otherwise. The implementation returns $$(0,0)$$ in the all-zero case.

### 16.5 Implementation

The function `solve_linear_diophantine` returns one solution or `None`. See [Linear Diophantine equations](diophantine.md) for API usage.

## 17. Pell equations and continued fractions

Pell's equation is

$$
x^2-Dy^2=1,
$$

where $$D$$ is a positive non-square integer and $$x,y$$ are positive integers.

Its solutions are intimately connected with the continued fraction expansion of $$\sqrt D$$.

### 17.1 Periodic continued fractions

Every quadratic irrational has an eventually periodic simple continued fraction. In particular,

$$
\sqrt D=[a_0;\overline{a_1,\ldots,a_L}],
$$

where $$a_0=\lfloor\sqrt D\rfloor$$ and $$L$$ is the period length.

The period can be computed using the recurrence

$$
m_0=0,\qquad d_0=1,\qquad a_0=\lfloor\sqrt D\rfloor,
$$

$$
m_{n+1}=d_na_n-m_n,
$$

$$
d_{n+1}=\frac{D-m_{n+1}^2}{d_n},
$$

$$
a_{n+1}= \left\lfloor\frac{a_0+m_{n+1}}{d_{n+1}}\right\rfloor.
$$

For a non-square positive integer $$D$$, the period ends when the coefficient $$2a_0$$ is reached.

### 17.2 Convergents

Let $$p_n/q_n$$ denote the convergents of the continued fraction. They satisfy

$$
p_{-2}=0,\quad p_{-1}=1, \qquad q_{-2}=1,\quad q_{-1}=0,
$$

and

$$
p_n=a_np_{n-1}+p_{n-2},
$$

$$
q_n=a_nq_{n-1}+q_{n-2}.
$$

The determinant identity

$$
p_nq_{n-1}-p_{n-1}q_n=(-1)^{n-1}
$$

follows by induction. It implies that every convergent is in lowest terms.

### 17.3 The fundamental solution

**Theorem.** Let $$L$$ be the period length of the continued fraction of
$$\sqrt D$$. The fundamental positive solution of

$$
x^2-Dy^2=1
$$

is given by the convergent $$p_n/q_n$$, where

$$
n=
\begin{cases}
L-1,&\text{if }L\text{ is even},\\
2L-1,&\text{if }L\text{ is odd}.
\end{cases}
$$

Thus,

$$
x_1=p_n,\qquad y_1=q_n.
$$

**Proof.** Write the complete quotients of $$\sqrt D$$ as

$$
\alpha_k=\frac{\sqrt D+P_k}{Q_k},
$$

where

$$
P_0=0,\qquad Q_0=1,
$$

and

$$
P_{k+1}=a_kQ_k-P_k,\qquad
Q_{k+1}=\frac{D-P_{k+1}^2}{Q_k}.
$$

Here $$a_k=\lfloor\alpha_k\rfloor$$. The convergents are defined by

$$
p_{-2}=0,\quad p_{-1}=1,\qquad
q_{-2}=1,\quad q_{-1}=0,
$$

with

$$
p_k=a_kp_{k-1}+p_{k-2},\qquad
q_k=a_kq_{k-1}+q_{k-2}.
$$

The complete-quotient identity

$$
\sqrt D=
\frac{p_k\alpha_{k+1}+p_{k-1}}
{q_k\alpha_{k+1}+q_{k-1}}
$$

follows by iterating the continued-fraction recurrence. Rearranging
and using the determinant identity

$$
p_kq_{k-1}-p_{k-1}q_k=(-1)^{k-1}
$$

gives

$$
p_k-\sqrt Dq_k
=
\frac{(-1)^{k-1}}
{q_k\alpha_{k+1}+q_{k-1}}.
$$

The recurrences for the complete quotients and convergents give

$$
p_k=P_{k+1}q_k+Q_{k+1}q_{k-1}.
$$

This identity follows by induction from their defining recurrences.
Using $$Q_{k+1}\alpha_{k+1}=\sqrt D+P_{k+1}$$, we obtain

$$
p_k+\sqrt Dq_k
=
Q_{k+1}(q_k\alpha_{k+1}+q_{k-1}).
$$

Multiplying these two identities establishes the norm formula

$$
\boxed{p_k^2-Dq_k^2=(-1)^{k-1}Q_{k+1}.}
$$

**Lemma.** For every positive integer $$r$$,

$$
Q_r=1\quad\Longleftrightarrow\quad L\mid r.
$$

**Proof.** The complete quotients after the initial term are reduced
quadratic surds. Thus their parameters satisfy

$$
0\leq P_r<\sqrt D<P_r+Q_r.
$$

If $$Q_r=1$$, these inequalities imply
$$
P_r=\lfloor\sqrt D\rfloor=a_0.
$$
Hence the state is $$ (P_r,Q_r)=(a_0,1) $$.

This state occurs at $$r=L$$. If it also occurs at another positive
index $$r$$, the deterministic complete-quotient recurrence gives
the same subsequent coefficient sequence from both indices.
Consequently, the difference $$|r-L|$$ is a period of the purely
periodic coefficient sequence. Since its minimal period is $$L$$,
we must have $$L\mid(r-L)$$, and therefore $$L\mid r$$.

Conversely, periodicity of the continued fraction implies that the
state $$ (a_0,1) $$ recurs at every positive multiple of $$L$$.
Thus $$Q_r=1$$ if and only if $$L\mid r$$. $$\square$$

Taking $$k=jL-1$$ in the norm identity therefore gives

$$
p_{jL-1}^2-Dq_{jL-1}^2=(-1)^{jL-2}.
$$

If $$L$$ is even, the choice $$j=1$$ gives norm $$+1$$, so

$$
p_{L-1}^2-Dq_{L-1}^2=1.
$$

If $$L$$ is odd, the choice $$j=1$$ gives norm $$-1$$, whereas
the choice $$j=2$$ gives norm $$+1$$:

$$
p_{2L-1}^2-Dq_{2L-1}^2=1.
$$

It remains to prove that the resulting solution is minimal.
Suppose that positive integers $$x,y$$ satisfy

$$
x^2-Dy^2=1.
$$

Since any common divisor of $$x$$ and $$y$$ must divide
$$x^2-Dy^2=1$$, we have $$\gcd(x,y)=1$$. Moreover,

$$
\frac xy>\sqrt D>a_0,
$$

and hence $$\sqrt D+x/y>2$$, since $$D>1$$. Consequently,

$$
\left|\sqrt D-\frac xy\right|
=\frac{1}{y^2(\sqrt D+x/y)}
<\frac{1}{2y^2}.
$$

By Legendre's criterion, the reduced fraction $$x/y$$ must therefore
be a convergent $$p_k/q_k$$ of $$\sqrt D$$. Since $$x/y>a_0$$,
its index satisfies $$k\geq 1$$.

The norm identity and the assumed equation imply

$$
Q_{k+1}=1.
$$

The period property then forces $$k+1=jL$$ for some positive
integer $$j$$. The sign of the norm is consequently
$$(-1)^{jL-2}$$. The smallest index giving norm $$+1$$ is
therefore $$L-1$$ when $$L$$ is even, and $$2L-1$$ when
$$L$$ is odd.

The denominators satisfy $$q_{k+1}>q_k$$ for every $$k\geq 1$$.
All indices giving norm $$+1$$ in the argument above are at least
one. Hence the first such convergent has the smallest denominator
and therefore the smallest positive value of $$y$$. Since
$$x=\sqrt{Dy^2+1}$$ is strictly increasing with $$y$$, it also
gives the smallest positive value of $$x$$. This proves the theorem.
$$\square$$

### 17.4 Generating all positive solutions

Let

$$
\varepsilon=x_1+y_1\sqrt D
$$

be the fundamental positive unit, where $$x_1,y_1$$ are given by the theorem above. Its norm is

$$
N(\varepsilon) =(x_1+y_1\sqrt D)(x_1-y_1\sqrt D) =x_1^2-Dy_1^2=1.
$$

We will prove that all positive solutions are obtained from its positive integer powers:

$$
x_n+y_n\sqrt D=\varepsilon^n, \qquad n\geq1.
$$

Multiplication gives the recurrence

$$
x_{n+1}=x_nx_1+Dy_ny_1,
$$

$$
y_{n+1}=x_ny_1+y_nx_1.
$$

The norm is multiplicative, so every generated pair satisfies

$$
x_n^2-Dy_n^2=1.
$$

Conversely, let $$\alpha=x+y\sqrt D>1$$ be any unit of norm $$1$$ with positive integer coefficients. By the defining minimality of the fundamental unit, $$\varepsilon$$ is the smallest such unit greater than $$1$$. Choose the integer

$$
k=\left\lfloor\frac{\log\alpha}{\log\varepsilon}\right\rfloor.
$$

Then

$$
1\leq\frac{\alpha}{\varepsilon^k}<\varepsilon.
$$

Because $$N(\alpha)=N(\varepsilon)=1$$, the quotient $$\alpha/\varepsilon^k$$ also has norm $$1$$. It belongs to $$\mathbb Z[\sqrt D]$$ because the inverse of
a norm-one element $$a+b\sqrt D$$ is $$a-b\sqrt D$$.
Thus multiplication by $$\varepsilon^{-k}$$ preserves integer
coefficients.

Write the quotient as $$\beta=A+B\sqrt D$$. Since
$$N(\beta)=1$$ and $$\beta\geq1$$, its conjugate is
$$\beta^{-1}=A-B\sqrt D$$. If $$\beta>1$$, then

$$
A=\frac{\beta+\beta^{-1}}2>0,
\qquad
B=\frac{\beta-\beta^{-1}}{2\sqrt D}>0.
$$

As $$A,B$$ are integers, the quotient is then a unit with positive
integer coefficients. Moreover, minimality gives
$$\alpha\geq\varepsilon$$, so $$k\geq1$$.

If the quotient were greater than $$1$$, it would be a positive unit smaller than the fundamental unit, contradicting its minimality. Hence the quotient is $$1$$, and

$$
\alpha=\varepsilon^k.
$$

Thus every positive solution is a positive integer power of the fundamental unit.

### 17.5 Example

For $$D=13$$,

$$
\sqrt{13}=[3;\overline{1,1,1,1,6}],
$$

so the period length is $$L=5$$. Since it is odd, the relevant convergent has index

$$
n=2L-1=9.
$$

It gives

$$
\frac{p_9}{q_9}=\frac{649}{180},
$$

and hence

$$
649^2-13\cdot180^2=1.
$$

The fundamental solution is therefore $$(649,180)$$.

The implementation is documented in [Pell equations and continued fractions](pell.md).

## 18. Comparison of the primality tests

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

## 19. Further mathematical directions

The material developed here leads naturally to several further topics:

1. Cyclic groups and the structure of finite multiplicative groups.
2. The Chinese remainder theorem in greater depth.
3. Carmichael numbers and Korselt's criterion.
4. Deterministic primality testing and the AKS theorem.
5. Quadratic reciprocity and its applications in computational number theory.

## 20. Summary of the mathematical relationships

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
10. Miller–Rabin uses repeated squaring and the structure of multiplicative groups to obtain a stronger probabilistic test; the one-quarter bound for strong liars is established by a group-theoretic argument.
11. The Chinese remainder theorem explains how the behaviour modulo prime-power factors combines modulo a composite integer.
12. Multiplicative orders describe the orders of individual elements in unit groups; Carmichael's function provides an upper bound used by the order-reduction algorithm.
13. Primitive roots are generators of cyclic unit groups. They exist modulo $$2$$, $$4$$, odd prime powers and twice odd prime powers, and their number is $$\varphi(\varphi(n))$$ whenever they exist.
14. Prime-adic valuations measure prime exponents in integers and factorials. Legendre's formula gives factorial valuations, while Kummer's theorem characterises binomial divisibility through carries in base-$$p$$ addition.
15. Linear Diophantine equations are solvable precisely when the gcd of their coefficients divides the right-hand side. Bézout's identity constructs a particular solution, and the extended Euclidean algorithm provides an effective implementation; all solutions form an integer one-parameter family.
16\. Pell equations connect periodic continued fractions of quadratic irrationals with fundamental units in real quadratic orders; powers of the fundamental unit generate all positive solutions.

These results connect elementary number theory, finite group theory, divisibility and efficient algorithms.

## 21. Suggested references

- G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*.
- Kenneth H. Rosen, *Elementary Number Theory and Its Applications*, Section 11.3 (Pell's equations and continued fractions).
- Ivan Niven, Herbert S. Zuckerman and Hugh L. Montgomery, *An Introduction to the Theory of Numbers*.
- Richard Crandall and Carl Pomerance, *Prime Numbers: A Computational Perspective*.

The references provide further treatments of quadratic reciprocity, Jacobi symbols, Carmichael numbers, probabilistic primality testing, Pell equations and continued fractions.

## 22. Related project documentation

- [Legendre symbol and its computational properties](legendre.md).
- [Primality algorithms and their implementation](primality.md).
- [Quadratic reciprocity and primality theory](quadratic_reciprocity_and_primality_theory.md).
- [Pell equations and continued fractions](pell.md).
- [Quadratic number fields](quadratic_fields.md).

## 23. Minimal polynomials in number fields

An algebraic number is a root of a non-zero polynomial with
rational coefficients. Its minimal polynomial over
$$\mathbb{Q}$$ is the unique monic irreducible polynomial
of least degree having that number as a root.

Suppose that $$K/\mathbb{Q}$$ is a finite Galois extension
and $$\alpha\in K$$. The Galois group acts on $$\alpha$$,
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
of $$\alpha$$ in the Galois group:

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

If $$b=0$$, the element is rational and its minimal polynomial
is $$x-a$$. Otherwise its two conjugates give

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

For an element $$\alpha\in K_n$$, its minimal polynomial is
the product over the distinct values of $$\sigma_a(\alpha)$$.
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
