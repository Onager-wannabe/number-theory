# Elementary Number Theory

## 1. Introduction

This document develops several fundamental results in elementary number theory. It establishes the mathematical foundations of divisibility, modular arithmetic, finite multiplicative groups and the classical theorems of Fermat and Euler.

The emphasis is on definitions, proofs and connections between mathematical ideas. Implementation details and API specifications are documented separately.

The main topics are:

1. Divisibility, the Euclidean algorithm and Bézout's identity.
2. Congruences and binary exponentiation.
3. Multiplicative groups of finite fields.
4. Fermat's little theorem and Euler's theorem.

## 2. Divisibility and the Euclidean algorithm

For integers $a$ and $b$, not both zero, the greatest common divisor is the unique positive integer $d$ such that:

- $d\mid a$ and $d\mid b$;
- every common divisor of $a$ and $b$ divides $d$.

The Euclidean algorithm is based on the identity

$$
\gcd(a,b)=\gcd(b,a\bmod b).
$$

To see why this holds, write

$$
a=qb+r,
$$

where $r=a\bmod b$. An integer divides both $a$ and $b$ if and only if it divides both $b$ and $r=a-qb$. Thus the two pairs have exactly the same common divisors.

Replacing the inputs by their absolute values if necessary, repeated application of this identity produces a strictly decreasing sequence of non-negative remainders. The process terminates when the remainder is zero. The last non-zero remainder is the greatest common divisor.

### 2.1 Bézout's identity

For any integers $a,b$, not both zero, there exist integers $x,y$ such that

$$
ax+by=\gcd(a,b).
$$

This is Bézout's identity. The extended Euclidean algorithm computes coefficients $x$ and $y$ satisfying the equation.

**Proof.** Consider the set of positive integers expressible as $ax+by$, with $x,y\in\mathbb Z$. This set is non-empty, so it has a least element $d$.

By the division algorithm, write $a=qd+r$, where $0\leq r<d$. Since both $a$ and $d$ are integer linear combinations of $a$ and $b$, so is $r=a-qd$. The minimality of $d$ forces $r=0$. Hence $d\mid a$. The same argument gives $d\mid b$.

Every common divisor of $a$ and $b$ divides every integer linear combination of them, and therefore divides $d$. Thus $d=\gcd(a,b)$, proving the identity.

### 2.2 Modular inverses

Let $n>1$. An integer $x$ is a multiplicative inverse of $a$ modulo $n$ if

$$
ax\equiv1\pmod n.
$$

An inverse exists if and only if

$$
\gcd(a,n)=1.
$$

**Proof.** If $\gcd(a,n)=1$, Bézout's identity gives integers $x,y$ such that

$$
ax+ny=1.
$$

Reducing modulo $n$ shows that $ax\equiv1\pmod n$.

Conversely, if $ax\equiv1\pmod n$, then $ax-1$ is divisible by $n$. Any common divisor of $a$ and $n$ must therefore divide $1$, so the greatest common divisor is $1$.

The extended Euclidean algorithm consequently provides both a method for computing modular inverses and a criterion for determining when they exist.

See [Greatest Common Divisor](gcd.md) and [Modular Multiplicative Inverse](modular_inverse.md) for the corresponding implementations.

## 3. Modular arithmetic

Two integers $a$ and $b$ are congruent modulo a positive integer $n$ if

$$
a\equiv b\pmod n
\quad\Longleftrightarrow\quad
n\mid(a-b).
$$

Congruence modulo $n$ is an equivalence relation compatible with addition and multiplication. In particular,

$$
a\equiv b\pmod n,\quad c\equiv d\pmod n
$$

implies

$$
a+c\equiv b+d\pmod n
$$

and

$$
ac\equiv bd\pmod n.
$$

By repeated multiplication,

$$
a\equiv b\pmod n
\quad\Longrightarrow\quad
a^k\equiv b^k\pmod n
$$

for every non-negative integer $k$.

These properties allow calculations to be performed using residue classes rather than unrestricted integers.

### 3.1 Binary exponentiation

Binary exponentiation computes large powers efficiently by expressing the exponent in base two.

Write

$$
k=\sum_{i=0}^{r}\varepsilon_i2^i,
\qquad \varepsilon_i\in\{0,1\}.
$$

Then

$$
a^k=\prod_{i=0}^{r}(a^{2^i})^{\varepsilon_i}.
$$

The powers $a^{2^i}$ are obtained by repeated squaring:

$$
a^{2^{i+1}}=(a^{2^i})^2.
$$

When computing modulo $n$, each intermediate result can be reduced modulo $n$. This keeps the intermediate integers bounded by the modulus without changing the final residue.

For $k\geq1$, the method requires $O(\log k)$ modular multiplications. The case $k=0$ is handled separately, with the result $1\bmod n$.

Binary exponentiation is fundamental to modular arithmetic algorithms. It is used in Fermat-based primality tests, Solovay–Strassen, Miller–Rabin and many cryptographic computations.

See [Modular Exponentiation](modular_exponentiation.md) for the implementation and API.

## 4. Multiplicative groups of finite fields

Let $p$ be prime. The integers modulo $p$ form a finite field, denoted by $\mathbb F_p$.

Every non-zero element has a multiplicative inverse. The non-zero elements therefore form a group under multiplication:

$$
\mathbb F_p^\times
=\mathbb F_p\setminus\{0\}.
$$

Its order is

$$
|\mathbb F_p^\times|=p-1.
$$

More generally, the non-zero elements of any finite field form a finite abelian group.

**Theorem.** The multiplicative group of every finite field is cyclic.

**Proof.** Let $G$ be the multiplicative group of a finite field, and let $m$ be the least common multiple of the orders of all elements of $G$. This integer is called the exponent of $G$.

Because $G$ is finite and abelian, it contains an element of order $m$. To see this, for each prime power $\ell^e$ dividing $m$, choose an element whose order is divisible by $\ell^e$. Raising that element to a suitable power produces an element of order exactly $\ell^e$. The product of these elements, whose orders are pairwise coprime, has order $m$.

Every element $g\in G$ satisfies $g^m=1$. Thus every element of $G$ is a root of the polynomial

$$
X^m-1.
$$

A non-zero polynomial of degree $m$ over a field has at most $m$ roots. Consequently,

$$
|G|\leq m.
$$

On the other hand, the order of every element divides $|G|$ by Lagrange's theorem. Their least common multiple $m$ therefore divides $|G|$, giving

$$
m\leq |G|.
$$

It follows that $m=|G|$. Since $G$ contains an element of order $m$, it contains an element whose order is the full group order. That element generates $G$, so the group is cyclic.

For the prime field $\mathbb F_p$, this means that there exists an element $g$ such that every non-zero residue modulo $p$ is a power of $g$.

This cyclic structure is important in the study of quadratic residues, multiplicative orders and primitive roots.

## 5. Fermat's little theorem

**Theorem (Fermat's little theorem).** If $p$ is prime and $p\nmid a$, then

$$
a^{p-1}\equiv1\pmod p.
$$

**Proof.** Multiplication by $a$ permutes the non-zero residue classes modulo $p$, because $a$ has a multiplicative inverse modulo $p$.

Thus the residues

$$
a,2a,\ldots,(p-1)a
$$

are a permutation of

$$
1,2,\ldots,p-1
$$

modulo $p$.

Multiplying all these congruences gives

$$
a^{p-1}(p-1)!
\equiv(p-1)!\pmod p.
$$

Since none of the factors in $(p-1)!$ is divisible by $p$, the factorial is invertible modulo $p$. Cancelling it gives

$$
a^{p-1}\equiv1\pmod p.
$$

This proves the theorem.

An equivalent form, valid for every integer $a$, is

$$
a^p\equiv a\pmod p.
$$

If $p\nmid a$, this follows by multiplying the original congruence by $a$. If $p\mid a$, both sides are congruent to zero.

## 6. Euler's theorem

Euler's totient function $\varphi(n)$ counts the integers in the range $1,\ldots,n$ that are relatively prime to $n$.

The residue classes relatively prime to $n$ form the multiplicative group of units modulo $n$, denoted by

$$
(\mathbb Z/n\mathbb Z)^\times.
$$

This group has order

$$
\left|(\mathbb Z/n\mathbb Z)^\times\right|=\varphi(n).
$$

**Theorem (Euler's theorem).** If $n>1$ and $\gcd(a,n)=1$, then

$$
a^{\varphi(n)}\equiv1\pmod n.
$$

**Proof.** The residue class of $a$ is an element of the finite group $(\mathbb Z/n\mathbb Z)^\times$. By Lagrange's theorem, the order of this element divides the order of the group.

Therefore its order divides $\varphi(n)$, which implies

$$
a^{\varphi(n)}\equiv1\pmod n.
$$

This proves Euler's theorem.

### 6.1 Relationship with Fermat's little theorem

For a prime $p$, every integer not divisible by $p$ is relatively prime to $p$, and

$$
\varphi(p)=p-1.
$$

Euler's theorem therefore becomes

$$
a^{p-1}\equiv1\pmod p,
$$

which is precisely Fermat's little theorem.

Thus Fermat's little theorem is the prime-modulus case of Euler's more general result.

See [Euler's Totient Function](totient.md) for the definition, properties and implementation of $\varphi$.

## 7. Further connections

These results form the foundation for several later topics in number theory:

- Modular inverses follow directly from Bézout's identity.
- Binary exponentiation makes large modular powers computationally practical.
- Fermat's little theorem motivates Fermat primality testing and the study of pseudoprimes.
- Euler's theorem provides the group-theoretic basis for more general modular exponentiation results.
- The cyclic structure of finite-field multiplicative groups leads to multiplicative orders, primitive roots and the theory of quadratic residues.

Further developments are covered in:

- [Quadratic Reciprocity](quadratic_reciprocity.md)
- [Finite Groups](finite_groups.md)
- [Primality Testing](primality.md)
- [Euler's Totient Function](totient.md)
