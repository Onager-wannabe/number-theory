# Carmichael's Lambda Function

Carmichael's lambda function, denoted by \(\lambda(n)\), is the smallest
positive integer \(m\) such that

\[
a^m \equiv 1 \pmod n
\]

for every integer \(a\) coprime to \(n\).

By convention,

\[
\lambda(1)=1.
\]

## Mathematical definition

For a positive integer \(n\),

\[
\lambda(n)=\min\{m\geq 1 : a^m\equiv 1\pmod n
\text{ for every }a\text{ with }\gcd(a,n)=1\}.
\]

In group-theoretic terms, \(\lambda(n)\) is the exponent of the
multiplicative group of units modulo \(n\).

## Prime-power formula

For a prime power \(p^k\),

\[
\lambda(p^k)=
\begin{cases}
1 & p=2,\ k=1,\\
2 & p=2,\ k=2,\\
2^{k-2} & p=2,\ k\geq 3,\\
p^{k-1}(p-1) & p\text{ is odd}.
\end{cases}
\]

The powers of two require separate cases because the multiplicative
group modulo \(2^k\) is not cyclic when \(k\geq 3\).

## General formula

If the prime factorisation of \(n\) is

\[
n=\prod_{i=1}^{r}p_i^{a_i},
\]

then the Chinese remainder theorem gives

\[
\boxed{
\lambda(n)=\operatorname{lcm}
\left(
\lambda(p_1^{a_1}),\ldots,\lambda(p_r^{a_r})
\right).
}
\]

Thus, the general calculation reduces to evaluating the prime-power
formula and taking the least common multiple of the results.

## Examples

For \(n=8=2^3\),

\[
\lambda(8)=2^{3-2}=2.
\]

For \(n=12=2^2\cdot 3\),

\[
\lambda(12)=\operatorname{lcm}(\lambda(4),\lambda(3))
=\operatorname{lcm}(2,2)=2.
\]

For \(n=360=2^3\cdot 3^2\cdot 5\),

\[
\begin{aligned}
\lambda(360)
&=\operatorname{lcm}(\lambda(8),\lambda(9),\lambda(5))\\
&=\operatorname{lcm}(2,6,4)\\
&=12.
\end{aligned}
\]

For a prime \(p\), the formula simplifies to

\[
\lambda(p)=p-1.
\]

For example, \(\lambda(997)=996\).

## Relationship with Euler's totient function

Carmichael's function and Euler's totient function are related by

\[
\lambda(n)\mid\varphi(n).
\]

Euler's function counts the integers in the range \(1\) to \(n\) that
are coprime to \(n\). Carmichael's function instead gives the smallest
universal exponent for the multiplicative group modulo \(n\).

Consequently, Carmichael's function can be strictly smaller than
Euler's totient function. For example,

\[
\lambda(8)=2,\qquad \varphi(8)=4.
\]

## Implementation

The public function is:

```python
from number_theory import carmichael_lambda

print(carmichael_lambda(8))  # 2
print(carmichael_lambda(12))  # 2
print(carmichael_lambda(360))  # 12
```

The implementation:

1. Validates that the input is a positive integer and is not a boolean.
2. Computes the prime factorisation using the library's
   `prime_factorisation` function.
3. Evaluates the prime-power formula for each factor.
4. Combines the results using the library's `lcm` function.

The function raises `TypeError` for non-integer inputs and `ValueError`
for integers less than one.

## Complexity

The factorisation step dominates the running time. The current
trial-division factorisation has a worst-case time complexity of
\(O(\sqrt n)\).

If \(r\) distinct prime factors are found, combining their
prime-power contributions requires \(r-1\) least-common-multiple
calculations. The additional storage is \(O(r)\) for the factorisation.

## Benchmark

The implementation was benchmarked against SymPy's `reduced_totient`
function. SymPy's cache was cleared before each measured call.

| n | This library (ms) | SymPy (ms) | Relative speed |
|---:|---:|---:|---:|
| 999 | 0.0021 | 0.0375 | 18.05x |
| 999983 | 0.0258 | 0.0406 | 1.57x |
| 1000036000099 | 44.3803 | 0.1088 | 0.0025x |
| 1000000007 | 0.7690 | 0.0397 | 0.052x |

The results show that this implementation performs well for small inputs,
but its trial-division factorisation becomes a bottleneck for larger
integers, particularly semiprimes and large primes.

The benchmark measures the complete public function, including prime
factorisation. Improving factorisation is therefore a separate
optimisation opportunity.
