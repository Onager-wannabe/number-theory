# Quadratic Number Fields

## 1. Definition

A quadratic number field is a degree-two extension

$$
K=\mathbb Q(\sqrt d),
$$

where d is a square-free integer different from 0 and 1.

Positive d gives a real quadratic field; negative d gives an imaginary quadratic field.

## 2. Ring of integers

The ring of integers is

$$
\mathcal O_K=
\begin{cases}
\mathbb Z[(1+\sqrt d)/2],&d\equiv1\pmod4,\\
\mathbb Z[\sqrt d],&d\not\equiv1\pmod4.
\end{cases}
$$

The corresponding integral bases are $$\{1,(1+\sqrt d)/2\}$$ and $$\{1,\sqrt d\}$$.

## 3. Field discriminant

The field discriminant is

$$
\Delta_K=
\begin{cases}
d,&d\equiv1\pmod4,\\
4d,&d\not\equiv1\pmod4.
\end{cases}
$$

For an integral basis $$\{\omega_1,\omega_2\}$$, the discriminant is the determinant of the trace matrix:

$$
\Delta_K=\det\left(\operatorname{Tr}_{K/\mathbb Q}(\omega_i\omega_j)\right).
$$

## 4. Examples

| Field | Integral basis | Discriminant |
|---|---|---:|
| $$\mathbb Q(\sqrt2)$$ | $$\{1,\sqrt2\}$$ | 8 |
| $$\mathbb Q(\sqrt5)$$ | $$\{1,(1+\sqrt5)/2\}$$ | 5 |
| $$\mathbb Q(\sqrt{-1})$$ | $$\{1,\sqrt{-1}\}$$ | -4 |
| $$\mathbb Q(\sqrt{-3})$$ | $$\{1,(1+\sqrt{-3})/2\}$$ | -3 |
| $$\mathbb Q(\sqrt{-5})$$ | $$\{1,\sqrt{-5}\}$$ | -20 |

## 5. Python API

The module `number_theory.arithmetic.quadratic_field` provides:

- `is_squarefree(n)`
- `quadratic_field_discriminant(d)`
- `quadratic_field_integral_basis(d)`

For example, `quadratic_field_discriminant(5)` returns 5, while `quadratic_field_discriminant(2)` returns 8.

The radicand must be square-free and different from zero and one. Invalid types raise `TypeError`; invalid radicands raise `ValueError`.

## 6. Complexity

The square-free test uses trial division up to the square root of the absolute input, giving worst-case time proportional to $$\sqrt{|n|}$$. The discriminant and integral-basis functions are dominated by this validation.

## 7. Further directions

Possible extensions include algebraic conjugation, trace and norm, arithmetic in the integral basis, units, Dirichlet's unit theorem, ideals and class groups.
