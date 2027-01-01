# Exercise 3: Prime Ideal Norms in Q(√3)

This is an original exercise inspired by standard topics in algebraic
number theory. It is not a quotation from a textbook.

## 1. Setting

Let

$$
K=\mathbb Q(\sqrt3),\qquad \mathcal O_K=\mathbb Z[\sqrt3].
$$

The integral basis is $(1,\sqrt3)$ and the field discriminant is $12$.

For a non-zero integral ideal $I$ of $\mathcal O_K$, its absolute norm is

$$
N(I)=|\mathcal O_K/I|.
$$

In the lattice representation used by the library, an ideal has the form

$$
I=\mathbb Z a+\mathbb Z(b+c\sqrt3),
$$

where $a,c>0$ and $0\leq b<a$. Its norm is

$$
N(I)=ac.
$$

## 2. Theory

For a rational prime $p$, the principal ideal $(p)=p\mathcal O_K$
has norm

$$
N((p))=p^2.
$$

The factorisation of $(p)$ depends on the splitting type of $p$.

### Split primes

If $p$ splits, then

$$
(p)=\mathfrak p_1\mathfrak p_2,
$$

where the two prime ideals are distinct and

$$
N(\mathfrak p_1)=N(\mathfrak p_2)=p.
$$

### Inert primes

If $p$ is inert, then $(p)$ remains prime:

$$
(p)=\mathfrak p.
$$

In this case,

$$
N(\mathfrak p)=p^2.
$$

### Ramified primes

If $p$ ramifies, then

$$
(p)=\mathfrak p^2,
$$

where

$$
N(\mathfrak p)=p.
$$

These three cases are compatible with multiplicativity of the ideal norm:

$$
N(IJ)=N(I)N(J).
$$

Consequently, in every case,

$$
N((p))=p^2.
$$

## 3. Problems

Use the primes $2,3,5,11$.

1. Determine the splitting type of each prime in $K$.
2. Factor each principal ideal $(p)$ into prime ideals.
3. Compute the norm of every prime ideal appearing in the factorisation.
4. Verify that the product of the prime ideal norms, with their exponents, is $p^2$.
5. Explain why the norm of $(p)$ is always $p^2$, even though the norms of the prime ideals above $p$ differ.

## 4. Theoretical solution

The splitting types are:

| Prime | Splitting type | Factorisation |
|---:|---|---|
| 2 | Ramified | $(2)=\mathfrak p_2^2$ |
| 3 | Ramified | $(3)=\mathfrak p_3^2$ |
| 5 | Inert | $(5)$ is prime |
| 11 | Split | $(11)=\mathfrak p_{11,1}\mathfrak p_{11,2}$ |

The prime ideals can be written as follows:

$$
\mathfrak p_2=(2,1+\sqrt3),\qquad N(\mathfrak p_2)=2.
$$

$$
\mathfrak p_3=(3,\sqrt3),\qquad N(\mathfrak p_3)=3.
$$

$$
\mathfrak p_5=(5),\qquad N(\mathfrak p_5)=25.
$$

$$
\mathfrak p_{11,1}=(11,\sqrt3-5),\qquad
\mathfrak p_{11,2}=(11,\sqrt3+5).
$$

Both prime ideals above $11$ have norm $11$.

Thus the norm calculations are

$$
N((2))=2^2=4,\qquad N((3))=3^2=9.
$$

$$
N((5))=25,\qquad N((11))=11\cdot11=121.
$$

## 5. Python verification

The accompanying script constructs the prime ideals using the library,
checks their norms, reconstructs each principal ideal by ideal
multiplication, and verifies norm multiplicativity for these
factorisations.

## 6. Further questions

1. Why does an inert prime ideal have norm $p^2$ rather than $p$?
2. How does the degree of the residue field extension explain the norm?
3. Which primes ramify in this quadratic field, and how is this related
   to the field discriminant?
4. Can you formulate the corresponding norm rule for a number field
   of degree $n$?

