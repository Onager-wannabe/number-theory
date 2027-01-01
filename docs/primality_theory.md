# Primality Theory

## Introduction

Probabilistic primality tests provide efficient methods for identifying
composite integers and determining whether an integer is probably prime.
Their mathematical foundations connect finite group theory, modular
arithmetic, quadratic residues and the structure of multiplicative
groups modulo composite integers.

This document develops the theory behind three important topics:
Carmichael numbers, the Solovay–Strassen test and the Miller–Rabin test.
The proofs establish why the tests work and justify their respective
probabilistic error bounds.

The practical algorithms, public functions, input validation and
implementation details are documented separately in
[Primality algorithms](primality.md).

The discussion assumes familiarity with modular arithmetic, finite
multiplicative groups, the Legendre symbol and the Jacobi symbol.
See [Elementary number theory](elementary_number_theory.md) and
[Quadratic reciprocity](quadratic_reciprocity.md) for the underlying
material.


## Carmichael numbers

A composite positive integer $n$ is a Carmichael number if

$$
a^{n-1}\equiv1\pmod n
$$

for every integer $a$ relatively prime to $n$.

Such numbers pass Fermat's primality test for every admissible base.

Korselt's criterion states that a composite integer $n$ is a Carmichael
number if and only if $n$ is squarefree and, for every prime $p$ dividing $n$,
$p-1$ divides $n-1$.

### Proof of Korselt's criterion

We prove both directions of the criterion.

#### Necessity

Suppose that $n$ is a Carmichael number. Thus $n$ is
composite and

$$
a^{n-1}\equiv1\pmod n
$$

for every integer $a$ relatively prime to $n$.

We first prove that $n$ is squarefree.

Suppose, to the contrary, that $p^e\parallel n$ for some
prime $p$ and exponent $e=v_p(n)\geq2$. Choose an integer
$a$ satisfying

$$
a\equiv1+p^{e-1}\pmod{p^e}
$$

and

$$
a\equiv1\pmod{q^f}
$$

for every other prime power $q^f$ exactly dividing $n$.
The Chinese remainder theorem guarantees such an integer.
It is relatively prime to $n$.

Put $k=n-1$. Since $p\mid n$, we have $p\nmid k$.
By the binomial theorem,

$$
(1+p^{e-1})^k \equiv1+kp^{e-1}\pmod{p^e}.
$$

Indeed, every term of degree at least two is divisible by
$p^{2e-2}$, and $2e-2\geq e$.

Since $p\nmid k$, the term $kp^{e-1}$ is not divisible by
$p^e$. Consequently,

$$
a^{n-1}\not\equiv1\pmod{p^e},
$$

contradicting the Carmichael property. Hence $n$ is squarefree.

Now let $p$ be any prime divisor of $n$. We show that

$$
p-1\mid n-1.
$$

Let $x$ be any non-zero residue modulo $p$. By the Chinese
remainder theorem, there exists an integer $a$ such that

$$
a\equiv x\pmod p
$$

and

$$
a\equiv1\pmod q
$$

for every other prime divisor $q$ of $n$.

Since $n$ is squarefree, these congruences cover all prime
divisors of $n$. In particular, $a$ is relatively prime to
$n$. The Carmichael property therefore gives

$$
x^{n-1}\equiv a^{n-1}\equiv1\pmod p.
$$

This holds for every non-zero residue $x$ modulo $p$.

The multiplicative group of non-zero residues modulo a prime
$p$ is cyclic of order $p-1$. It therefore contains an
element of order $p-1$. Applying the preceding congruence to
such a generator shows that

$$
p-1\mid n-1.
$$

This proves the necessity of both conditions.

#### Sufficiency

Conversely, suppose that $n$ is composite and squarefree, and
that

$$
p-1\mid n-1
$$

for every prime divisor $p$ of $n$.

Let $a$ be any integer relatively prime to $n$. For each
prime divisor $p$ of $n$, Fermat's little theorem gives

$$
a^{p-1}\equiv1\pmod p.
$$

Since $p-1\mid n-1$, there is a positive integer $k_p$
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

for every prime divisor $p$ of $n$.

Because $n$ is squarefree, its prime divisors are pairwise
coprime and their product is $n$. The Chinese remainder
theorem now implies

$$
a^{n-1}\equiv1\pmod n.
$$

Since this holds for every integer $a$ relatively prime to
$n$, the number $n$ is a Carmichael number.

We have proved both directions, completing the proof of
Korselt's criterion. $\square$

### The example 561

We have

$$
561=3\cdot11\cdot17.
$$

It is squarefree, and

$$
2\mid560,\qquad 10\mid560,\qquad 16\mid560.
$$

Therefore $561$ is a Carmichael number.

It demonstrates that Fermat's primality test can be fooled by every
coprime base, even though the number is composite.

Carmichael numbers are consequently important examples when studying
probabilistic primality tests.

## The Solovay–Strassen primality test

Let $n$ be an odd integer greater than $2$, and let $a$ be relatively prime
to $n$.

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

### Why primes always pass

If n is prime, Euler's criterion gives

$$
a^{(n-1)/2} \equiv \left(\frac{a}{n}\right) \pmod n.
$$

Thus every prime passes for every admissible base.

### The error bound

For every odd composite $n$, at most half of the invertible residue
classes modulo $n$ are Euler–Jacobi liars.

Consequently, with $r$ independent uniformly chosen admissible bases,

$$
\boxed{ \Pr(\text{false acceptance})\leq2^{-r}. }
$$

### Group-theoretic proof of the bound

Let

$$
U(n)=(\mathbb Z/n\mathbb Z)^\times
$$

and define

$$
m=\frac{n-1}{2}, \qquad \chi(a)=\left(\frac{a}{n}\right).
$$

For $a\in U(n)$, define

$$
h(a)=a^m\chi(a)^{-1}\pmod n.
$$

Both exponentiation by $m$ and the Jacobi symbol are multiplicative.
Therefore h is a group homomorphism.

The set of Euler–Jacobi liars is precisely

$$
L=\ker h.
$$

Hence $L$ is a subgroup of $U(n)$.

We now show that $L$ is a proper subgroup when $n$ is composite.

**Case 1: $n$ is not squarefree.**

Choose a prime power $p^e$ exactly dividing $n$, with $e\geq 2$.

By the Chinese remainder theorem, choose $b$ satisfying

$$
b\equiv1+p^{e-1}\pmod{p^e}
$$

and

$$
b\equiv1\pmod{n/p^e}.
$$

This $b$ is relatively prime to $n$.

Since $b$ is congruent to $1$ modulo every prime divisor of $n$,

$$
\chi(b)=1.
$$

The binomial theorem gives

$$
b^m \equiv 1+mp^{e-1} \pmod{p^e}.
$$

Since $p$ does not divide $m$, this is not congruent to $1$ modulo $p^e$.

Thus

$$
b^m\not\equiv\chi(b)\pmod n,
$$

so $b\notin L$.

**Case 2: $n$ is squarefree.**

Since $n$ is composite, it has at least two distinct prime divisors.
Choose two of them, $p$ and $q$.

Choose a quadratic non-residue $c$ modulo $p$. By the Chinese remainder
theorem, choose $b$ such that

$$
b\equiv c\pmod p
$$

and

$$
b\equiv1
$$

modulo every other prime divisor of $n$.

Then

$$
\chi(b)=-1.
$$

However, modulo $q$,

$$
b^m\equiv1\pmod q.
$$

Since $q$ is odd, $1$ and $-1$ are distinct modulo $q$. Hence

$$
b^m\not\equiv\chi(b)\pmod n.
$$

Again $b\notin L$.

We have proved that $L$ is a proper subgroup of $U(n)$.

Every proper subgroup of a finite group has index at least $2$.
Therefore

$$
|L|\leq\frac{\varphi(n)}2.
$$

This proves the bound.

For an implementation that samples integers from $2$ through $n-1$
and rejects non-coprime bases, the accepted bases are uniformly
distributed over the $\varphi(n)-1$ non-identity elements of $U(n)$.
Since the identity is a liar, at most $\varphi(n)/2-1$ accepted
bases are liars. Thus the conditional probability of a liar is at most
$$
\frac{\varphi(n)/2-1}{\varphi(n)-1}<\frac12.
$$

For $r$ independent rounds, the probability of passing every round
is at most

$$
\left(\frac12\right)^r=2^{-r}.
$$

## Miller–Rabin primality test

Let $n$ be an odd integer greater than $2$.

Write

$$
n-1=2^s d, \qquad d\text{ odd}.
$$

For a base $a$ relatively prime to $n$, calculate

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

for some $j$ satisfying $0\leq j<s$.

Otherwise, the base proves that $n$ is composite.

### Why primes always pass

Suppose $n$ is prime.

By Fermat's little theorem,

$$
a^{n-1}\equiv1\pmod n.
$$

Therefore

$$
x_s=a^{2^s d}\equiv1\pmod n.
$$

If $x_0$ is not $1$, consider the first index $j$ for which

$$
x_j\equiv1\pmod n.
$$

Then $x_{j-1}$ is a square root of $1$ modulo $n$, but it is not $1$.
Since $n$ is prime, the only other possibility is

$$
x_{j-1}\equiv-1\pmod n.
$$

Thus every admissible base passes when $n$ is prime.

### Example: 341

Consider

$$
341=11\cdot31.
$$

We have

$$
340=4\cdot85.
$$

For base $a=2$,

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

### The strong-liar bound

We now prove the fundamental one-quarter bound for the Miller–Rabin
test. The proof follows Keith Conrad's treatment of the Monier–Rabin
theorem.

**Theorem.** Let $n>1$ be an odd composite integer. The proportion
of integers in

$$
\lbrace2,\ldots,n-2\rbrace
$$

that are strong liars for $n$ is strictly less than

$$
\frac14.
$$

Equivalently, more than three quarters of the admissible bases are
Miller–Rabin witnesses.

Write

$$
n-1=2^e k,
$$

where $e\geq 1$ and $k$ is odd. A base $a$ is a strong liar
precisely when

$$
a^k\equiv 1\pmod n
$$

or

$$
a^{2^i k}\equiv -1\pmod n
$$

for some $i\in\lbrace0,\ldots,e-1\rbrace$.

We first count strong liars among all integers from $1$ to
$n-1$. Let $G$ denote the number of such liars. Since neither
$1$ nor $n-1$ is a witness, the number of witnesses is unchanged
when we restrict the range to $2,\ldots,n-2$.

#### Case 1: A prime power

Suppose

$$
n=p^\alpha,
$$

where $p$ is an odd prime and $\alpha\geq 2$.

A strong liar must be invertible modulo $p^\alpha$. Its
multiplicative order therefore divides both $p^\alpha-1$ and

$$
\varphi(p^\alpha)=p^{\alpha-1}(p-1).
$$

Since $p$ does not divide $p^\alpha-1$,

$$
\gcd\bigl(p^\alpha-1,\varphi(p^\alpha)\bigr)=p-1.
$$

Hence the order divides $p-1$, and therefore

$$
a^{p-1}\equiv 1\pmod {p^\alpha}.
$$

Conversely, suppose that

$$
a^{p-1}\equiv 1\pmod {p^\alpha}.
$$

Since $p-1$ divides $p^\alpha-1=2^e k$, we have

$$
a^{2^e k}\equiv 1\pmod {p^\alpha}.
$$

Consider the Miller–Rabin power sequence

$$
a^k,\ a^{2k},\ldots,a^{2^e k} \pmod {p^\alpha}.
$$

Let $j$ be the smallest index for which

$$
a^{2^j k}\equiv 1\pmod {p^\alpha}.
$$

If $j=0$, the base passes immediately. If $j>0$, the
preceding term is a square root of $1$ modulo $p^\alpha$,
but is not congruent to $1$. For an odd prime power, the only
square roots of $1$ are $1$ and $-1$. Indeed, if
$x^2\equiv1\pmod {p^\alpha}$, then $p^\alpha$ divides
$(x-1)(x+1)$. Since the greatest common divisor of these two
factors divides $2$ and $p$ is odd, the full power
$p^\alpha$ must divide one of the factors. Thus
$x\equiv1$ or $x\equiv-1\pmod {p^\alpha}$. Consequently,

$$
a^{2^{j-1}k}\equiv -1\pmod {p^\alpha},
$$

and the base passes the Miller–Rabin test.

The strong liars are therefore exactly the solutions of

$$
a^{p-1}\equiv 1\pmod {p^\alpha}.
$$

There are exactly $p-1$ such solutions.

To see this, first take $\alpha=1$. Fermat's little theorem shows
that every non-zero residue modulo $p$ is a solution, giving
exactly $p-1$ solutions.

Now suppose the result holds for exponent $\alpha$. Every solution modulo $p^\alpha$ has exactly $p$ possible lifts modulo $p^{\alpha+1}$, of the form

$$
a'=a+cp^\alpha,
$$

where $c$ is determined modulo $p$.

Choose an integer representative $a$ of the solution
modulo $p^\alpha$, and write

$$
a^{p-1}=1+p^\alpha M.
$$

By the binomial theorem,

$$
(a+cp^\alpha)^{p-1} = a^{p-1}+(p-1)a^{p-2}cp^\alpha + \sum_{j=2}^{p-1} \binom{p-1}{j}a^{p-1-j}c^jp^{j\alpha}.
$$

Every term in the sum is divisible by $p^{2\alpha}$, and
$2\alpha\geq\alpha+1$. Hence

$$
(a+cp^\alpha)^{p-1} \equiv a^{p-1}+(p-1)a^{p-2}cp^\alpha \pmod {p^{\alpha+1}}.
$$

Thus the lift is a solution precisely when

$$
M+(p-1)a^{p-2}c\equiv 0\pmod p.
$$

Since $a$ is not divisible by $p$, the coefficient of $c$ is
invertible modulo $p$. There is therefore exactly one possible
value of $c$ modulo $p$.

Each solution has a unique lift, so induction gives exactly
$p-1$ solutions modulo $p^\alpha$.

Consequently, the proportion of strong liars in the full interval
$1,\ldots,n-1$ is

$$
\frac{p-1}{p^\alpha-1} = \frac{1}{1+p+\cdots+p^{\alpha-1}} \leq \frac{1}{p+1} \leq \frac14.
$$

Equality can occur only when

$$
p=3,\qquad \alpha=2,\qquad n=9.
$$

#### Case 2: At least two distinct prime factors

Suppose that $n$ is not a prime power.

Choose the largest integer

$$
i_0\in\lbrace0,\ldots,e-1\rbrace
$$

for which there exists an integer $a_0$ satisfying

$$
a_0^{2^{i_0}k}\equiv -1\pmod n.
$$

Such an integer exists because $i_0=0$ is possible by taking
$a_0=-1$.

Define

$$
G_n= \bigl\lbrace a\in\lbrace1,\ldots,n-1\rbrace: a^{2^{i_0}k}\equiv \pm1\pmod n \bigr\rbrace.
$$

To see that this is a subgroup, consider the homomorphism
$$
U(n)\longrightarrow U(n),\qquad a\longmapsto a^{2^{i_0}k}.
$$
The set $\lbrace1,-1\rbrace$ is a subgroup of $U(n)$, and
$G_n$ is its inverse image under this homomorphism. Thus
$G_n$ is a subgroup of $U(n)$. It contains every strong liar:

- If $a^k\equiv 1\pmod n$, then
  $a^{2^{i_0}k}\equiv 1\pmod n$.
- If $a^{2^i k}\equiv -1\pmod n$ for some admissible $i$,
  maximality of $i_0$ implies $i\leq i_0$. Repeated squaring
  then gives either $-1$ or $1$ at the index $i_0$.

Thus every strong liar belongs to $G_n$.

We next show that $G_n$ is a proper subgroup. Choose a prime
power dividing $n$ and write

$$
n=p^\alpha n',
$$

where

$$
\gcd(p,n')=1,\qquad p^\alpha>1,\qquad n'>1.
$$

By the Chinese remainder theorem, choose an integer $b$ satisfying

$$
b\equiv a_0\pmod {p^\alpha}, \qquad b\equiv 1\pmod {n'}.
$$

Since $a_0$ is invertible modulo $n$, so is $b$. Moreover,

$$
b^{2^{i_0}k}\equiv -1\pmod {p^\alpha}
$$

and

$$
b^{2^{i_0}k}\equiv 1\pmod {n'}.
$$

Since both moduli are greater than one, these congruences show that
the power is congruent to neither $1$ nor $-1$ modulo $n$.
Hence

$$
b\notin G_n.
$$

Therefore $G_n$ is a proper subgroup of the invertible residue
classes modulo $n$.

We now distinguish two possibilities.

#### Case 2a: $n$ is not a Carmichael number

Define

$$
F_n= \bigl\lbrace a\in\lbrace1,\ldots,n-1\rbrace: a^{n-1}\equiv 1\pmod n \bigr\rbrace.
$$

The set $F_n$ is a subgroup of the invertible residue classes.
Since every element of $G_n$ has its
$2^{i_0}k$-th power equal to $\pm1$, squaring gives

$$
a^{2^{i_0+1}k}\equiv 1\pmod n.
$$

The exponent $2^{i_0+1}k$ divides $n-1$, so

$$
G_n\subseteq F_n.
$$

We therefore have subgroup inclusions

$$
U(n)\supseteq F_n\supseteq G_n,
$$

where $U(n)$ denotes the group of invertible residue classes
modulo $n$.

Both inclusions are strict.

The first is strict because $n$ is not a Carmichael number:
by definition, at least one invertible residue class fails
Fermat's congruence.

The second is strict because the element $b$ constructed above
belongs to $F_n$: its relevant power is $-1$ modulo
$p^\alpha$ and $1$ modulo $n'$, so its square is
congruent to $1$ modulo both factors. However, $b$ does not
belong to $G_n$.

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

#### Case 2b: $n$ is a Carmichael number

By Korselt's criterion, a Carmichael number is squarefree.
It cannot have exactly two distinct prime factors. Indeed, if
$n=pq$ with distinct primes $p,q$, Korselt's criterion
would give
$$
p-1\mid pq-1,\qquad q-1\mid pq-1.
$$
Reducing the first divisibility relation modulo $p-1$ gives
$p-1\mid q-1$. The second gives $q-1\mid p-1$.
Hence $p-1=q-1$, contradicting $p\ne q$.
Therefore a Carmichael number has at least three distinct prime
factors. Write

$$
n=p_1p_2\cdots p_r, \qquad r\geq 3,
$$

where the primes are distinct.

Define

$$
H_n= \bigl\lbrace a\in U(n): a^{2^{i_0}k}\equiv \pm1 \pmod {p_\ell} \text{ for every }\ell \bigr\rbrace.
$$

Under the Chinese remainder theorem identification
$$
U(n)\cong\prod_{\ell=1}^{r}U(p_\ell),
$$
the componentwise power map
$$
U(n)\longrightarrow\prod_{\ell=1}^{r}U(p_\ell),
\qquad
a\longmapsto (a^{2^{i_0}k}\bmod p_\ell)_{\ell=1}^{r}
$$
is a homomorphism. The set of elements whose image has each
component equal to either $1$ or $-1$ is the inverse image of
the subgroup $\{\pm1\}^{r}$. Thus $H_n$ is a subgroup of
$U(n)$. Moreover,
$$
U(n)\supseteq H_n\supseteq G_n.
$$

Consider the homomorphism

$$
f:H_n\longrightarrow \lbrace\pm1\rbrace^r
$$

defined by

$$
f(a)= \left( a^{2^{i_0}k}\bmod p_1, \ldots, a^{2^{i_0}k}\bmod p_r \right).
$$

We claim that this homomorphism is surjective.

By symmetry, it suffices to obtain the sign vector

$$
(-1,1,\ldots,1).
$$

The Chinese remainder theorem gives an integer $b$ satisfying

$$
b\equiv a_0\pmod {p_1}
$$

and

$$
b\equiv 1\pmod {p_\ell} \qquad (\ell\geq 2).
$$

Since

$$
a_0^{2^{i_0}k}\equiv -1\pmod n,
$$

we obtain

$$
b^{2^{i_0}k}\equiv -1 \pmod {p_1}
$$

and

$$
b^{2^{i_0}k}\equiv 1 \pmod {p_\ell} \qquad (\ell\geq 2).
$$

Thus the required sign vector belongs to the image. The sign
vectors with a single negative component generate
$\lbrace\pm1\rbrace^r$, proving surjectivity.

It follows that

$$
|f(H_n)|=2^r.
$$

On the other hand, every element of $G_n$ has the same sign
modulo every prime-power component. Hence

$$
f(G_n)= \lbrace(1,\ldots,1),(-1,\ldots,-1)\rbrace,
$$

which has order two.

Let
$$
D=\lbrace(1,\ldots,1),(-1,\ldots,-1)\rbrace \subseteq\lbrace\pm1\rbrace^r.
$$
By the Chinese remainder theorem, an element of $H_n$ has
its $2^{i_0}k$-th power congruent to $1$ modulo every
prime-power factor of $n$ if and only if that power is
congruent to $1$ modulo $n$. The same statement holds
with $-1$ in place of $1$. Consequently,
$$
G_n=f^{-1}(D).
$$
In particular, the restriction of $f$ to $G_n$ has image
exactly $D$ and kernel equal to the kernel of $f$.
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

Since $H_n\subseteq U(n)$, we conclude that

$$
\frac{\varphi(n)}{|G_n|}\geq 4.
$$

#### Completing the counting argument

In both cases where $n$ has at least two distinct prime factors,
we have proved

$$
\frac{\varphi(n)}{|G_n|}\geq 4.
$$

Since $n$ is composite,

$$
\varphi(n)<n-1.
$$

All strong liars belong to $G_n$. Therefore

$$
\frac{\left|\lbrace a\in\lbrace1,\ldots,n-1\rbrace: a\text{ is a strong liar}\rbrace\right|}{n-1} \leq \frac{|G_n|}{n-1} < \frac{|G_n|}{\varphi(n)} \leq \frac14.
$$

Together with the prime-power case, this proves that the proportion
of strong liars in the full interval is at most one quarter.

Finally, let $W$ be the number of Miller–Rabin witnesses in
$1,\ldots,n-1$. We have

$$
\frac{W}{n-1}\geq\frac34.
$$

The integers $1$ and $n-1$ are always nonwitnesses, so all
witnesses lie in $2,\ldots,n-2$. The number of witnesses in this
smaller interval is therefore still $W$. Hence

$$
\frac{W}{n-3} > \frac{W}{n-1} \geq \frac34.
$$

Thus the proportion of strong liars among the admissible bases is
strictly less than one quarter, as claimed.

**Corollary (probabilistic error bound).** If each round independently
chooses a uniformly random base from $2,\ldots,n-2$, then for an
odd composite integer the probability that all $r$ rounds accept
is bounded by

$$
\boxed{ \Pr(\text{false acceptance})<4^{-r}. }
$$

The conventional statement uses the non-strict upper bound $4^{-r}$.

**Proof status:** The one-quarter bound has now been proved in full.
The argument covers prime powers, non-Carmichael composites and
Carmichael numbers. The exceptional equality in the full interval
occurs at $n=9$, but the admissible interval contains no strong
liars in that case, so the theorem for the actual test remains
strict.

**Reference:** Keith Conrad, *The Miller–Rabin Test*, Section 5,
Theorem 2.9 and its proof. The proof is based on the Monier–Rabin
bound.
## Comparison of the primality tests

| Test | Main mathematical tool | Error bound per round |
|---|---|---:|
| Fermat | Fermat's little theorem | No universal bound of this form |
| Solovay–Strassen | Jacobi symbol and Euler's criterion | $1/2$ |
| Miller–Rabin | Repeated squaring and element orders | $1/4$ |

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

## References and related documentation

- Keith Conrad, *The Miller–Rabin Test*, especially Section 5,
  Theorem 2.9, for the one-quarter bound.
- G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*.
- Richard Crandall and Carl Pomerance, *Prime Numbers: A Computational Perspective*.

Related implementation documentation:

- [Primality algorithms](primality.md).
- [Quadratic reciprocity](quadratic_reciprocity.md).
- [Legendre symbol](legendre.md).
- [Jacobi symbol](jacobi.md).
- [Elementary number theory](elementary_number_theory.md).
