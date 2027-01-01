# Exercise 6 – Units, Associates and Generators of Principal Ideals

## 1. Problem

Let

$$
K=\mathbb Q(\sqrt5),\qquad
\mathcal O_K=\mathbb Z[\ω],\qquad
\ω=\frac{1+\sqrt5}{2}.
$$

Recall that $\ω$ is a fundamental unit and that

$$
\ω^2=\ω+1,\qquad N_{K/\mathbb Q}(\ω)=-1.
$$

Consider the algebraic integer

$$
\alpha=2+\ω.
$$

1. Show that $\ω$ is a unit and determine its inverse.
2. Compute $\ω\alpha$ in the integral basis $(1,\ω)$.
3. Prove that $(\ω\alpha)=(\alpha)$.
4. Compute the algebraic norms of $\alpha$ and $\ω\alpha$.
5. Explain why two non-zero elements generate the same principal ideal if and only if they differ by multiplication by a unit.

## 2. Theoretical solution

From $\ω^2=\ω+1$, we obtain

$$
\ω(\ω-1)=\ω^2-\ω=1.
$$

Thus $\ω$ is a unit, with inverse

$$
\ω^{-1}=\ω-1.
$$

Multiplication gives

$$
\ω\alpha=\ω(2+\ω)
=2\ω+\ω^2
=1+3\ω.
$$

Since $\ω$ is a unit, multiplication by $\ω$ does not change the principal ideal:

$$
(\ω\alpha)=(\alpha).
$$

The norm of $\alpha$ is

$$
N(2+\ω)=2^2+2\cdot1-1^2=5.
$$

By multiplicativity of the field norm,

$$
N(\ω\alpha)=N(\ω)N(\alpha)=-5.
$$

The absolute norms therefore agree:

$$
|N(\alpha)|=|N(\ω\alpha)|=5.
$$

### Associates and principal ideals

Let $R$ be an integral domain and let $\alpha,\beta$ be non-zero elements of $R$.

If $\beta=u\alpha$ for a unit $u$, then $(\beta)=(\alpha)$ because multiplication by a unit does not change the generated ideal.

Conversely, suppose $(\alpha)=(\beta)$. Then there exist $r,s\in R$ such that

$$
\beta=r\alpha,\qquad \alpha=s\beta.
$$

Substitution gives $\alpha=sr\alpha$. Since $\alpha\ne0$ and $R$ is an integral domain, $sr=1$. Hence $r$ is a unit and $\beta=r\alpha$.

Thus two non-zero elements generate the same principal ideal precisely when they are associates.

## 3. Python verification

The accompanying Python program uses integral-basis coordinates. It verifies:

- the fundamental unit and its inverse;
- multiplication in the integral basis;
- the algebraic norms;
- equality of the two principal ideals by comparing their HNF representations;
- equality of their ideal norms.

## 4. Further questions

1. What happens to the principal ideal when a generator is multiplied by $-1$?
2. Can two generators of the same principal ideal have algebraic norms with opposite signs?
3. Why is equality of ideal norms alone insufficient to establish equality of ideals?
4. How does the associate relation simplify the classification of generators of principal ideals?
