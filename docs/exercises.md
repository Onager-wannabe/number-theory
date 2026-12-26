# Number Theory Exercises and Study Log

## 1. Purpose

This document records the mathematical exercises studied alongside
the Number Theory Library. It preserves solutions, proof techniques,
important observations, corrections and the point at which study
was paused.

The exercises are separate from implementation milestones. A topic
may be studied mathematically before it is implemented in the library,
and an implementation may exist before all its theory has been
studied in depth.

## 2. Main textbook

The current exercise work is based on:

- Ian Stewart and David Tall, *Algebraic Number Theory*.
- Chapter 1: **Algebraic background**.

The recorded work covers exercises 1.1, 1.2, 1.5 and 1.6.
No completion is assumed for exercises not listed here.

## 3. Chapter 1 — Algebraic background

### Exercise 1.1 — Integral domains and fields

**Main result:** Every finite integral domain is a field.

**Argument:** Let $$D$$ be a finite integral domain and let
$$a\in D$$ be non-zero. Consider multiplication by $$a$$,

$$
m_a:D\longrightarrow D,\qquad x\longmapsto ax.
$$

Because $$D$$ has no zero divisors, this map is injective.
An injective map from a finite set to itself is surjective.
Consequently, $$1$$ lies in its image, so there exists $$b\in D$$
such that $$ab=1$$. Every non-zero element therefore has a
multiplicative inverse, and $$D$$ is a field.

**Why finiteness matters:** The statement is false without the
finiteness assumption. The integers $$\mathbb Z$$ form an integral
domain but not a field. Multiplication by $$2$$ is injective on
$$\mathbb Z$$, but it is not surjective.

**Key technique:** Use injectivity, finiteness and surjectivity to
prove the existence of inverses.

### Exercise 1.2 — Factorisation and irreducibility

The exercise considered the following polynomials.

#### (a) $$x^2+3$$

The polynomial has no rational root. Since it has degree two,
it is irreducible over $$\mathbb Q$$.

It is primitive over $$\mathbb Z$$, so Gauss's lemma also gives
irreducibility over $$\mathbb Z$$.

#### (b) $$x^2-169$$

This polynomial factors as

$$
x^2-169=(x-13)(x+13).
$$

It is therefore reducible.

#### (c) $$x^3+x^2+x+1$$

Grouping terms gives

$$
x^3+x^2+x+1=(x+1)(x^2+1).
$$

It is reducible over $$\mathbb Z$$ and over $$\mathbb Q$$.

#### (d) $$x^3+2x^2+3x+4$$

Reducing modulo $$3$$ gives

$$
x^3+2x^2+1.
$$

This cubic has no roots in $$\mathbb F_3$$. A cubic over a field
is irreducible if and only if it has no root in that field.
The reduction is therefore irreducible over $$\mathbb F_3$$.

The original polynomial is primitive, so the reduction criterion
and Gauss's lemma imply that it is irreducible over $$\mathbb Q$$
and over $$\mathbb Z$$.

**Important concepts**

A polynomial in $$\mathbb Z[x]$$ is primitive if the greatest
common divisor of its coefficients is $$1$$.

Gauss's lemma states, in particular, that the product of primitive
integer polynomials is primitive, and that a primitive polynomial
is irreducible over $$\mathbb Z$$ if and only if it is irreducible
over $$\mathbb Q$$.

Reduction modulo a prime can establish irreducibility over
$$\mathbb Q$$, provided the polynomial is primitive and its
reduction retains the same degree.

### Exercise 1.5 — Minimal polynomials

The exercise concerned algebraic numbers defined using complex
numbers and roots of unity.

#### (a) $$\alpha=(1+i)/\sqrt{2}$$

Squaring gives

$$
\alpha^2=i,\qquad \alpha^4=-1.
$$

Thus $$\alpha$$ is a root of

$$
x^4+1.
$$

This polynomial is irreducible over $$\mathbb Q$$. One way to
apply Eisenstein's criterion is to translate the variable:

$$
(x+1)^4+1=x^4+4x^3+6x^2+4x+2.
$$

Every non-leading coefficient is divisible by $$2$$, while the
constant term is not divisible by $$4$$. Eisenstein's criterion
therefore proves irreducibility.

The minimal polynomial is $$x^4+1$$.

#### (b) $$\alpha=\sqrt{2}+i$$

The relation

$$
\alpha^4-2\alpha^2+9=0
$$

shows that $$\alpha$$ is a root of $$x^4-2x^2+9$$.

To establish that this is the minimal polynomial, recover the
generators of the field:

$$
\sqrt{2}=\frac{\alpha^2+3}{2\alpha},
\qquad
i=\alpha-\sqrt{2}.
$$

Thus

$$
\mathbb Q(\alpha)=\mathbb Q(\sqrt{2},i).
$$

The latter field has degree $$4$$ over $$\mathbb Q$$, since
$$\mathbb Q(\sqrt{2})$$ has degree $$2$$ and adjoining $$i$$
gives another quadratic extension.

The minimal polynomial is therefore

$$
x^4-2x^2+9.
$$

#### (c) $$\alpha=\zeta_3+2$$

For a primitive cube root of unity,

$$
\zeta_3^2+\zeta_3+1=0.
$$

Substituting $$\zeta_3=\alpha-2$$ gives

$$
\alpha^2-3\alpha+3=0.
$$

The discriminant is $$-3$$, so the polynomial has no rational
root and is irreducible over $$\mathbb Q$$.

The minimal polynomial is

$$
x^2-3x+3.
$$

**Key techniques**

- Find a polynomial equation satisfied by the element.
- Prove irreducibility or determine the degree of the generated
  field.
- Where useful, recover the original field generators from the
  element to establish the degree.
- A polynomial equation alone does not establish that the polynomial
  is minimal.

**Connection to the library:** The library currently has exact
quadratic and cyclotomic field arithmetic, but does not yet provide
a general minimal-polynomial algorithm for arbitrary algebraic
elements.

### Exercise 1.6 — Degrees of field extensions

#### (a) $$\mathbb Q(\sqrt{7}):\mathbb Q$$

Since $$7$$ is not a square in $$\mathbb Q$$, the polynomial
$$x^2-7$$ is irreducible over $$\mathbb Q$$. Hence

$$
[\mathbb Q(\sqrt{7}):\mathbb Q]=2.
$$

#### (b) $$\mathbb C(\sqrt{7}):\mathbb C$$

Since $$\sqrt{7}\in\mathbb C$$, adjoining it does not enlarge
the field:

$$
\mathbb C(\sqrt{7})=\mathbb C.
$$

The extension degree is $$1$$.

#### (c) $$\mathbb Q(\sqrt{5},\sqrt{7},\sqrt{35}):\mathbb Q$$

The third generator is dependent on the first two:

$$
\sqrt{35}=\sqrt{5}\sqrt{7}.
$$

The field is therefore

$$
\mathbb Q(\sqrt{5},\sqrt{7}).
$$

The two quadratic extensions are distinct, and the degree is $$4$$.
A basis is

$$
\{1,\sqrt{5},\sqrt{7},\sqrt{35}\}.
$$

Thus

$$
[\mathbb Q(\sqrt{5},\sqrt{7},\sqrt{35}):\mathbb Q]=4.
$$

#### (d) $$\mathbb R(\theta):\mathbb R$$, where
$$\theta^3-7\theta+6=0$$ and $$\theta\in\mathbb R$$

The polynomial factors as

$$
x^3-7x+6=(x-1)(x-2)(x+3).
$$

All its roots are real. In particular, the stated assumption
$$\theta\in\mathbb R$$ already implies that adjoining $$\theta$$
does not enlarge $$\mathbb R$$:

$$
\mathbb R(\theta)=\mathbb R.
$$

The extension degree is $$1$$.

**Important correction:** The condition $$\theta\in\mathbb R$$
must not be confused with $$\theta\notin\mathbb R$$. Factoring
the polynomial makes the real roots explicit. Checking the roots
is essential before determining the extension.

#### (e) $$\mathbb Q(\pi):\mathbb Q$$

The number $$\pi$$ is transcendental over $$\mathbb Q$$.
Consequently, $$\mathbb Q(\pi)$$ is not a finite algebraic
extension of $$\mathbb Q$$, and

$$
[\mathbb Q(\pi):\mathbb Q]=\infty.
$$

## 4. Concepts and techniques covered so far

The completed exercises have involved:

- Integral domains and fields.
- Injective and surjective maps on finite sets.
- Polynomial factorisation and irreducibility.
- Primitive polynomials and Gauss's lemma.
- Reduction modulo a prime.
- Eisenstein's irreducibility criterion.
- Algebraic numbers and minimal polynomials.
- Degree of a field extension.
- Field generators and bases.
- Transcendental numbers.
- The distinction between an element already in a field and
  a genuinely new field extension.

## 5. Relationship to the library

The exercise work and the implementation project reinforce one
another.

- Irreducibility of cyclotomic polynomials underpins the degree
  formula for cyclotomic fields.
- Minimal polynomials describe algebraic elements and are a
  possible future library feature.
- Field extensions and bases provide the mathematical framework
  for quadratic and cyclotomic field representations.
- Conjugates, trace and norm connect the current field arithmetic
  to more advanced algebraic number theory.
- Gauss's lemma and modular irreducibility tests are useful
  mathematical foundations for exact polynomial algorithms.

The library should not be treated as a substitute for proving
the mathematical results in the exercises.

## 6. Study status and continuation point

**Last recorded study session:** Chapter 1, Exercise 1.6.

**Completed:** Exercises 1.1, 1.2, 1.5 and 1.6, as recorded above.

**Paused:** Exercise work was paused while development of the
Number Theory Library resumed, specifically to complete conjugates,
trace and norm for cyclotomic fields.

**Continuation:** Resume with the next exercise in Stewart and Tall,
Chapter 1, after checking the exact exercise statement in the
textbook. Do not infer or invent the contents of exercises that
have not yet been recorded.

## 7. How to maintain this document

For each new exercise, record:

1. The exercise number and its mathematical topic.
2. The exact statement, or a faithful concise description.
3. Definitions and results needed.
4. The solution with enough reasoning to be independently checked.
5. Alternative methods or useful observations.
6. Errors, corrections or conceptual difficulties worth remembering.
7. Connections to existing or planned library functionality.

Distinguish clearly between a result proved in the exercise,
a result quoted from a theorem, and an observation made during
discussion.

## Exercise 1.7 — An infinite algebraic extension

**Problem.** Let

$$
K=\mathbb{Q}\left(e^{2\pi i/n}:n=1,2,\ldots\right).
$$

Show that $$K$$ is an algebraic extension of $$\mathbb{Q}$$, but that

$$
[K:\mathbb{Q}]=\infty.
$$

### Solution

Write

$$
\zeta_n=e^{2\pi i/n}.
$$

**1. The extension is algebraic.**

For every positive integer $$n$$, the element $$\zeta_n$$ satisfies

$$
\zeta_n^n-1=0.
$$

Thus every generator $$\zeta_n$$ is algebraic over $$\mathbb{Q}$$.

Every element $$\alpha\in K$$ belongs to a field generated by finitely many of these generators, say

$$
\mathbb{Q}(\zeta_{n_1},\ldots,\zeta_{n_r}).
$$

A field generated by finitely many algebraic elements is a finite extension, and hence an algebraic extension, of $$\mathbb{Q}$$. Consequently, every element of $$K$$ is algebraic over $$\mathbb{Q}$$.

Therefore,

$$
K/\mathbb{Q}\text{ is algebraic}.
$$

**2. The extension has infinite degree.**

Let $$p$$ be prime. The $$p$$-th cyclotomic polynomial is

$$
\Phi_p(t)=t^{p-1}+t^{p-2}+\cdots+t+1.
$$

It is the minimal polynomial of $$\zeta_p$$ over $$\mathbb{Q}$$. To prove irreducibility, consider the substitution $$t\mapsto t+1$$:

$$
\Phi_p(t+1)
=\frac{(t+1)^p-1}{t}
=\sum_{k=1}^{p}\binom{p}{k}t^{k-1}.
$$

Every coefficient except the leading coefficient is divisible by $$p$$, whereas the constant coefficient is $$p$$, which is not divisible by $$p^2$$. Eisenstein's criterion therefore proves that $$\Phi_p(t+1)$$, and hence $$\Phi_p(t)$$, is irreducible over $$\mathbb{Q}$$.

It follows that

$$
[\mathbb{Q}(\zeta_p):\mathbb{Q}]=p-1.
$$

Since $$\mathbb{Q}(\zeta_p)\subseteq K$$, the tower law gives

$$
[K:\mathbb{Q}]
=
[K:\mathbb{Q}(\zeta_p)]
[\mathbb{Q}(\zeta_p):\mathbb{Q}]
\geq p-1.
$$

If $$K/\mathbb{Q}$$ had finite degree, this inequality would hold with a fixed finite upper bound for every prime $$p$$. But the primes are unbounded, so $$p-1$$ can be arbitrarily large.

This is a contradiction. Hence

$$
\boxed{[K:\mathbb{Q}]=\infty.}
$$

The extension is therefore algebraic but not finite.

### Observations and corrections

- The general degree formula for cyclotomic fields is

  $$
  [\mathbb{Q}(\zeta_n):\mathbb{Q}]
  =\varphi(n)
  =n\prod_{p\mid n}\left(1-\frac{1}{p}\right),
  $$

  where the product is over the distinct prime divisors of $$n$$.

- For the proof of infinite degree, it is sufficient to consider prime indices $$p$$, for which the degree is particularly simple: $$p-1$$.

- The fact that the degrees of subfields are unbounded must be connected explicitly to the degree of $$K$$. If $$K/\mathbb{Q}$$ were finite, the tower law would bound the degree of every intermediate field by $$[K:\mathbb{Q}]$$.

- This example shows that an algebraic extension need not be a finite extension.
