# Finite Groups and Unit Groups

This chapter develops the structure of finite unit groups and the role
of cyclic groups in elementary number theory. It covers the Chinese
remainder theorem, multiplicative orders, primitive roots, and the
group-theoretic foundations of the Miller–Rabin test.

Related topics include [elementary number theory](elementary_number_theory.md),
[primality theory](primality_theory.md),
[Carmichael numbers](carmichael.md), and
[prime-adic valuations](valuation.md).

## 14. Cyclic groups and the structure of Miller–Rabin

For an odd prime $p$, the group $U(p)=\mathbb F_p^\times$
is cyclic of order $p-1$. For an odd prime power $p^e$, the group
$U(p^e)$ is also cyclic, with order
$\varphi(p^e)=p^{e-1}(p-1)$.

If $N=2^t u$ with $u$ odd, then a cyclic group of order $N$ contains
exactly $2^{\min(j,t)}$ solutions to $x^{2^j}=1$.

In particular, it contains exactly

$$
\begin{cases} 1,&j=0,\\ 2^{j-1},&1\leq j\leq t \end{cases}
$$

elements of exact order $2^j$.

These counts are useful when analysing the repeated-squaring sequence in Miller–Rabin.

### 14.1 The Chinese remainder theorem for unit groups

If $\gcd(m,n)=1$, the Chinese remainder theorem gives

$$
U(mn)\cong U(m)\times U(n).
$$

More generally, if
$n=\prod_{i=1}^{t}p_i^{e_i}$ is the prime-power factorisation, then

$$
\boxed{ U(n)\cong\prod_{i=1}^{t}U(p_i^{e_i}). }
$$

A congruence modulo $n$ therefore holds exactly when it holds in every prime-power component.

For Miller–Rabin, this means that the local power sequences must satisfy the acceptance condition simultaneously.

This is the key structural difference between prime and composite moduli.

### 14.1.1 The generalised Chinese remainder theorem

The Chinese remainder theorem also applies when the moduli are not
pairwise coprime. The resulting compatibility condition is expressed
using greatest common divisors.

**Theorem (two congruences).** Let $m,n$ be positive integers and
let $a,b$ be integers. The system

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

**Proof.** Put $g=\gcd(m,n)$. Suppose first that a solution $x$
exists. Then there are integers $u,v$ such that
$x=a+um=b+vn$, so $a-b=vn-um$. Since $g$ divides both $m$ and
$n$, the compatibility condition $g\mid(b-a)$ is necessary.

Conversely, suppose that $g\mid(b-a)$. By Bézout's identity, there
exist integers $s,t$ such that

$$
sm+tn=g.
$$

Write $m'=m/g$, $n'=n/g$, and $d=(b-a)/g$. Dividing Bézout's
identity by $g$ gives $sm'+tn'=1$, and hence
$sm'\equiv1\pmod{n'}$.

We seek a solution of the form $x=a+mk$. The second congruence
then requires $mk\equiv b-a\pmod n$, or equivalently
$m'k\equiv d\pmod{n'}$. Since $s$ is an inverse of $m'$ modulo
$n'$, we may choose $k\equiv ds\pmod{n'}$. This constructs a
solution. If $n'=1$, the congruence modulo $n'$ imposes no
restriction and we may take $k=0$.

The difference between any two solutions is divisible by both
$m$ and $n$, and hence by their least common multiple. Conversely,
adding any multiple of $\mathrm{lcm}(m,n)=mn'$ to a solution
preserves both congruences. Therefore the solution is unique modulo
$\mathrm{lcm}(m,n)$, proving the theorem.

**Theorem (finitely many congruences).** Let
$n_1,\ldots,n_r$ be positive integers and let
$a_1,\ldots,a_r$ be integers. The system

$$
x\equiv a_i\pmod{n_i}, \qquad 1\leq i\leq r,
$$

has a solution if and only if every pair satisfies

$$
\boxed{ a_i\equiv a_j\pmod{\gcd(n_i,n_j)} }
$$

for all $i,j$. When a solution exists, it is unique modulo
$N=\mathrm{lcm}(n_1,\ldots,n_r)$.

**Proof.** Necessity follows immediately from the two-congruence
theorem.

For sufficiency, we use induction on the number of congruences.
The assertion is immediate for one congruence, and the two-congruence
theorem establishes the case of two.

Suppose that the first $r-1$ congruences have been combined into
$x\equiv A\pmod M$, where $M=\mathrm{lcm}(n_1,\ldots,n_{r-1})$.
We must show that this congruence is compatible with
$x\equiv a_r\pmod{n_r}$.

For every $i<r$, the combined congruence gives
$A\equiv a_i\pmod{n_i}$. By pairwise compatibility,
$a_i\equiv a_r\pmod{\gcd(n_i,n_r)}$, and hence
$A\equiv a_r\pmod{\gcd(n_i,n_r)}$ for every $i<r$.
Thus the least common multiple of these gcds divides $A-a_r$.

The identity

$$
\gcd\left(\mathrm{lcm}(n_1,\ldots,n_{r-1}),n_r\right)
=
\mathrm{lcm}_{1\leq i<r}\gcd(n_i,n_r)
$$

This identity can be verified using prime valuations. For any prime
$p$, put $v_i=v_p(n_i)$ and $v=v_p(n_r)$. Then

$$
\begin{aligned}
v_p\left(\gcd(\mathrm{lcm}(n_1,\ldots,n_{r-1}),n_r)\right)
&=\min\left(\max_{i<r}v_i,v\right)\\
&=\max_{i<r}\min(v_i,v)\\
&=v_p\left(\mathrm{lcm}_{i<r}\gcd(n_i,n_r)\right).
\end{aligned}
$$

Since the prime valuations agree for every prime, the two positive
integers are equal. Thus $A\equiv a_r\pmod{\gcd(M,n_r)}$.

The two-congruence theorem therefore combines the accumulated
congruence with the final one, giving the new modulus
$\mathrm{lcm}(M,n_r)=N$. This completes the induction. Uniqueness
modulo $N$ follows because the difference between any two solutions
is divisible by every $n_i$, and hence by their least common multiple.

**Computational construction.** The proof gives an iterative
algorithm. Suppose the current solution is $x\equiv A\pmod M$ and the next
congruence is $x\equiv b\pmod n$. Compute Bézout coefficients
$s,t$ satisfying $sM+tn=g$, where $g=\gcd(M,n)$.
If $g\nmid(b-A)$, the system is inconsistent. Otherwise, put
$n'=n/g$ and $d=(b-A)/g$. The update is
$k\equiv ds\pmod{n'}$, followed by

$$
\boxed{ A_{\mathrm{new}}=(A+Mk)\bmod(Mn'). }
$$

The new modulus is $M_{\mathrm{new}}=Mn'=\mathrm{lcm}(M,n)$.
Thus each iteration preserves the accumulated congruences while
normalising the solution to $0\leq A_{\mathrm{new}}<M_{\mathrm{new}}$.

**Connection to the Python implementation.** The function
`chinese_remainder_theorem(remainders, moduli)` implements this
construction using the library's `extended_gcd` function. It accepts
positive moduli that need not be pairwise coprime, normalises negative
remainders, and returns the pair
$(\text{solution},\text{combined modulus})$.

An inconsistent system raises `ValueError`. The implementation
therefore covers both the classical CRT and its generalised form.

### 14.2 Why the multiplicative group of a finite field is cyclic

We prove a more general result.

**Theorem.** Every finite subgroup of the multiplicative group of a field is cyclic.

**Proof.** Let $G$ be a finite subgroup of the multiplicative group
of a field. For each $a\in G$, let $\mathrm{ord}(a)$ denote its
multiplicative order, and put
$m=\mathrm{lcm}\{\mathrm{ord}(a):a\in G\}$.

We first show that there exists an element of $G$ of order exactly
$m$. Write the prime factorisation of $m$ as
$m=q_1^{r_1}\cdots q_s^{r_s}$. For each prime power
$q_i^{r_i}$, the definition of the least common multiple guarantees
an element $a_i\in G$ whose order is divisible by $q_i^{r_i}$.
Write $\mathrm{ord}(a_i)=q_i^{r_i}c_i$, where $q_i\nmid c_i$,
and set $b_i=a_i^{c_i}$. The order formula for powers gives
$\mathrm{ord}(b_i)=\mathrm{ord}(a_i)/\gcd(\mathrm{ord}(a_i),c_i)
=q_i^{r_i}$.

Since $G$ is abelian, the product $b=b_1\cdots b_s$ has order equal
to the product of the pairwise coprime orders of its factors.
Consequently, $\mathrm{ord}(b)=q_1^{r_1}\cdots q_s^{r_s}=m$.

Now every element $a\in G$ satisfies $a^m=1$, because its order
divides $m$. Hence every element of $G$ is a root of $X^m-1$.
A non-zero polynomial of degree $m$ over a field has at most $m$
roots, so $|G|\leq m$.

On the other hand, Lagrange's theorem implies that the order of every element divides $|G|$.
Their least common multiple therefore also
divides $|G|$, giving $m\mid |G|$ and hence $m\leq |G|$.
Combining the inequalities yields $|G|=m$.

We have constructed an element of order $m$. Its cyclic subgroup
therefore has $m=|G|$ elements and must equal $G$. Thus $G$ is
cyclic. $\square$

**Application to finite fields.** The non-zero elements of the finite field $\mathbb F_p$ form a finite subgroup of its multiplicative group. The theorem therefore gives

$$
U(p)=\mathbb F_p^\times \cong C_{p-1}.
$$

In particular, there exists a primitive root modulo every prime $p$.

### 14.2.1 Cyclicity of unit groups modulo odd prime powers

The finite-field argument proves that $U(p)$ is cyclic, but it does not
by itself prove that $U(p^k)$ is cyclic when $k>1$. The ring
$\mathbb Z/p^k\mathbb Z$ is not a field. We therefore prove the
prime-power case separately.

**Lemma.** Let $p$ be an odd prime. For every integer $k\geq 1$, the
group $U(p^k)$ is cyclic of order
$\varphi(p^k)=p^{k-1}(p-1)$.

**Proof.** Choose a primitive root $g$ modulo $p$. Thus
$g^{p-1}\equiv 1\pmod p$.

We first choose an integer $h$ such that
$h\equiv g\pmod p$ and
$v_p(h^{p-1}-1)=1$.

Consider $h=g+cp$, where $c$ is chosen modulo $p$. By the binomial
theorem,

$$
(g+cp)^{p-1}
\equiv
g^{p-1}+c(p-1)g^{p-2}p
\pmod{p^2}.
$$

Since $p$ does not divide $(p-1)g^{p-2}$, exactly one residue class of
$c$ modulo $p$ makes the right-hand side congruent to $1$ modulo
$p^2$. Since $p$ is odd, we can choose a different residue class.
For this choice of $h$,
$h^{p-1}\equiv 1\pmod p$ but
$h^{p-1}\not\equiv 1\pmod{p^2}$, so
$v_p(h^{p-1}-1)=1$.

Let $m$ be the multiplicative order of $h$ modulo $p^k$. Since $h$
reduces to the primitive root $g$ modulo $p$, its order modulo $p$
is $p-1$. Reduction modulo $p$ therefore gives $p-1\mid m$.

Write $m=(p-1)q$. The lifting-the-exponent lemma, applied to
$h^{p-1}$ and $q$, gives

$$
v_p(h^{(p-1)q}-1)
=
v_p(h^{p-1}-1)+v_p(q)
=
1+v_p(q).
$$

Since $h^m\equiv 1\pmod{p^k}$, we have
$1+v_p(q)\geq k$, so $p^{k-1}\mid q$. Thus
$p^{k-1}(p-1)\mid m$.

On the other hand, Lagrange's theorem gives
$m\mid |U(p^k)|=\varphi(p^k)=p^{k-1}(p-1)$.
The two divisibilities imply
$m=p^{k-1}(p-1)=\varphi(p^k)$.

The residue class of $h$ therefore has order equal to the order of
the entire group $U(p^k)$, so it generates that group. Hence
$U(p^k)$ is cyclic. $\square$


### 14.3 Multiplicative order

Let $n\geq 2$ and let $a$ be an integer satisfying
$\gcd(a,n)=1$.

The **multiplicative order** of $a$ modulo $n$ is the smallest
positive integer $k$ such that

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

**Proof.** The invertible residue classes modulo $n$ form a finite
group $U(n)$ of order $\varphi(n)$. The cyclic subgroup generated
by the residue class of $a$ has exactly
$\mathrm{ord}_n(a)$ elements. By Lagrange's theorem, the order
of this subgroup divides the order of the whole group. Hence

$$
\mathrm{ord}_n(a)\mid\varphi(n).
$$

$\square$

Since the Carmichael function is the exponent of the finite group
$U(n)$, it gives a potentially sharper upper bound:

$$
\mathrm{ord}_n(a)\mid\lambda(n).
$$

In particular, the multiplicative order can be calculated by starting
with $\lambda(n)$ and repeatedly removing prime factors while
preserving the congruence to one.

**Order-reduction algorithm.** Let

$$
m=\lambda(n).
$$

For each prime divisor $q$ of $m$, repeatedly replace $m$ by
$m/q$ whenever

$$
a^{m/q}\equiv 1\pmod n.
$$

When no further reduction is possible, the resulting value is exactly
$\mathrm{ord}_n(a)$.

**Proof of correctness.** Let the true order be

$$
d=\mathrm{ord}_n(a).
$$

Initially, $d\mid m$ because $d\mid\lambda(n)$. Suppose the current
value satisfies $d\mid m$.

If

$$
a^{m/q}\equiv 1\pmod n,
$$

then the definition of the order implies

$$
d\mid m/q.
$$

Thus the invariant $d\mid m$ is preserved by every successful
reduction.

At termination, suppose that $d<m$. Then $m/d>1$, so some prime
$q$ divides $m/d$. It follows that $d\mid m/q$, which implies

$$
a^{m/q}\equiv 1\pmod n.
$$

This contradicts termination. Therefore $d=m$, proving that the
algorithm returns the exact multiplicative order. $\square$

### 14.4 Primitive roots

An integer $g$ coprime to $n$ is called a **primitive root modulo
$n$** if its multiplicative order is equal to the order of the
entire unit group:

$$
\mathrm{ord}_n(g)=\varphi(n).
$$

Equivalently, the powers of $g$ generate every invertible residue
class modulo $n$:

$$
U(n)=\lbrace1,g,g^2,\ldots,g^{\varphi(n)-1}\rbrace.
$$

Thus a primitive root exists precisely when the multiplicative group
$U(n)$ is cyclic.

**Theorem (existence of primitive roots).** For an integer $n\geq 2$,
a primitive root modulo $n$ exists if and only if

$$
n=2,\quad n=4,\quad n=p^k,\quad\text{or}\quad n=2p^k,
$$

where $p$ is an odd prime and $k\geq 1$.

**Proof.**

We use the Chinese remainder theorem and the structure of unit groups
modulo prime powers.

First, for an odd prime $p$, the group $U(p^k)$ is cyclic. The
group $U(2)$ is trivial, and $U(4)$ is cyclic of order two.
Consequently, each of the following groups is cyclic:

- $U(2)$;
- $U(4)$;
- $U(p^k)$ for odd prime $p$;
- $U(2p^k)$, since the Chinese remainder theorem gives
  $U(2p^k)\cong U(2)\times U(p^k)\cong U(p^k)$.

This proves existence for all the stated moduli.

We now prove necessity. Write the prime factorisation of $n$ as

$$
n=2^t\prod_{i=1}^{r}p_i^{e_i},
$$

where the $p_i$ are distinct odd primes.

If $t\geq 3$, then $U(2^t)$ is not cyclic. Indeed, the
congruence

$$
x^2\equiv 1\pmod{2^t}
$$

has at least four distinct solutions:

$$
x\equiv 1,\quad -1,\quad 1+2^{t-1},\quad -1+2^{t-1} \pmod{2^t}.
$$

All four are distinct when $t\geq 3$, and each has square
congruent to one modulo $2^t$. However, a cyclic group of even
order has exactly two elements whose square is the identity.
Therefore $U(2^t)$ cannot be cyclic.

If $r\geq 2$, the Chinese remainder theorem expresses $U(n)$
as a direct product containing the factors
$U(p_i^{e_i})$. Each such factor is cyclic and has even order,
since

$$
\lvert U(p_i^{e_i})\rvert = p_i^{e_i-1}(p_i-1).
$$

Choose two distinct odd prime factors. Their corresponding cyclic
groups have even orders, say $A$ and $B$. Their direct product
has exponent $\mathrm{lcm}(A,B)$, which is strictly smaller
than its order $AB$ because $\gcd(A,B)\geq 2$. Hence this
product is not cyclic. Under the Chinese remainder decomposition,
the product embeds into $U(n)$ by taking the identity element
in every other factor. It is therefore a subgroup of $U(n)$.
Since every subgroup of a cyclic group is cyclic, $U(n)$
cannot be cyclic either.

Finally, suppose that $r=1$ and $t=2$. Then

$$
U(n)\cong U(4)\times U(p_1^{e_1}).
$$

Both factors have even order, so this direct product is not cyclic.

The only remaining possibilities are $n=2$, $n=4$,
$n=p^k$, and $n=2p^k$. This proves the theorem. $\square$

### 14.5 The number of primitive roots

**Theorem.** If primitive roots modulo $n$ exist, then the number
of distinct primitive roots modulo $n$ is

$$
\boxed{\varphi(\varphi(n))}.
$$

**Proof.** Suppose that $g$ is a primitive root modulo $n$,
and write $m=\varphi(n)$. Every element of $U(n)$ can then be
written uniquely as

$$
g^j,\qquad 0\leq j<m.
$$

The order of a power of an element gives

$$
\mathrm{ord}_n(g^j) = \frac{m}{\gcd(j,m)}.
$$

Thus $g^j$ is a primitive root if and only if

$$
\gcd(j,m)=1.
$$

If $m>1$, the residue classes modulo $m$ that are relatively
prime to $m$ are represented uniquely by the integers
$1\leq j\leq m$. The endpoint $j=m$ is not relatively prime
to $m$, so this interval gives exactly the same representatives
as the usual interval $1\leq j<m$. By the definition of Euler's
totient function, their number is

$$
\varphi(m)=\varphi(\varphi(n)).
$$

If $m=1$, then $n=2$ and the unit group consists only of the
identity element. It has exactly one primitive root, namely $1$,
and this agrees with $\varphi(1)=1$.

Hence the number of primitive roots is exactly
$\varphi(\varphi(n))$. $\square$

This proof also gives a way to construct all primitive roots once
one primitive root is known:

$$
\boxed{ \lbrace g^j:1\leq j\leq\varphi(n),\ \gcd(j,\varphi(n))=1\rbrace. }
$$

For $\varphi(n)>1$, the selected exponents represent distinct
residue classes modulo $\varphi(n)$, and therefore give distinct
primitive roots. For $n=2$, the construction gives the single
root $g^1\equiv 1\pmod 2$.

### 14.6 Computational interpretation

The preceding results lead directly to three algorithms in the
library.

**Multiplicative order.** The function
`multiplicative_order(a, modulus)` uses $\lambda(n)$ as an initial
exponent and reduces it by prime factors, using modular exponentiation
to test whether a reduction is valid.

**Primitive-root test.** The function
`is_primitive_root(a, modulus)` checks whether the multiplicative
order is equal to $\varphi(n)$. A residue class that is not
invertible is not a primitive root.

**Enumeration of primitive roots.** The function
`primitive_roots(modulus)` first uses the existence criterion to
determine whether the unit group is cyclic. If it is, the algorithm
finds one generator and constructs all the others using the
coprime-exponent characterisation above.

For example, modulo $7$ we have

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

Modulo $8$ no primitive root exists, since $8$ is not among the
moduli in the existence theorem. Indeed,

$$
U(8)=\lbrace1,3,5,7\rbrace
$$

is not cyclic: every element has order at most two.

These results connect the abstract structure of finite groups with
the concrete algorithms used to calculate multiplicative orders and
primitive roots.
