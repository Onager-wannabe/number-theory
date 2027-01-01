# Exercise 1: The Ring of Integers of Q(√3)

## Problem

Let

$$
K=\mathbb Q(\sqrt3).
$$

1. Determine the ring of integers $\mathcal O_K$.
2. Determine the field discriminant.
3. Find a fundamental unit and determine its norm.
4. Determine whether a unit of norm $-1$ exists.
5. Given that the narrow class number is $h^+=2$, determine the ordinary class number.

This is an original exercise inspired by algebraic number theory. It is not a quotation from a textbook.

## 1. Determine the ring of integers

Every element of $K$ has the form

$$
\alpha=a+b\sqrt3,\qquad a,b\in\mathbb Q.
$$

An algebraic integer has integral trace and norm. Also, the square of the difference between its conjugates is a rational algebraic integer, hence an integer. Therefore

$$
2a\in\mathbb Z,\qquad a^2-3b^2\in\mathbb Z,\qquad 12b^2\in\mathbb Z.
$$

Put $m=2a$ and $n=2b$. Then $m\in\mathbb Z$ and $3n^2\in\mathbb Z$. Writing $n=r/s$ in lowest terms shows that $s^2$ divides $3$, so $s=1$. Thus $n\in\mathbb Z$.

The norm condition gives

$$
m^2-3n^2\equiv0\pmod4.
$$

The square residues modulo $4$ are $0$ and $1$. If $n$ were odd, then $3n^2\equiv3\pmod4$, which is impossible for a square $m^2$. Thus $n$ is even, and the congruence then forces $m$ to be even.

Consequently $a,b\in\mathbb Z$. Every algebraic integer in $K$ therefore belongs to $\mathbb Z[\sqrt3]$.

Conversely, every $x+y\sqrt3$, with $x,y\in\mathbb Z$, satisfies the monic polynomial

$$
X^2-2xX+(x^2-3y^2)\in\mathbb Z[X].
$$

It is therefore an algebraic integer. We conclude that

$$
\boxed{\mathcal O_K=\mathbb Z[\sqrt3].}
$$

The integral basis is $\{1,\sqrt3\}$.

## 2. Field discriminant

The discriminant of the integral basis is

$$
D_K=
\det\begin{pmatrix}
1&\sqrt3\\
1&-\sqrt3
\end{pmatrix}^{\!2}
=12.
$$

Hence

$$
\boxed{D_K=12.}
$$

## 3. Fundamental unit

For $\alpha=x+y\sqrt3$, its norm is

$$
N(\alpha)=x^2-3y^2.
$$

An algebraic integer is a unit precisely when its norm is $1$ or $-1$.

The element $\varepsilon=2+\sqrt3$ has norm

$$
N(\varepsilon)=4-3=1.
$$

Consider a unit whose positive real value is greater than $1$. Its conjugate has absolute value equal to the reciprocal of that value. Changing its sign if necessary, it can be written as $x+y\sqrt3$ with $x,y>0$.

If $y=1$, the equation $x^2-3y^2=\pm1$ gives $x=2$ as the first positive integral solution. If $y\geq2$, then $x^2=3y^2\pm1\geq11$, so $x\geq4$. Such a unit is larger than $2+\sqrt3$.

Thus no positive unit lies strictly between $1$ and $2+\sqrt3$. It follows that

$$
\boxed{\mathcal O_K^\times=\{\pm(2+\sqrt3)^n:n\in\mathbb Z\}.}
$$

## 4. Units of norm -1

A unit of norm $-1$ would give integers $x,y$ satisfying

$$
x^2-3y^2=-1.
$$

Modulo $3$, this becomes

$$
x^2\equiv2\pmod3.
$$

But the only square residues modulo $3$ are $0$ and $1$. Therefore no unit of norm $-1$ exists.

## 5. Ordinary class number

For a real quadratic field with no unit of norm $-1$, the narrow and ordinary class numbers satisfy

$$
h^+=2h.
$$

Given $h^+=2$, we obtain

$$
\boxed{h=1.}
$$

## 6. Verification with the Number Theory Library

Run the accompanying script from the repository root:

~~~bash
python exercises/quadratic_fields/01_ring_of_integers_qsqrt3.py
~~~

The library returns a symbolic integral-basis description. For this field the basis is $\{1,\sqrt3\}$, giving $\mathcal O_K=\mathbb Z[\sqrt3]$.

The script also checks representative integral and non-integral elements, the fundamental unit and its norm, reduction cycles, and both class numbers.

These computations verify implementation results; they do not replace the mathematical proof above.

## 7. Results

$$
\boxed{
\begin{aligned}
\mathcal O_K&=\mathbb Z[\sqrt3],\\
D_K&=12,\\
\varepsilon&=2+\sqrt3,\\
N(\varepsilon)&=1,\\
h^+&=2,\\
h&=1.
\end{aligned}
}
$$
