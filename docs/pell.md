# Pell equations and continued fractions

## 1. Introduction

A Pell equation is an equation of the form

$$
x^2-Dy^2=1,
$$

where D is a positive non-square integer and x and y are positive integers.

The equation always has a non-trivial positive integer solution. Its solutions are closely connected to the periodic continued fraction expansion of the square root of D.

This module provides:

- The continued fraction expansion of the square root of D.
- The fundamental positive solution of Pell's equation.
- Generation of successive positive solutions.

Generalised Pell equations with other right-hand sides are outside the current scope.

## 2. Continued fractions

Every irrational real number has an infinite simple continued fraction expansion. For a positive non-square integer D,

$$
\sqrt D=[a_0;a_1,a_2,\ldots],
$$

where

$$
a_0=\lfloor\sqrt D\rfloor.
$$

The expansion is periodic after its initial coefficient:

$$
\sqrt D=[a_0;\overline{a_1,\ldots,a_L}].
$$

Here L denotes the length of the period.

### 2.1 Computing the period

The standard recurrence uses integer sequences $m_n$, $d_n$ and $a_n$, initially

$$
m_0=0,\qquad d_0=1,\qquad a_0=\lfloor\sqrt D\rfloor.
$$

For each subsequent index,

$$
m_{n+1}=d_na_n-m_n,
$$

$$
d_{n+1}=\frac{D-m_{n+1}^2}{d_n},
$$

and

$$
a_{n+1}=
\left\lfloor\frac{a_0+m_{n+1}}{d_{n+1}}\right\rfloor.
$$

The period is complete when the coefficient $2a_0$ is reached.

The recurrence uses exact integer arithmetic. The division defining $d_{n+1}$ is exact.

### 2.2 Example

For D=23, the expansion is

$$
\sqrt{23}=[4;\overline{1,3,1,8}].
$$

Thus $a_0=4$ and the period length is $L=4$.

## 3. Convergents

The convergents of a continued fraction are rational approximations obtained by truncating its expansion.

Write the convergents as $p_n/q_n$. They satisfy

$$
p_{-2}=0,\qquad p_{-1}=1,
$$

$$
q_{-2}=1,\qquad q_{-1}=0,
$$

and the recurrences

$$
p_n=a_np_{n-1}+p_{n-2},
$$

$$
q_n=a_nq_{n-1}+q_{n-2}.
$$

An important identity is

$$
p_nq_{n-1}-p_{n-1}q_n=(-1)^{n-1}.
$$

It follows by induction from the recurrence. In particular, every convergent is in lowest terms.

## 4. The fundamental solution

The fundamental solution is the positive integer solution $(x_1,y_1)$ of

$$
x^2-Dy^2=1
$$

with the smallest possible positive value of x.

**Theorem.** Let D be a positive non-square integer, and let L be the period length of the continued fraction of the square root of D. The fundamental solution is obtained from the convergent p_n/q_n, where

$$
n=
\begin{cases}
L-1,&L\text{ even},\\
2L-1,&L\text{ odd}.
\end{cases}
$$

Consequently,

$$
x_1=p_n,\qquad y_1=q_n.
$$

### 4.1 Proof of the fundamental-solution theorem

We first establish a norm identity for the convergents.

Write the complete quotients of $\sqrt D$ as

$$
\alpha_k=\frac{\sqrt D+P_k}{Q_k},
$$

where $P_0=0$, $Q_0=1$, and

$$
P_{k+1}=a_kQ_k-P_k,\qquad
Q_{k+1}=\frac{D-P_{k+1}^2}{Q_k}.
$$

Here $a_k=\lfloor\alpha_k\rfloor$. The convergents satisfy the recurrences given above.

The continued-fraction identity

$$
\sqrt D=
\frac{p_k\alpha_{k+1}+p_{k-1}}
{q_k\alpha_{k+1}+q_{k-1}}
$$

follows by iterating the continued-fraction expansion. Rearranging and using the determinant identity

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

The recurrences also give

$$
p_k=P_{k+1}q_k+Q_{k+1}q_{k-1}.
$$

This follows by induction from the defining recurrences for the complete quotients and convergents. Since
$Q_{k+1}\alpha_{k+1}=\sqrt D+P_{k+1}$, we obtain

$$
p_k+\sqrt Dq_k
=
Q_{k+1}(q_k\alpha_{k+1}+q_{k-1}).
$$

Multiplying the two identities yields the norm formula

$$
p_k^2-Dq_k^2=(-1)^{k-1}Q_{k+1}.
$$

**Lemma.** For every positive integer $r$,

$$
Q_r=1\quad\Longleftrightarrow\quad L\mid r.
$$

**Proof.** The complete quotients after the initial term are reduced quadratic surds. Their parameters satisfy

$$
0\leq P_r<\sqrt D<P_r+Q_r.
$$

If $Q_r=1$, these inequalities imply $P_r=\lfloor\sqrt D\rfloor=a_0$. Thus the state is $(P_r,Q_r)=(a_0,1)$.

This state occurs at $r=L$. If it occurs at another positive index $r$, the deterministic complete-quotient recurrence produces the same subsequent coefficient sequence from both indices. Therefore $|r-L|$ is a period of the purely periodic coefficient sequence. Since its minimal period is $L$, we obtain $L\mid(r-L)$, and hence $L\mid r$.

Conversely, periodicity implies that the state $(a_0,1)$ recurs at every positive multiple of $L$. Thus $Q_r=1$ if and only if $L\mid r$.

We now determine the first convergent with norm $+1$. Taking $k=jL-1$ in the norm formula gives

$$
p_{jL-1}^2-Dq_{jL-1}^2=(-1)^{jL-2}.
$$

If $L$ is even, $j=1$ gives norm $+1$, so

$$
p_{L-1}^2-Dq_{L-1}^2=1.
$$

If $L$ is odd, $j=1$ gives norm $-1$, whereas $j=2$ gives norm $+1$:

$$
p_{2L-1}^2-Dq_{2L-1}^2=1.
$$

It remains to prove minimality.

Suppose that positive integers $x,y$ satisfy $x^2-Dy^2=1$. Any common divisor of $x$ and $y$ must divide $1$, so $\gcd(x,y)=1$. Moreover,

$$
\frac xy>\sqrt D>a_0.
$$

Since $D>1$, this implies $\sqrt D+x/y>2$. Consequently,

$$
\left|\sqrt D-\frac xy\right|
=
\frac{1}{y^2(\sqrt D+x/y)}
<
\frac{1}{2y^2}.
$$

By Legendre's criterion, the reduced fraction $x/y$ must therefore be a convergent $p_k/q_k$ of $\sqrt D$. Since $x/y>a_0$, its index satisfies $k\geq1$.

The norm formula and the assumed Pell equation imply $Q_{k+1}=1$. By the lemma, $k+1=jL$ for some positive integer $j$. The norm is consequently $(-1)^{jL-2}$. The smallest index giving norm $+1$ is therefore $L-1$ when $L$ is even and $2L-1$ when $L$ is odd.

Finally, the denominators satisfy $q_{k+1}>q_k$ for every $k\geq1$. Hence the first convergent with norm $+1$ has the smallest possible positive denominator $y$. Since $x=\sqrt{Dy^2+1}$ increases strictly with $y$, it also has the smallest positive numerator $x$.

This proves the theorem.

### 4.2 Example: D = 13

We have

$$
\sqrt{13}=[3;\overline{1,1,1,1,6}],
$$

so L=5 is odd. The required convergent has index

$$
n=2L-1=9.
$$

It gives

$$
\frac{p_9}{q_9}=\frac{649}{180}.
$$

Indeed,

$$
649^2-13\cdot180^2=1.
$$

Therefore the fundamental solution is

$$
(x_1,y_1)=(649,180).
$$

## 5. Generating all positive solutions

Let

$$
\varepsilon=x_1+y_1\sqrt D
$$

be the fundamental positive unit, where $(x_1,y_1)$ is the fundamental solution. Its norm is

$$
N(\varepsilon)
=(x_1+y_1\sqrt D)(x_1-y_1\sqrt D)
=x_1^2-Dy_1^2=1.
$$

All positive solutions are generated by its positive integer powers:

$$
x_n+y_n\sqrt D=\varepsilon^n,\qquad n\geq1.
$$

Multiplication gives the recurrence

$$
x_{n+1}=x_nx_1+Dy_ny_1,
$$

$$
y_{n+1}=x_ny_1+y_nx_1.
$$

Starting with $(x_0,y_0)=(1,0)$, this recurrence generates the solutions in increasing order.

The norm is multiplicative, so every generated pair satisfies

$$
x_n^2-Dy_n^2
=(x_1^2-Dy_1^2)^n
=1.
$$

**Theorem.** Every positive integer solution of $x^2-Dy^2=1$ is obtained from a positive integer power of $\varepsilon$.

**Proof.** Let $\alpha=x+y\sqrt D>1$ be any solution with positive integer coefficients. By the minimality of the fundamental unit, $\alpha\geq\varepsilon$.

Since $\varepsilon>1$, there is an integer $k\geq1$ such that

$$
\varepsilon^k\leq\alpha<\varepsilon^{k+1}.
$$

Consider

$$
\beta=\frac{\alpha}{\varepsilon^k}.
$$

Then $1\leq\beta<\varepsilon$. The inverse of $\varepsilon$ is $x_1-y_1\sqrt D$, because its norm is $1$. Thus $\beta$ belongs to $\mathbb Z[\sqrt D]$. Its norm is also $1$.

Write $\beta=A+B\sqrt D$, with integers $A,B$. Since $N(\beta)=1$, its conjugate is $\beta^{-1}$. If $\beta>1$, then

$$
A=\frac{\beta+\beta^{-1}}2>0,
\qquad
B=\frac{\beta-\beta^{-1}}{2\sqrt D}>0.
$$

Consequently, $\beta$ would be a unit of norm $1$ with positive integer coefficients, strictly between $1$ and the fundamental unit $\varepsilon$. This contradicts the minimality of $\varepsilon$.

Therefore $\beta=1$, and hence

$$
\alpha=\varepsilon^k.
$$

Every positive solution is thus a positive integer power of the fundamental unit. This proves the theorem.

### 5.1 Example: D = 2

The fundamental solution is

$$
(x_1,y_1)=(3,2).
$$

The first four positive solutions are

$$
(3,2),\quad(17,12),\quad(99,70),\quad(577,408).
$$

Each pair satisfies

$$
x^2-2y^2=1.
$$

## 6. API reference

### continued_fraction_sqrt(d)

Returns a pair (a0, period) representing the periodic continued fraction of the square root of d. The period contains the repeating coefficients after the initial integer part.

### pell_fundamental_solution(d)

Returns the fundamental positive solution (x,y) of

$$
x^2-dy^2=1.
$$

### pell_solutions(d, count)

Returns the first count positive solutions as a list of integer pairs. The trivial solution (1,0) is not included.

A count of zero returns an empty list.

### Input validation

All three functions require d to be a positive, non-square integer. Boolean values are rejected even though Python treats bool as a subclass of int.

The count argument must be a non-negative integer. Boolean values are also rejected.

Invalid types raise TypeError; invalid numerical values raise ValueError.

## 7. Complexity and numerical considerations

The continued fraction algorithm uses integer arithmetic and terminates after one period. The period length depends on D.

The convergent recurrence requires a number of steps proportional to the period length for the fundamental solution.

Generating successive solutions uses a constant number of integer multiplications and additions per solution. The integers grow exponentially with the solution index, so the bit complexity increases as the solutions become larger.

Python's arbitrary-precision integers allow the implementation to handle solutions beyond fixed-width machine integer limits.

## 8. Further directions

Natural extensions include:

1. Generalised Pell equations x^2-Dy^2=N.
2. Negative Pell equations x^2-Dy^2=-1.
3. Units in real quadratic fields.
4. The connection between Pell equations and algebraic number theory.
5. Continued fractions of general quadratic irrationals.
