# Linear Diophantine Equations

The arithmetic module provides `solve_linear_diophantine`, which finds an
integer solution to an equation of the form

$$
ax+by=c,
$$

where $$a,b,c\in\mathbb{Z}$$.

## Existence of solutions

Suppose that $$(a,b)\ne(0,0)$$ and let

$$
g=\gcd(a,b)>0.
$$

The equation has an integer solution if and only if

$$
g\mid c.
$$

**Necessity.** Since $$g$$ divides both $$a$$ and $$b$$, it divides every
integer linear combination $$ax+by$$. Thus, a solution implies $$g\mid c$$.

**Sufficiency.** Bézout's identity gives integers $$u,v$$ such that

$$
au+bv=g.
$$

If $$g\mid c$$, write $$c=kg$$. Multiplying the identity by $$k$$ gives

$$
a(ku)+b(kv)=c,
$$

so $$(ku,kv)$$ is an integer solution.

## Constructing a solution

The implementation uses `extended_gcd(a, b)` to obtain

$$
g=au+bv.
$$

When $$g\mid c$$, a particular solution is

$$
x_0=u\frac{c}{g},
\qquad
y_0=v\frac{c}{g}.
$$

If $$g\nmid c$$, the function returns `None`.

## General solution

If $$(x_0,y_0)$$ is one solution, all integer solutions are

$$
x=x_0+\frac{b}{g}t,
\qquad
y=y_0-\frac{a}{g}t,
\qquad t\in\mathbb{Z}.
$$

Substitution verifies that every such pair is a solution. Conversely, if
$$(x,y)$$ is any solution, subtraction gives

$$
a(x-x_0)+b(y-y_0)=0.
$$

Writing $$A=a/g$$ and $$B=b/g$$ gives

$$
A(x-x_0)=-B(y-y_0).
$$

Since $$\gcd(A,B)=1$$, Euclid's lemma implies that $$B$$ divides
$$x-x_0$$. Thus $$x-x_0=Bt$$ for some integer $$t$$, and consequently
$$y-y_0=-At$$. This proves that the parameterisation gives every solution.

## Example

Consider

$$
15x+25y=5.
$$

Since $$\gcd(15,25)=5$$ and $$5\mid 5$$, integer solutions exist.
One particular solution is $$(x_0,y_0)=(2,-1)$$. Therefore all solutions are

$$
x=2+5t,
\qquad
y=-1-3t,
\qquad t\in\mathbb{Z}.
$$

## Special case

When $$a=b=0$$, the equation reduces to $$0=c$$.

- If $$c=0$$, every integer pair is a solution. The function returns
  $$(0,0)$$ as a representative.
- If $$c\ne0$$, there is no solution and the function returns `None`.

## API

    from number_theory import solve_linear_diophantine

    solution = solve_linear_diophantine(15, 25, 5)
    print(solution)  # (2, -1)

The function returns one solution as a pair of integers, or `None` if no
integer solution exists. Non-integer arguments and Boolean values raise
`TypeError`.

The general solution can be generated from the returned pair using the
parameterisation above.

## Mathematical background

The existence criterion and the parameterisation of all solutions are
proved in
[Mathematical Foundations](mathematical_foundations.md), Section 16.
