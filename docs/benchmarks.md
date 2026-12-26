# Benchmark Results

## Purpose and methodology

This document collects performance benchmarks for the Number Theory Library.
It records benchmark methodology, tested inputs, measured results and observations.

Results are specific to the environment in which the benchmarks were run.
They are intended for comparative analysis, not as universal performance guarantees.

## Greatest Common Divisor (GCD)

The iterative and recursive Euclidean algorithms were benchmarked against Python's built-in `math.gcd`.

### Methodology

Five repetitions are performed, and the median execution time per call is reported.

Each repetition executes:
- 10,000 calls for the Small case.
- 1,000 calls for the Medium and Large cases.
- 100 calls for the Very large case.

### Input values

| Input size | First argument | Second argument |
|---|---|---|
| Small | `252` | `105` |
| Medium | `10**50 + 1` | `10**25 + 1` |
| Large | `10**200 + 1` | `10**100 + 1` |
| Very large | `10**1000 + 1` | `10**500 + 1` |

### Results

Execution time in microseconds per call:

| Input size | Iterative | Recursive | `math.gcd` |
|---|---:|---:|---:|
| Small | 0.3783 | 1.0672 | 0.0638 |
| Medium | 0.4380 | 1.1993 | 0.1698 |
| Large | 0.7679 | 1.5305 | 0.5016 |
| Very large | 5.4534 | 6.2960 | 5.1704 |

### Observations

- The iterative implementation is consistently faster than the recursive implementation.
- `math.gcd` is the fastest implementation in all tested cases.
- The relative performance difference between the iterative implementation and `math.gcd` decreases as the input integers become larger.
- The recursive implementation has additional function-call and stack overhead.

These results are specific to the tested environment and should not be treated as universal performance guarantees.

Reproduction command: `python benchmarks/benchmark_gcd.py`

## Jacobi Symbol

The Jacobi symbol implementation was benchmarked against SymPy's
`jacobi_symbol`.

### Methodology

Four denominators were tested. For each denominator, the benchmark evaluates
100 distinct numerators, starting at the specified value and incrementing
by one.

Seven repetitions are performed. The minimum total execution time is used,
and the result is reported in milliseconds per call.

SymPy's internal cache is cleared before each repetition.

### Input values

| Starting numerator | Denominator |
|---:|---:|
| 123 | 999 |
| 123456 | 999983 |
| 123456789 | 1000036000099 |
| 123456789 | 1000000007 |

### Results

Execution time in milliseconds per call:

| Starting numerator | Denominator | Our implementation | SymPy | Speedup |
|---:|---:|---:|---:|---:|
| 123 | 999 | 0.001694 | 0.101888 | 60.14x |
| 123456 | 999983 | 0.003002 | 0.104637 | 34.86x |
| 123456789 | 1000036000099 | 0.004874 | 0.104953 | 21.53x |
| 123456789 | 1000000007 | 0.003195 | 0.108501 | 33.96x |

### Observations

- Our implementation is faster than SymPy in all four tested cases.
- The measured speedups range from 21.53x to 60.14x.
- The results depend on the tested inputs, Python version, hardware and SymPy version.
- SymPy's cache is cleared before each repetition, not before every individual call.

Reproduction command: `python benchmarks/benchmark_jacobi.py`

## Legendre Symbol

The Legendre symbol implementation was benchmarked against SymPy's
`legendre_symbol`.

### Methodology

Four cases were tested. For each case, the benchmark evaluates 100 distinct
numerators, starting at the specified value and incrementing by one.

Seven repetitions are performed. The minimum total execution time is used,
and the result is reported in milliseconds per call.

SymPy's internal cache is cleared before each repetition.

The measurements include the complete public implementation, including its
primality check through `is_prime`.

### Input values

| Starting numerator | Prime denominator |
|---:|---:|
| 2 | 101 |
| 123 | 999983 |
| 123456789 | 1000000007 |
| 123456789 | 1000000009 |

### Results

Execution time in milliseconds per call:

| Starting numerator | Prime denominator | Our implementation | SymPy | Speedup |
|---:|---:|---:|---:|---:|
| 2 | 101 | 0.007132 | 0.107880 | 15.13x |
| 123 | 999983 | 0.017883 | 0.111303 | 6.22x |
| 123456789 | 1000000007 | 0.025344 | 0.115222 | 4.55x |
| 123456789 | 1000000009 | 0.028074 | 0.109987 | 3.92x |

### Observations

- Our implementation is faster than SymPy in all four tested cases.
- The measured speedups range from 3.92x to 15.13x.
- The speedup decreases as the prime denominator grows.
- The primality check in the public implementation contributes significantly
  to the execution time. The Jacobi-symbol calculation itself is not the
  dominant cost for these inputs.
- SymPy's cache is cleared before each repetition, not before every individual call.

These results depend on the tested inputs, Python version, hardware and
SymPy version.

Reproduction command: `python benchmarks/benchmark_legendre.py`

## Multiplicative Order

The multiplicative order implementation was benchmarked against SymPy 1.14.0
using `sympy.ntheory.n_order`. A naive implementation based on consecutive
exponent testing was also included as a reference.

### Methodology

Five repetitions are performed, and the median execution time per call is
reported in milliseconds.

For each modulus, the base is 2. The optimised implementation and SymPy
are each measured over 500 calls per repetition. The naive implementation
is measured over 100 calls per repetition.

All three implementations are checked to return the same order.

### Results

Execution time in milliseconds per call:

| Modulus | Order | Our implementation | SymPy | Naive |
|---:|---:|---:|---:|---:|
| 101 | 100 | 0.009056 | 0.009497 | 0.026552 |
| 1009 | 504 | 0.016475 | 0.012237 | 0.226607 |
| 10007 | 5003 | 0.018377 | 0.020178 | 3.256034 |
| 100003 | 100002 | 0.039335 | 0.037698 | 115.618147 |

### Observations

- Our implementation and SymPy have comparable performance.
- Neither implementation is consistently faster across all tested moduli.
- The naive implementation becomes substantially slower as the multiplicative
  order increases.
- At modulus 100003, both optimised implementations are several thousand times
  faster than the naive implementation.

## Primitive Root Enumeration

Primitive-root enumeration was benchmarked against a SymPy-based implementation
using SymPy 1.14.0.

The SymPy implementation first obtains one primitive root using
`sympy.ntheory.primitive_root`. It then generates all primitive roots by
raising that generator to exponents coprime to the group order.

SymPy's single-root discovery function was also measured separately.

### Methodology

Five repetitions are performed, and the median execution time per call is
reported in milliseconds.

Each enumeration benchmark uses three calls per repetition. The single-root
benchmark also uses three calls per repetition.

The benchmark verifies that our implementation and the SymPy-based enumeration
produce exactly the same set of primitive roots.

### Results

Execution time in milliseconds per call:

| Modulus | Number of roots | Our enumeration | SymPy enumeration | SymPy single root |
|---:|---:|---:|---:|---:|
| 101 | 40 | 0.175858 | 0.039369 | 0.012324 |
| 257 | 128 | 0.355678 | 0.103486 | 0.010788 |
| 1009 | 288 | 2.023742 | 0.553579 | 0.018893 |
| 10007 | 5002 | 20.717798 | 5.489481 | 0.017554 |
| 100003 | 28560 | 167.420637 | 53.112715 | 0.024018 |

### Observations

- SymPy-based enumeration is faster in all five tested cases.
- The measured speed advantage ranges from approximately 3.15x to 4.47x.
- The performance difference remains relatively consistent as the modulus
  increases.
- SymPy's single-root discovery is substantially faster than enumerating
  every primitive root. These operations have different outputs and should
  not be treated as equivalent benchmarks.
- The equality checks confirm that both enumeration methods produce the
  same sets of primitive roots for the tested moduli.

These results depend on the tested inputs, Python version, hardware and
SymPy version.

Reproduction command: `python benchmarks/benchmark_multiplicative_order.py`

## Generalised Chinese Remainder Theorem (CRT)

Our generalised Chinese Remainder Theorem implementation was benchmarked
against SymPy 1.14.0 using `sympy.ntheory.modular.crt`.

### Methodology

Five repetitions are performed, and the median execution time per call is
reported in milliseconds.

The benchmark covers three groups:

- Pairwise coprime moduli, with 4, 10 and 20 congruences.
- Consistent systems with non-coprime moduli, with 3, 4 and 5 congruences.
- Scaling tests with 10, 25, 50 and 100 congruences.

The number of calls per repetition is 500 for the smaller cases, 100 for
the 50-congruence case and 25 for the 100-congruence case.

Before timing, the benchmark verifies that both implementations return
equivalent solutions modulo the least common multiple of the moduli.

### Results

Execution time in milliseconds per call:

#### Pairwise coprime moduli

| Case | Number of congruences | Our implementation | SymPy | Speedup |
|---|---:|---:|---:|---:|
| Small | 4 | 0.010813 | 0.016874 | 1.56x |
| Medium | 10 | 0.038374 | 0.043632 | 1.14x |
| Large | 20 | 0.071577 | 0.089429 | 1.25x |

#### Non-coprime moduli

| Case | Number of congruences | Our implementation | SymPy | Speedup |
|---|---:|---:|---:|---:|
| Small | 3 | 0.007698 | 0.015895 | 2.06x |
| Medium | 4 | 0.009184 | 0.020690 | 2.25x |
| Large | 5 | 0.010189 | 0.024266 | 2.38x |

#### Scaling with the number of congruences

| Number of congruences | Our implementation | SymPy | Speedup |
|---:|---:|---:|---:|
| 10 | 0.035579 | 0.049368 | 1.39x |
| 25 | 0.111012 | 0.155022 | 1.40x |
| 50 | 0.275508 | 0.316845 | 1.15x |
| 100 | 0.880648 | 0.891077 | 1.01x |

### Observations

- Our implementation is faster in every tested case.
- The largest relative advantage occurs for consistent systems with
  non-coprime moduli, where the measured speedup ranges from 2.06x to 2.38x.
- For pairwise coprime moduli, the speedup ranges from 1.14x to 1.56x.
- In the scaling tests, the advantage decreases as the number of
  congruences increases.
- At 100 congruences, the two implementations have nearly identical
  execution times. The measured difference is too small to establish a
  meaningful performance advantage.

These results depend on the tested inputs, Python version, hardware and
SymPy version. They should not be treated as universal performance guarantees.

Reproduction command: `python benchmarks/benchmark_chinese_remainder.py`

## Primality testing

### Methodology

The benchmark compares the library's exact `is_prime` implementation and probabilistic `is_probable_prime` implementation against SymPy's `isprime`.

The exact tests cover small, medium and large prime and composite inputs. The probabilistic tests use a 127-bit prime and a large composite number.

Each measurement uses five repetitions. The median execution time is reported in microseconds per call. The probabilistic test uses 40 Miller–Rabin rounds. Every result is checked against SymPy before timing.

### Exact primality testing

| Input | Our implementation (µs) | SymPy (µs) | Relative execution time (ours / SymPy) |
|---|---:|---:|---:|
| Small prime | 10.1245 | 2.1543 | 4.70x |
| Small composite | 1.0240 | 1.2515 | 0.82x |
| Medium prime | 21.3773 | 17.4576 | 1.22x |
| Medium composite | 4.5736 | 13.7808 | 0.33x |
| Large prime | 39.4721 | 19.6362 | 2.01x |
| Large composite | 1.0605 | 0.8947 | 1.19x |

### Probabilistic primality testing

The library's `is_probable_prime` is configured with 40 rounds.

| Input | Our implementation (µs) | SymPy (µs) | Relative execution time (ours / SymPy) |
|---|---:|---:|---:|
| 127-bit prime | 2874.7941 | 116.0814 | 24.77x |
| Large composite | 102.0471 | 38.4050 | 2.66x |

### Observations

- SymPy is faster in all three exact prime cases. The difference ranges from 1.22x to 4.70x.
- The library's exact implementation is faster for the small and medium composite cases, but slightly slower for the large composite case.
- The probabilistic implementation is substantially slower than SymPy in both tested cases, particularly for the 127-bit prime.
- Composite inputs can often be rejected before all primality-testing work is necessary, whereas prime inputs require the test to complete.
- The probabilistic benchmark uses 40 rounds, which contributes to its execution time. Results should therefore be interpreted in the context of this configuration.
- These results describe the tested inputs and environment; they do not establish general performance across all integer sizes or input distributions.

Reproduction command: `python benchmarks/benchmark_primality.py`

### Miller–Rabin and Solovay–Strassen comparison

This benchmark compares the library's two probabilistic primality tests, Miller–Rabin (`is_probable_prime`) and Solovay–Strassen (`is_probable_prime_solovay_strassen`), against SymPy's exact `isprime` implementation.

Both probabilistic algorithms use 40 rounds. Each measurement uses five repetitions, and the median execution time is reported in microseconds per call. Results are checked against SymPy before timing.

| Input | Miller–Rabin (µs) | Solovay–Strassen (µs) | SymPy (µs) |
|---|---:|---:|---:|
| 127-bit prime | 2904.9544 | 4888.4185 | 128.1745 |
| Large composite | 241.2826 | 182.3306 | 69.6840 |

### Observations

- Miller–Rabin is faster than Solovay–Strassen for the tested 127-bit prime.
- Solovay–Strassen is faster for the tested large composite.
- SymPy is faster than both probabilistic implementations in both cases.
- For the prime input, Miller–Rabin is approximately 22.67 times slower than SymPy, while Solovay–Strassen is approximately 38.14 times slower.
- The relative performance depends on the input and the number of rounds. These two cases are not sufficient to establish a general ranking of the algorithms.

Reproduction command: `python benchmarks/benchmark_solovay_strassen.py`

## Carmichael number detection

### Methodology

The benchmark compares the library's `is_carmichael_number` implementation
against a SymPy-based reference implementation of Korselt's criterion.

The reference uses SymPy's `factorint` to obtain the prime factorisation.
It then checks that the integer is square-free, has at least two distinct
prime factors, and satisfies Korselt's divisibility condition.

Eight inputs are tested: five Carmichael numbers and three non-Carmichael
numbers, including the composite number 1000036000099.

Both implementations are checked for equal results before timing. Each
measurement consists of seven repetitions of one call, and the best execution
time is reported in milliseconds.

### Results

| Input | Carmichael number | Our implementation (ms) | SymPy reference (ms) | Speedup (reference / ours) |
|---:|:---:|---:|---:|---:|
| 561 | Yes | 0.0022 | 0.0029 | 1.2991x |
| 1,105 | Yes | 0.0022 | 0.0029 | 1.3232x |
| 41,041 | Yes | 0.0024 | 0.0030 | 1.2274x |
| 825,265 | Yes | 0.0027 | 0.0035 | 1.2904x |
| 321,197,185 | Yes | 0.0034 | 0.0042 | 1.2389x |
| 341 | No | 0.0019 | 0.0026 | 1.3392x |
| 5,610 | No | 0.0022 | 0.0031 | 1.4017x |
| 1,000,036,000,099 | No | 0.0305 | 0.0699 | 2.2920x |

### Observations

- Both implementations agree on all eight tested inputs.
- The library implementation is faster in all eight cases.
- The measured speedup ranges from approximately 1.23x to 2.29x.
- The largest measured advantage occurs for 1000036000099, where the library
  implementation is approximately 2.29 times faster.
- These results apply only to the tested inputs and environment. They do not
  establish a general performance advantage over arbitrary integers.

Reproduction command: `python benchmarks/benchmark_carmichael_number.py`

## Carmichael's lambda function

### Methodology

The benchmark compares the library's `carmichael_lambda` implementation against SymPy's `reduced_totient`.

Four inputs are tested: 999, 999983, 1000036000099 and 1000000007.

The library implementation is measured using seven repetitions of three calls each. The best average execution time is reported. SymPy is measured using seven repetitions of one call each, with its internal cache cleared before every repetition. The best execution time is reported.

Results are checked for equality before timing.

The measurement procedures are not identical: the library uses three calls per repetition, whereas SymPy uses one. Both report the best observed time rather than the median. This should be considered when interpreting small differences.

### Results

| Input | Our implementation (ms) | SymPy (ms) | Speedup (SymPy / ours) |
|---:|---:|---:|---:|
| 999 | 0.0077 | 0.0858 | 11.19x |
| 999983 | 0.0576 | 0.0924 | 1.60x |
| 1000036000099 | 99.1542 | 0.2435 | 0.00x |
| 1000000007 | 1.7151 | 0.0926 | 0.05x |

### Observations

- The library implementation is faster for the two smaller inputs.
- SymPy is substantially faster for the two larger inputs.
- For 1000036000099, the library takes approximately 407 times as long as SymPy.
- The large performance difference suggests that integer factorisation is a significant cost for the library implementation on some inputs.
- The benchmark alone does not identify the precise bottleneck. Profiling would be needed before choosing an optimisation.
- The speedup column is rounded to two decimal places; the 0.00x result does not mean that execution time is zero.

These results are specific to the tested inputs and environment.

Reproduction command: `python benchmarks/benchmark_carmichael.py`

## Divisor-counting function

### Methodology

The benchmark compares the library's `tau` function against SymPy's `divisor_count`.

Four inputs are tested: 999, 999983, 1000036000099 and 1000000007.

Each implementation is measured five times, and the median execution time is reported in milliseconds. SymPy's prime sieve is reset before each measurement to avoid reusing its cached prime data.

The benchmark does not explicitly verify that both implementations return the same result.

### Results

| Input | Our implementation (ms) | SymPy (ms) | Speedup (SymPy / ours) |
|---:|---:|---:|---:|
| 999 | 0.0040 | 0.0152 | 3.84x |
| 999983 | 0.0548 | 0.1243 | 2.27x |
| 1000036000099 | 118.9897 | 0.1948 | 0.00x |
| 1000000007 | 2.0577 | 0.1472 | 0.07x |

### Observations

- The library implementation is faster for the two smaller inputs.
- SymPy is substantially faster for the two larger inputs.
- For 1000036000099, the library takes approximately 611 times as long as SymPy.
- For 1000000007, SymPy is approximately 14 times faster.
- The results suggest that factorisation is a significant performance bottleneck for the library implementation on some large inputs.
- The benchmark does not isolate the factorisation cost, so profiling is needed to confirm the bottleneck.
- The speedup values are rounded to two decimal places. A displayed value of 0.00x does not mean zero execution time.

These results are specific to the tested inputs and environment.

Reproduction command: `python benchmarks/benchmark_divisor_count.py`

## Sum-of-divisors function

### Methodology

The benchmark compares the library's `sigma` function against SymPy's `divisor_sigma`.

Four inputs are tested: 999, 999983, 1000036000099 and 1000000007. The third input is the product of two large primes.

Each implementation is measured five times, with one call per repetition. The median execution time is reported in milliseconds. SymPy's internal cache is cleared before each measurement.

Results are checked for equality before timing.

### Results

| Input | Our implementation (ms) | SymPy (ms) | Speedup (SymPy / ours) |
|---:|---:|---:|---:|
| 999 | 0.0046 | 0.1525 | 33.16x |
| 999983 | 0.0556 | 0.4194 | 7.54x |
| 1000036000099 | 129.8404 | 0.4504 | 0.00x |
| 1000000007 | 1.6908 | 0.1493 | 0.09x |

### Observations

- The library implementation is substantially faster for the two smaller inputs.
- SymPy is approximately 288 times faster for 1000036000099.
- SymPy is approximately 11.32 times faster for 1000000007.
- The results suggest that factorisation is a significant performance cost for large inputs.
- The benchmark does not isolate factorisation from the remaining computation, so profiling would be needed to confirm its precise contribution.
- Speedup values are rounded to two decimal places. A displayed value of 0.00x does not mean zero execution time.

These results are specific to the tested inputs and environment.

Reproduction command: `python benchmarks/benchmark_divisor_sum.py`

## Prime factorisation

### Methodology

The benchmark compares the library's `prime_factorisation` function against SymPy's `factorint`.

Nine unique inputs are tested, including prime numbers, smaller composite numbers, products of large primes and larger semiprimes.

Each implementation is measured five times, with one call per repetition. The best observed execution time is reported in milliseconds.

Results are checked for equality before timing.

### Results

| Input | Our implementation (ms) | SymPy (ms) | Speedup (SymPy / ours) |
|---:|---:|---:|---:|
| 999999937 | 0.026 | 0.129 | 4.88x |
| 1000036000099 | 0.067 | 0.157 | 2.35x |
| 1000000007 | 0.022 | 0.132 | 5.98x |
| 9999991 | 0.019 | 0.129 | 6.80x |
| 1000002936999811 | 1.303 | 0.153 | 0.12x |
| 10007000070049 | 0.229 | 0.154 | 0.67x |
| 10000300700021 | 0.661 | 0.158 | 0.24x |
| 100000980001501 | 0.072 | 0.153 | 2.12x |
| 1050809297549059047257 | 0.241 | 0.166 | 0.69x |

### Observations

- Our implementation is faster than SymPy in five of the nine tested cases and slower in the remaining four.
- It performs particularly well on the tested prime inputs and on semiprimes whose prime factors are close together.
- The bounded Fermat factorisation attempt improves cases where the two factors are close. It is not effective for every semiprime.
- Pollard-Brent is used when the Fermat attempt does not find a factor.
- The benchmark uses the best observed time rather than the median. Results should therefore be interpreted with this measurement choice in mind.
- Speedup values are rounded to two decimal places. A displayed value of 0.00x would not mean zero execution time.

These results are specific to the tested inputs and environment. They should not be treated as universal performance guarantees.

Reproduction command: `python benchmarks/benchmark_factorisation.py`

## Least common multiple (LCM)

### Methodology

The benchmark compares the library's `lcm` function against Python's built-in `math.lcm`.

Four input sizes are tested, ranging from small integers to integers with up to 1000 decimal digits.

Each measurement uses five repetitions, and the median execution time is reported in microseconds per call. The benchmark performs 10000 calls per repetition for the Small case and 1000 calls for the remaining cases.

Results are checked for equality against `math.lcm` before timing.

### Results

| Input size | Our implementation (µs) | `math.lcm` (µs) | Relative speed (`math.lcm` / ours) |
|---|---:|---:|---:|
| Small | 1.2148 | 0.2384 | 0.20x |
| Medium | 2.3334 | 0.6248 | 0.27x |
| Large | 3.1140 | 2.1625 | 0.69x |
| Very large | 26.6885 | 25.1619 | 0.94x |

### Observations

- Python's built-in `math.lcm` is faster in all four tested cases.
- Its largest relative advantage occurs for small inputs, where it is approximately 5.10 times faster.
- The relative advantage decreases as the input integers grow.
- For very large inputs, execution times are similar, with `math.lcm` approximately 1.06 times faster.
- These results are specific to the tested inputs and environment.

Reproduction command: `python benchmarks/benchmark_lcm.py`

## Modular exponentiation

### Methodology

The benchmark compares the library's `modular_pow` implementation with Python's built-in three-argument `pow`.

Each case is measured over five repetitions. The median execution time is reported in microseconds per call. The number of calls per repetition varies with input size:

- Small: 10,000 calls.
- Medium: 2,000 calls.
- Large: 500 calls.
- Very large: 50 calls.

The benchmark verifies that both implementations return identical results before measuring execution time.

### Results

| Input | Our algorithm (µs) | Python `pow` (µs) | Relative slowdown |
|---|---:|---:|---:|
| Small | 1.7729 | 0.3618 | 4.90x |
| Medium | 53.6633 | 37.4918 | 1.43x |
| Large | 916.5236 | 711.3751 | 1.29x |
| Very large | 65,234.8360 | 51,096.5013 | 1.28x |

### Analysis

Python's built-in `pow` is faster in every tested case. The largest relative difference occurs with small inputs, where the library implementation is 4.90 times slower.

The relative difference decreases as the input sizes grow, reaching approximately 1.28x for very large integers. This indicates that the library implementation remains reasonably competitive for large inputs, although the built-in implementation retains an advantage.

The built-in function benefits from highly optimised low-level implementation. Results are specific to the tested Python version and environment.

Reproduction command: `python benchmarks/benchmark_modular_exponentiation.py`

## Modular inverse

### Methodology

The benchmark compares the library's `mod_inverse` implementation with Python's built-in modular inverse operation, `pow(a, -1, modulus)`.

All test cases use coprime values, ensuring that the modular inverse exists. Both implementations are checked for identical results before timing.

Each case is measured over five repetitions. The median execution time is reported in microseconds per call. The number of calls per repetition is:

- Small: 10,000 calls.
- Medium, large and very large: 1,000 calls each.

### Results

| Input | Our algorithm (µs) | Python `pow` (µs) | Relative slowdown |
|---|---:|---:|---:|
| Small | 1.7696 | 0.4160 | 4.25x |
| Medium | 4.4450 | 1.3543 | 3.28x |
| Large | 6.0181 | 2.1689 | 2.77x |
| Very large | 28.3030 | 12.9931 | 2.18x |

### Analysis

Python's built-in modular inverse operation is faster in all tested cases. The relative difference decreases as the input sizes grow, from 4.25x for small inputs to 2.18x for very large inputs.

The library implementation therefore scales reasonably well, although the built-in implementation retains a clear performance advantage.

The results are specific to the tested Python version and environment.

Reproduction command: `python benchmarks/benchmark_modular_inverse.py`

## Sieve of Eratosthenes

### Methodology

The benchmark compares the library's `sieve_of_eratosthenes` implementation with SymPy's `primerange`.

The tested upper limits are 1,000, 10,000, 100,000 and 1,000,000. The library's sieve includes the upper limit, whereas SymPy's `primerange` excludes it. All tested limits are composite, so this difference does not affect the resulting prime lists.

Before timing, the resulting prime lists are compared for exact equality.

Each implementation is measured over five repetitions. The minimum execution time is reported in milliseconds. SymPy's prime iterator is converted to a list, so the cost of materialising the complete result is included.

### Results

| Limit | Our sieve (ms) | SymPy (ms) | Speedup | Number of primes |
|---:|---:|---:|---:|---:|
| 1,000 | 0.100 | 0.339 | 3.39x | 168 |
| 10,000 | 1.791 | 5.526 | 3.09x | 1,229 |
| 100,000 | 11.781 | 76.158 | 6.46x | 9,592 |
| 1,000,000 | 161.699 | 1,266.452 | 7.83x | 78,498 |

### Analysis

The library's sieve is faster in all tested cases. Its relative advantage increases with the input limit, reaching 7.83x at one million.

Both implementations produce exactly the same prime lists, including 78,498 primes up to one million.

The benchmark reports the minimum of five measurements rather than the median. This reduces the influence of occasional delays but may favour unusually fast runs. Results are specific to the tested environment and should not be compared directly with benchmarks using different timing procedures.

Reproduction command: `python benchmarks/benchmark_sieve.py`

## Euler's Totient Function

The benchmark compares the library's `euler_totient` implementation with SymPy's `totient`.

### Methodology

- Five input values are tested, ranging from small integers to large primes and semiprimes.
- Each implementation is measured five times per input.
- The median execution time is reported in milliseconds.
- SymPy's cache is cleared before each measurement.
- Results are checked for equality before timing.

### Results

| Input | Our implementation (ms) | SymPy (ms) | SymPy / ours |
|---|---:|---:|---:|
| 999 | 0.005 | 0.254 | 50.331x |
| 999,983 | 0.056 | 0.344 | 6.095x |
| 1,000,036,000,099 | 101.642 | 0.340 | 0.003x |
| 1,000,000,007 | 2.327 | 0.518 | 0.223x |
| 1,000,002,936,999,811 | 121.865 | 0.322 | 0.003x |

### Observations

- Our implementation is substantially faster for the two smaller inputs.
- SymPy is approximately 4.5 times faster for the large prime.
- For the two large semiprimes, SymPy is approximately 299 and 378 times faster, respectively.
- The results suggest that factorisation is a major performance bottleneck for our implementation on large composite inputs.
- These measurements compare complete function calls; they do not isolate the cost of factorisation from the totient calculation itself.

Results are environment-dependent and should be treated as indicative rather than universal.

Reproduction command: `python benchmarks/benchmark_totient.py`

## Möbius Function

The benchmark compares the library's `mobius` implementation with SymPy's `mobius`.

### Methodology

- Four input values are tested, including small integers, a large prime and a large semiprime.
- Each implementation is measured five times per input.
- The median execution time is reported in milliseconds.
- SymPy's cache is cleared before each measurement.
- Results are checked for equality before timing.

### Results

| Input | Our implementation (ms) | SymPy (ms) | SymPy / ours |
|---|---:|---:|---:|
| 999 | 0.0058 | 0.4561 | 78.80x |
| 999,983 | 0.0890 | 0.6446 | 7.24x |
| 1,000,036,000,099 | 118.4188 | 0.3815 | 0.0032x |
| 1,000,000,007 | 1.8724 | 0.1510 | 0.08x |

### Observations

- Our implementation is substantially faster for the two smaller inputs.
- SymPy is approximately 12.4 times faster for the large prime.
- For the large semiprime, SymPy is approximately 310 times faster.
- The results suggest that factorisation is a major performance bottleneck for our implementation on large composite inputs.
- These measurements compare complete function calls; they do not isolate the cost of factorisation from the Möbius calculation itself.

Results are environment-dependent and should be treated as indicative rather than universal.

Reproduction command: `python benchmarks/benchmark_mobius.py`


## Bounded Fermat factorisation

### Methodology

The bounded Fermat factorisation experiment compares a limited Fermat
factor search with the production Pollard-Brent implementation.

Four composite inputs are tested, ranging from 40 to 70 bits. Fermat's
method is limited to 10, 100, 1,000 and 10,000 iterations. Each reported
Fermat time is the measured time for the bounded search. Pollard-Brent
is measured separately on the same input.

A result is accepted only when the returned factors are verified.

### Results

Execution time in milliseconds:

| Input | Bits | Fermat limit | Fermat | Result | Pollard-Brent |
|---:|---:|---:|:---:|---:|---:|
| 1,000,036,000,099 | 40 | 10 | 0.0005 | Found | 0.2138 |
| 1,000,036,000,099 | 40 | 100 | 0.0005 | Found | 0.2138 |
| 1,000,036,000,099 | 40 | 1,000 | 0.0005 | Found | 0.2138 |
| 1,000,036,000,099 | 40 | 10,000 | 0.0005 | Found | 0.2138 |
| 100,000,980,001,501 | 47 | 10 | 0.0005 | Found | 0.8428 |
| 100,000,980,001,501 | 47 | 100 | 0.0005 | Found | 0.8428 |
| 100,000,980,001,501 | 47 | 1,000 | 0.0005 | Found | 0.8428 |
| 100,000,980,001,501 | 47 | 10,000 | 0.0005 | Found | 0.8428 |
| 10,000,300,700,021 | 44 | 10 | 0.0015 | Not found | 0.2656 |
| 10,000,300,700,021 | 44 | 100 | 0.0115 | Not found | 0.2656 |
| 10,000,300,700,021 | 44 | 1,000 | 0.1530 | Not found | 0.2656 |
| 10,000,300,700,021 | 44 | 10,000 | 1.5910 | Not found | 0.2656 |
| 1,050,809,297,549,059,047,257 | 70 | 10 | 0.0008 | Found | 17.9374 |
| 1,050,809,297,549,059,047,257 | 70 | 100 | 0.0008 | Found | 17.9374 |
| 1,050,809,297,549,059,047,257 | 70 | 1,000 | 0.0008 | Found | 17.9374 |
| 1,050,809,297,549,059,047,257 | 70 | 10,000 | 0.0008 | Found | 17.9374 |

### Observations

- Fermat's method finds factors quickly for three of the selected inputs,
  indicating that those inputs have factors sufficiently close together
  for the bounded search.
- For the 44-bit input, Fermat does not find a factor within 10,000
  iterations. Its execution time increases with the iteration limit.
- The very short successful Fermat timings are close to the practical
  resolution of these measurements. The displayed values should not be
  interpreted as precise speed ratios.
- The experiment illustrates why bounded Fermat search can be a useful
  preliminary strategy, but cannot replace a more general factorisation
  algorithm.

Reproduction command: `python benchmarks/benchmark_fermat_factorisation.py`

## Pollard-Brent block-size comparison

### Methodology

This experiment compares Pollard-Brent using block sizes 32, 64, 128,
256 and 512. Two composite inputs are tested. Returned factors are
verified before the timing results are reported.

### Results

Execution time in milliseconds:

| Input | Block size 32 | 64 | 128 | 256 | 512 |
|---:|---:|---:|---:|---:|---:|
| 1,000,036,000,099 | 0.2058 | 0.2176 | 0.2142 | 0.2529 | 0.2531 |
| 1,000,002,936,999,811 | 0.5327 | 0.5268 | 0.5292 | 0.5271 | 0.5298 |

### Observations

- Block size 32 is fastest for the first input.
- Block size 64 is fastest for the second input, although the differences
  between the tested block sizes are small.
- These results do not establish one universally optimal block size.
  Performance depends on the input and the execution environment.

Reproduction command: `python benchmarks/benchmark_pollard_brent.py`

## Pollard p-1 factorisation

### Methodology

This experiment compares Pollard's p-1 method with Pollard-Brent on four
composite inputs.

The p-1 method uses a combined exponent constructed from prime powers up
to a configurable bound. Bounds of 100, 1,000, 10,000 and 100,000 are
tested. Several starting bases are tried; the reported p-1 time is the
fastest successful base for each input and bound.

This is an exploratory comparison. In particular, selecting the fastest
successful base is an optimistic measurement and does not represent the
expected time when the suitable base is not known in advance.

### Results

Execution time in milliseconds:

| Input | Bound | Pollard p-1 | Result | Pollard-Brent |
|---:|---:|---:|:---:|---:|
| 1,000,036,000,099 | 100 | — | Not found | 0.2117 |
| 1,000,036,000,099 | 1,000 | 0.1689 | Found | 0.2117 |
| 1,000,036,000,099 | 10,000 | 1.7257 | Found | 0.2117 |
| 1,000,036,000,099 | 100,000 | 17.8752 | Found | 0.2117 |
| 100,000,980,001,501 | 100 | — | Not found | 0.8411 |
| 100,000,980,001,501 | 1,000 | — | Not found | 0.8411 |
| 100,000,980,001,501 | 10,000 | 1.8916 | Found | 0.8411 |
| 100,000,980,001,501 | 100,000 | — | Not found | 0.8411 |
| 10,000,300,700,021 | 100 | — | Not found | 0.2641 |
| 10,000,300,700,021 | 1,000 | — | Not found | 0.2641 |
| 10,000,300,700,021 | 10,000 | 1.7800 | Found | 0.2641 |
| 10,000,300,700,021 | 100,000 | 17.9573 | Found | 0.2641 |
| 1,050,809,297,549,059,047,257 | 100 | — | Not found | 17.3505 |
| 1,050,809,297,549,059,047,257 | 1,000 | — | Not found | 17.3505 |
| 1,050,809,297,549,059,047,257 | 10,000 | — | Not found | 17.3505 |
| 1,050,809,297,549,059,047,257 | 100,000 | — | Not found | 17.3505 |

### Observations

- Pollard p-1 finds factors for some input and bound combinations, but
  increasing the bound does not guarantee success.
- For the first input, bound 1,000 gives a successful result faster than
  the measured Pollard-Brent run.
- For the other successful cases, the reported p-1 times are slower than
  Pollard-Brent.
- The 70-bit input is not factored by p-1 in the tested configurations.
- The method's effectiveness depends strongly on the factor structure,
  particularly the smoothness of a prime factor minus one.
- Because the fastest successful starting base is reported, these
  measurements should not be interpreted as expected real-world timings.

Reproduction command: `python benchmarks/benchmark_pollard_p_minus_1.py`

## Pollard-Brent seed sensitivity

### Methodology

This experiment measures how the initial random seed affects a single
Pollard-Brent factor-search attempt.

Nine seeds are tested: 0, 1, 2, 3, 4, 42, 12345, 2026 and 65537. Three
composite inputs are used. Each attempt has a step budget of 2,000,000,
which is higher than the production implementation's limit of 250,000
steps per attempt.

All successful results are checked to ensure that the returned factors
are valid.

### Results

Execution time in milliseconds:

| Seed | 40-bit input | 47-bit input | 70-bit input |
|---:|---:|---:|---:|
| 0 | 0.7572 | 0.7914 | 75.4991 |
| 1 | 0.2138 | 0.8344 | 55.4011 |
| 2 | 0.7135 | 3.0396 | 40.7677 |
| 3 | 0.2160 | 0.8871 | 58.4552 |
| 4 | 0.4723 | 0.4645 | 55.0893 |
| 42 | 0.4261 | 0.1452 | 55.6875 |
| 12345 | 0.8390 | 1.0141 | 121.8681 |
| 2026 | 0.2100 | 0.8308 | 18.3005 |
| 65537 | 0.4705 | 0.2344 | 34.8992 |

All 27 attempts succeeded.

### Observations

- All tested seeds found a factor for all three inputs.
- Execution time varies considerably between seeds, especially for the
  70-bit input.
- Seed 2026 was fastest for the 70-bit input, while seed 42 was fastest
  for the 47-bit input.
- The experiment uses a larger step budget than the production
  implementation. Its timings therefore should not be treated as direct
  measurements of production behaviour.
- A small set of seeds and inputs cannot establish the expected
  performance of randomised factor search.

Reproduction command: `python benchmarks/benchmark_pollard_seeds.py`

## Deterministic and seeded-random Pollard-Brent strategies

### Methodology

This experiment compares the deterministic Pollard-Brent search strategy
used by the library with a locally implemented seeded-random search
strategy.

The primality check is measured separately. Three composite inputs are
tested. The seeded-random strategy uses five seed values. For each seed,
the best of five timing repetitions is retained; the minimum, median and
maximum of those five best times are reported.

The comparison concerns factor search only. It does not measure complete
factorisation, including all preprocessing and recursive factorisation
steps.

### Results

Execution time in milliseconds:

| Input | Primality check | Deterministic search | Random minimum | Random median | Random maximum |
|---:|---:|---:|---:|---:|---:|
| 1,000,036,000,099 | 0.0058 | 0.2171 | 0.2167 | 0.4667 | 0.7610 |
| 100,000,980,001,501 | 0.0072 | 0.8387 | 0.4662 | 0.8363 | 3.0135 |
| 1,050,809,297,549,059,047,257 | 0.0340 | 21.5145 | 41.4371 | 60.0058 | 83.7146 |

### Observations

- The deterministic strategy is close to the median seeded-random result
  for the first two inputs.
- For the 47-bit input, the fastest seeded-random result is faster than
  the deterministic result, but the random median is very similar.
- For the 70-bit input, the deterministic search is faster than all five
  seeded-random results in this experiment.
- The results illustrate input-dependent variation rather than a general
  advantage for either strategy.
- The reported random minimum, median and maximum are calculated from
  five best-of-five measurements. They are not estimates of the expected
  runtime over all possible seeds.
- The separately measured primality check is not included in the
  factor-search times.

Reproduction command: `python benchmarks/benchmark_pollard_strategies.py`

## Prime-adic, factorial and binomial valuations

### Methodology

This experiment measures the execution time of the three valuation
functions:

- `p_adic_valuation(n, p)`
- `factorial_valuation(n, p)`
- `binomial_valuation(n, k, p)`

For each input, the benchmark first calibrates the number of calls
to approximately 0.1 seconds per repetition. It then reports the
best average execution time over seven repetitions in microseconds
per call. The number of calls is capped at 100,000 per repetition.

The inputs increase in size to illustrate how the implementations scale.
The factorial and binomial valuation functions use Legendre's formula
and do not construct factorials or binomial coefficients.

The benchmark reports the computed result alongside each measurement.
Correctness is independently covered by the unit tests, which compare
the functions against direct calculations for manageable input sizes.

### Results

Execution time in microseconds per call:

**Prime-adic valuation**

| Input exponent | Prime | Time (us) | Result |
|---:|---:|---:|---:|
| 100 | 2 | 16.6006 | 100 |
| 1,000 | 3 | 1,030.2896 | 1,000 |
| 5,000 | 5 | 32,556.7675 | 5,000 |
| 10,000 | 2 | 30,265.3057 | 10,000 |

**Factorial valuation**

| n | Prime | Time (us) | Result |
|---:|---:|---:|---:|
| 1,000 | 2 | 1.8343 | 994 |
| 100,000 | 2 | 2.4818 | 99,994 |
| 10,000,000 | 2 | 2.9756 | 9,999,992 |
| 1,000,000,000 | 2 | 3.4504 | 999,999,987 |

**Binomial valuation**

| n | k | Prime | Time (us) | Result |
|---:|---:|---:|---:|---:|
| 1,000 | 500 | 2 | 5.7055 | 6 |
| 100,000 | 50,000 | 2 | 7.3877 | 6 |
| 10,000,000 | 5,000,000 | 2 | 9.1834 | 8 |
| 1,000,000,000 | 500,000,000 | 2 | 10.3489 | 13 |

### Observations

- `p_adic_valuation` uses repeated division. Its running time
  therefore depends on the exponent of the prime in the input and
  on the cost of arithmetic on increasingly large integers.
- `factorial_valuation` uses Legendre's formula, repeatedly dividing
  the argument by the prime. Its running time grows logarithmically
  with n in terms of the number of divisions.
- `binomial_valuation` applies Legendre's formula to n, k and n-k.
  It avoids constructing the potentially enormous binomial coefficient.
- The factorial valuation remains below 3.5 microseconds per call
  for the tested inputs, including n = 1,000,000,000.
- The binomial valuation remains below 13 microseconds per call
  for the tested inputs, including n = 1,000,000,000.
- These measurements demonstrate the practical benefit of using
  valuation formulae rather than explicitly constructing factorials
  and binomial coefficients.
- Timings depend on the machine, Python implementation and system load.
  They should be interpreted as measurements of this implementation,
  not universal performance guarantees.

Reproduction command: `python benchmarks/benchmark_valuation.py`

## Cyclotomic polynomials and fields

Cached cyclotomic polynomial lookup and exact arithmetic in cyclotomic
fields were benchmarked against SymPy 1.14.0.

### Methodology

The tested indices are 5, 10, 20, 30, 60, 100 and 120. Their corresponding
cyclotomic polynomial degrees are 4, 4, 8, 8, 16, 40 and 32.

Five repetitions are performed, and the median execution time per call is
reported in milliseconds. Garbage collection is run before each measurement
series.

The library caches constructed cyclotomic polynomials. Consequently, repeated
calls primarily measure cache-hit performance after initial construction.
These figures are cached lookup times, not cold construction times. The
SymPy reference constructs its polynomial during each timed call.

The library returns coefficient tuples directly. The SymPy reference
converts polynomial coefficients to ascending-order tuples inside the timed
function, so that conversion is included in its measurements.

The field-arithmetic benchmark measures addition and multiplication in
the quotient field defined by the cyclotomic polynomial. The reduction
benchmark reduces input polynomials whose degrees are four times the
degree of the corresponding cyclotomic polynomial.

For field arithmetic, the SymPy reference constructs the modulus inside
the timed function, while the library reuses its cached modulus. For
polynomial reduction, the SymPy modulus is constructed once before timing
and reused; the library retrieves its cached cyclotomic polynomial.
SymPy results are converted to rational coefficient tuples as part of
the timed operation.

All benchmark cases verify exact equality of the results before timing.
Polynomial lookup and reduction use 1,000 and 20 calls per repetition,
respectively. Field arithmetic uses 20 calls per repetition, while
multiplicative inversion uses five calls per repetition.

### Cyclotomic polynomial lookup (cached)

Execution time in milliseconds per call:

| Index | Degree | Our implementation | SymPy | Speedup (SymPy / ours) |
|---:|---:|---:|---:|---:|
| 5 | 4 | 0.000155 | 0.018382 | 118.87x |
| 10 | 4 | 0.000162 | 0.024465 | 150.91x |
| 20 | 8 | 0.000160 | 0.028966 | 180.76x |
| 30 | 8 | 0.000161 | 0.037702 | 233.97x |
| 60 | 16 | 0.000161 | 0.046276 | 287.35x |
| 100 | 40 | 0.000156 | 0.052428 | 336.88x |
| 120 | 32 | 0.000159 | 0.065075 | 409.42x |

### Cyclotomic field arithmetic

Execution time in milliseconds per call:

| Index | Operation | Our implementation | SymPy | Speedup (SymPy / ours) |
|---:|---|---:|---:|---:|
| 5 | Addition | 0.006447 | 0.126228 | 19.58x |
| 5 | Multiplication | 0.044594 | 0.168466 | 3.78x |
| 10 | Addition | 0.006451 | 0.141837 | 21.99x |
| 10 | Multiplication | 0.044321 | 0.187696 | 4.24x |
| 20 | Addition | 0.011456 | 0.151642 | 13.24x |
| 20 | Multiplication | 0.165826 | 0.299012 | 1.80x |
| 30 | Addition | 0.011455 | 0.182489 | 15.93x |
| 30 | Multiplication | 0.166093 | 0.326686 | 1.97x |
| 60 | Addition | 0.020973 | 0.198387 | 9.46x |
| 60 | Multiplication | 0.643142 | 0.735204 | 1.14x |
| 100 | Addition | 0.050642 | 0.208338 | 4.11x |
| 100 | Multiplication | 3.974246 | 3.243269 | 0.82x |
| 120 | Addition | 0.040608 | 0.233593 | 5.75x |
| 120 | Multiplication | 2.587833 | 2.268293 | 0.88x |

### Cyclotomic polynomial reduction

Execution time in milliseconds per call:

| Index | Input degree | Our implementation | SymPy | Speedup (SymPy / ours) |
|---:|---:|---:|---:|---:|
| 5 | 16 | 0.104616 | 0.138600 | 1.33x |
| 10 | 16 | 0.105905 | 0.145452 | 1.37x |
| 20 | 32 | 0.351157 | 0.408932 | 1.16x |
| 30 | 32 | 0.352153 | 0.412503 | 1.17x |
| 60 | 64 | 1.289019 | 1.343789 | 1.04x |
| 100 | 160 | 7.299858 | 7.011061 | 0.96x |
| 120 | 128 | 4.729205 | 4.602801 | 0.97x |

### Cyclotomic field multiplicative inversion

The multiplicative-inversion benchmark compares
`cyclotomic_field_inverse(n, alpha)` with SymPy's polynomial `invert`
operation modulo the corresponding cyclotomic polynomial.

For each index, the input polynomial and modulus are constructed before
timing. Both implementations are checked for exact agreement, and the
resulting product is verified to be congruent to one modulo the modulus.
The SymPy result is converted to a tuple of `Fraction` coefficients as
part of its timed operation. Each measurement uses five repetitions of
five calls, with the median reported.

| Index n | Field degree | Library (ms) | SymPy (ms) | SymPy / library |
|---:|---:|---:|---:|---:|
| 5 | 4 | 0.112026 | 0.120836 | 1.08x |
| 10 | 4 | 0.157424 | 0.144369 | 0.92x |
| 20 | 8 | 0.450772 | 0.360269 | 0.80x |
| 30 | 8 | 0.527678 | 0.402058 | 0.76x |
| 60 | 16 | 3.007827 | 2.012579 | 0.67x |
| 100 | 40 | 9.929411 | 5.846143 | 0.59x |
| 120 | 32 | 37.158822 | 20.594325 | 0.55x |

SymPy is faster for every tested degree above four. At index 100, the
library takes approximately 1.70 times as long; at index 120, approximately
1.80 times as long. This is a potential optimisation opportunity, not a
correctness issue.

### Observations

- Cached polynomial lookup is very fast, but these measurements do not
  quantify the cost of constructing a previously unseen polynomial.
- Field addition is faster than the SymPy reference for all tested indices.
- Field multiplication is faster for indices 5 through 60; SymPy is faster
  for indices 100 and 120.
- Polynomial reduction is faster for indices 5 through 60; SymPy is slightly
  faster for indices 100 and 120.
- Multiplicative inversion is close to SymPy for degree-four fields, while
  SymPy is faster for all tested degrees above four.
- In the field-arithmetic benchmark, the library reuses cached cyclotomic
  moduli, whereas the SymPy reference constructs the modulus inside each
  timed operation. In the reduction benchmark, both implementations reuse
  a precomputed modulus. These timings reflect the respective workflows
  and are not an isolated comparison of arithmetic algorithms.
- These results apply only to the tested indices, operations and environment.
  They do not establish a general performance ranking.

Reproduce the measurements with
`python benchmarks/benchmark_cyclotomic.py`.

## Quadratic fields

This benchmark compares exact arithmetic in quadratic fields against SymPy. It covers addition, multiplication and multiplicative inversion in

$$
\mathbb{Q}(\sqrt{d}) \cong \mathbb{Q}[x]/(x^2-d).
$$

The tested radicands are $$d \in \{2,5,-1,-3,6,13\}$$. All coefficients are rational numbers represented by `Fraction`.

For each operation, exact results are checked against SymPy before timing. The benchmark reports the median of five repetitions, with 1,000 calls per repetition. Garbage collection is explicitly run before each measurement series. The comparison measures complete API workflows: the SymPy timings include polynomial reduction and conversion back to coefficient pairs, whereas the library uses direct coordinate formulae. The results should therefore be interpreted as practical API-level comparisons rather than isolated algorithm timings.

### Addition and multiplication

| d | Operation | Library (ms) | SymPy (ms) | Speed-up |
|---:|---|---:|---:|---:|
| 2 | Addition | 0.002315 | 0.014035 | 6.06x |
| 2 | Multiplication | 0.005438 | 0.030281 | 5.57x |
| 5 | Addition | 0.002340 | 0.013998 | 5.98x |
| 5 | Multiplication | 0.005348 | 0.030592 | 5.72x |
| -1 | Addition | 0.002267 | 0.013350 | 5.89x |
| -1 | Multiplication | 0.005143 | 0.028367 | 5.52x |
| -3 | Addition | 0.002185 | 0.013149 | 6.02x |
| -3 | Multiplication | 0.005124 | 0.028689 | 5.60x |
| 6 | Addition | 0.002280 | 0.013661 | 5.99x |
| 6 | Multiplication | 0.005234 | 0.029041 | 5.55x |
| 13 | Addition | 0.002247 | 0.013535 | 6.03x |
| 13 | Multiplication | 0.005238 | 0.028993 | 5.53x |

### Multiplicative inversion

| d | Library (ms) | SymPy (ms) | Speed-up |
|---:|---:|---:|---:|
| 2 | 0.006545 | 0.075246 | 11.50x |
| 5 | 0.006578 | 0.077247 | 11.74x |
| -1 | 0.006325 | 0.075244 | 11.90x |
| -3 | 0.006452 | 0.075491 | 11.70x |
| 6 | 0.006570 | 0.077163 | 11.74x |
| 13 | 0.006608 | 0.076947 | 11.65x |

### Observations

In these measurements, the library is faster than SymPy for every tested operation and radicand. Addition is approximately 5.9–6.1 times faster, multiplication 5.5–5.7 times faster, and inversion 11.5–11.9 times faster.

The results reflect the compact coordinate representation and direct arithmetic formulae used by the library. They do not establish general performance superiority over SymPy: the comparison is limited to these inputs, operations and benchmark environment.

Reproduce the benchmark with `python benchmarks/benchmark_quadratic_field.py`.
