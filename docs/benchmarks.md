# Benchmark Results

## Purpose and methodology

This document records performance measurements for the Number Theory Library.
The benchmarks compare selected library operations with Python's built-in
functions or SymPy 1.14.0 where an appropriate reference exists.

All measurements are environment-dependent. They are intended for comparative
analysis of the tested inputs, not as universal performance guarantees.

### Environment

The latest benchmark run used:

- Python 3.14.10
- SymPy 1.14.0

Benchmarks that do not use SymPy report only the Python version.

### Measurement conventions

The benchmark scripts use different measurement procedures. Depending on the
operation, they report the median or minimum of repeated measurements.
The number of calls per repetition also varies with the benchmark.

The reported time is normally per call. Units are stated in each table.
Some experiments deliberately measure cached operations, while others clear
SymPy caches or construct reference objects during timing. These differences
are described in the relevant sections.

Correctness checks are performed before timing where implemented by the
benchmark. The benchmark results should not be interpreted as a controlled
comparison of isolated algorithms when the measured API workflows differ.

## Greatest common divisor

The iterative and recursive Euclidean algorithms are compared with Python's
built-in `math.gcd`.

Five repetitions are performed, and the median time per call is reported.
Each repetition uses 10,000 calls for the Small case, 1,000 for Medium and
Large, and 100 for Very large.

| Input size | Iterative (µs) | Recursive (µs) | `math.gcd` (µs) |
|---|---:|---:|---:|
| Small | 0.3182 | 1.0045 | 0.0656 |
| Medium | 0.4274 | 1.0913 | 0.1731 |
| Large | 0.7564 | 1.4205 | 0.4966 |
| Very large | 5.5517 | 6.2373 | 5.2626 |

The iterative implementation is consistently faster than the recursive
implementation. Python's built-in function is fastest in all four cases.
The relative difference becomes smaller for the largest integers.

Reproduction: `python benchmarks/benchmark_gcd.py`

## Least common multiple

The library's `lcm` is compared with Python's `math.lcm`. Five repetitions
are performed, and the median time per call is reported.

| Input size | Library (µs) | `math.lcm` (µs) |
|---|---:|---:|
| Small | 0.6035 | 0.0979 |
| Medium | 0.8549 | 0.2799 |
| Large | 1.4982 | 1.0204 |
| Very large | 13.5853 | 12.0294 |

`math.lcm` is faster in all tested cases. The difference is largest for
small inputs and narrows for very large integers.

Reproduction: `python benchmarks/benchmark_lcm.py`

## Jacobi symbol

The library's Jacobi symbol is compared with SymPy's `jacobi_symbol`.
For each case, 100 distinct numerators are evaluated. Seven repetitions
are performed, and the minimum time per input is reported in milliseconds.
SymPy's internal cache is cleared before each SymPy repetition.

| Starting numerator | Denominator | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|---:|
| 123 | 999 | 0.000783 | 0.046636 | 59.55x |
| 123456 | 999983 | 0.001386 | 0.049943 | 36.05x |
| 123456789 | 1000036000099 | 0.002235 | 0.052168 | 23.34x |
| 123456789 | 1000000007 | 0.001473 | 0.048856 | 33.17x |

The library is faster in all four tested cases. These measurements include
the complete public operation and are specific to the selected inputs.

Reproduction: `python benchmarks/benchmark_jacobi.py`

## Legendre symbol

The library's Legendre symbol is compared with SymPy's `legendre_symbol`.
Each case evaluates 100 distinct numerators. Seven repetitions are performed,
and the minimum time per input is reported in milliseconds. SymPy's cache is
cleared before each repetition.

The measurements include the library's primality check through `is_prime`.

| Starting numerator | Prime denominator | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|---:|
| 2 | 101 | 0.003312 | 0.046498 | 14.04x |
| 123 | 999983 | 0.008143 | 0.045606 | 5.60x |
| 123456789 | 1000000007 | 0.011979 | 0.047248 | 3.94x |
| 123456789 | 1000000009 | 0.012122 | 0.045837 | 3.78x |

The library is faster in all four cases. The measured advantage decreases
for the larger prime denominators. The primality check contributes to the
cost of the public operation.

Reproduction: `python benchmarks/benchmark_legendre.py`

## Multiplicative order

The library's multiplicative order is compared with SymPy's `n_order` and
a naive consecutive-exponent implementation. The median of five repetitions
is reported. The optimised library and SymPy methods use 500 calls per
repetition; the naive method uses 100.

| Modulus | Order | Library (ms) | SymPy (ms) | Naive (ms) |
|---:|---:|---:|---:|---:|
| 101 | 100 | 0.007240 | 0.005053 | 0.012267 |
| 1009 | 504 | 0.013041 | 0.006264 | 0.109905 |
| 10007 | 5003 | 0.010322 | 0.009469 | 1.553623 |
| 100003 | 100002 | 0.018369 | 0.018576 | 49.902593 |

SymPy is faster in the first three cases, while the library is marginally
faster in the final case. The library is substantially faster than the naive
method as the order grows.

### Primitive root enumeration

The library's enumeration is compared with a SymPy-based enumeration.
SymPy's single-root discovery is also measured separately. Each method uses
three calls per repetition; the median of five repetitions is reported.

| Modulus | Root count | Library (ms) | SymPy enumeration (ms) | SymPy single root (ms) |
|---:|---:|---:|---:|---:|
| 101 | 40 | 0.057020 | 0.013709 | 0.003729 |
| 257 | 128 | 0.181566 | 0.041132 | 0.003505 |
| 1009 | 288 | 0.647985 | 0.154184 | 0.008140 |
| 10007 | 5002 | 9.206250 | 2.440249 | 0.007739 |
| 100003 | 28560 | 72.997041 | 23.533980 | 0.010950 |

SymPy-based enumeration is faster in every case. Single-root discovery
produces a different result from enumeration and should not be treated as
an equivalent operation.

Reproduction: `python benchmarks/benchmark_multiplicative_order.py`

## Generalised Chinese Remainder Theorem

The library's generalised CRT is compared with SymPy's `crt`. Five
repetitions are performed, and the median time per call is reported.
The benchmark includes pairwise coprime systems, consistent non-coprime
systems and scaling tests. The default is 500 calls per repetition, reduced
for the largest scaling cases. Correctness is checked before timing.

### Pairwise coprime moduli

| Congruences | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 4 | 0.004355 | 0.006682 | 1.53x |
| 10 | 0.013866 | 0.018837 | 1.36x |
| 20 | 0.029953 | 0.038786 | 1.29x |

### Consistent non-coprime moduli

| Congruences | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 3 | 0.002809 | 0.006502 | 2.31x |
| 4 | 0.003555 | 0.008628 | 2.43x |
| 5 | 0.004211 | 0.012328 | 2.93x |

### Scaling

| Congruences | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 10 | 0.018539 | 0.021113 | 1.14x |
| 25 | 0.051986 | 0.065259 | 1.26x |
| 50 | 0.121242 | 0.148132 | 1.22x |
| 100 | 0.304263 | 0.376795 | 1.24x |

The library is faster in all tested cases. The advantage is modest for
larger systems and should not be generalised beyond these inputs.

Reproduction: `python benchmarks/benchmark_chinese_remainder.py`

## Primality testing

The exact `is_prime` implementation and probabilistic `is_probable_prime`
are compared with SymPy's `isprime`. Five repetitions are performed and
the median time per call is reported in microseconds. The probabilistic
test uses 40 Miller-Rabin rounds.

### Exact primality testing

| Input | Library (µs) | SymPy (µs) | Library / SymPy |
|---|---:|---:|---:|
| Small prime | 4.3961 | 0.9834 | 4.47x |
| Small composite | 0.4432 | 0.3427 | 1.29x |
| Medium prime | 7.5652 | 3.3606 | 2.25x |
| Medium composite | 1.8450 | 3.6727 | 0.50x |
| Large prime | 11.6509 | 3.8595 | 3.02x |
| Large composite | 0.3881 | 0.3060 | 1.27x |

The library is slower for the three prime cases and the small and large
composite cases, but faster for the medium composite case.

### Probabilistic primality testing

| Input | Library (µs) | SymPy (µs) | Library / SymPy |
|---|---:|---:|---:|
| 127-bit prime | 1292.9768 | 54.1857 | 23.86x |
| Large composite | 43.2068 | 17.7214 | 2.44x |

The probabilistic implementation is slower in both tested cases.

### Miller-Rabin and Solovay-Strassen

Both library tests use 40 rounds. Five repetitions are performed, and the
median time per call is reported in microseconds.

| Input | Miller-Rabin (µs) | Solovay-Strassen (µs) | SymPy (µs) |
|---|---:|---:|---:|
| 127-bit prime | 1382.8050 | 2232.2761 | 54.7340 |
| Large composite | 44.0440 | 34.5366 | 17.7540 |

Miller-Rabin is faster for the prime input; Solovay-Strassen is faster for
the composite input. SymPy is faster in both cases. These two inputs do not
establish a general ranking of the algorithms.

Reproduction:
- `python benchmarks/benchmark_primality.py`
- `python benchmarks/benchmark_solovay_strassen.py`

## Carmichael number detection

The library's `is_carmichael_number` is compared with a SymPy-based
implementation of Korselt's criterion using `factorint`. Eight inputs
are tested. Both implementations are checked before timing. Seven
repetitions of one call are performed, and the minimum time is reported.

| Input | Carmichael? | Library (ms) | SymPy reference (ms) | Speedup |
|---:|:---:|---:|---:|---:|
| 561 | Yes | 0.0021 | 0.0030 | 1.4155x |
| 1,105 | Yes | 0.0022 | 0.0029 | 1.3260x |
| 41,041 | Yes | 0.0024 | 0.0031 | 1.3052x |
| 825,265 | Yes | 0.0027 | 0.0035 | 1.3041x |
| 321,197,185 | Yes | 0.0034 | 0.0045 | 1.3252x |
| 341 | No | 0.0020 | 0.0027 | 1.3792x |
| 5,610 | No | 0.0022 | 0.0032 | 1.4508x |
| 1,000,036,000,099 | No | 0.0303 | 0.0723 | 2.3853x |

The library is faster in all eight tested cases. This is a small, selected
input set and does not establish a general advantage.

Reproduction: `python benchmarks/benchmark_carmichael_number.py`

## Carmichael's lambda function

The library's `carmichael_lambda` is compared with SymPy's `reduced_totient`.
Seven repetitions are performed. The library uses three calls per repetition;
SymPy uses one, with its cache cleared before each repetition. The minimum
time is reported. This difference in call counts should be considered when
interpreting close results.

| Input | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 999 | 0.0024 | 0.0376 | 15.65x |
| 999983 | 0.0081 | 0.0436 | 5.39x |
| 1000036000099 | 0.0312 | 0.1096 | 3.51x |
| 1000000007 | 0.0110 | 0.0404 | 3.67x |

The library is faster for all four selected inputs. The results should be
read together with the asymmetric call counts and cache handling.

Reproduction: `python benchmarks/benchmark_carmichael.py`

## Divisor-counting function

The library's `tau` is compared with SymPy's `divisor_count`. Five
repetitions are performed, and the median time per call is reported.
SymPy's prime sieve is reset before each measurement.

| Input | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 999 | 0.0019 | 0.0034 | 1.76x |
| 999983 | 0.0078 | 0.0332 | 4.24x |
| 1000036000099 | 0.0333 | 0.0728 | 2.18x |
| 1000000007 | 0.0107 | 0.0669 | 6.24x |

The library is faster in all four tested cases. The results apply to the
selected inputs and measurement procedure.

Reproduction: `python benchmarks/benchmark_divisor_count.py`

## Sum-of-divisors function

The library's `sigma` is compared with SymPy's `divisor_sigma`. Five
repetitions are performed, and the median time per call is reported.
SymPy's cache is cleared before each measurement. Results are checked
before timing.

| Input | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 999 | 0.0024 | 0.0575 | 24.09x |
| 999983 | 0.0084 | 0.0695 | 8.30x |
| 1000036000099 | 0.0411 | 0.1578 | 3.84x |
| 1000000007 | 0.0112 | 0.0659 | 5.89x |

The library is faster in all four tested cases.

Reproduction: `python benchmarks/benchmark_divisor_sum.py`

## Prime factorisation

The library's `prime_factorisation` is compared with SymPy's `factorint`.
The benchmark measures the best of five repetitions, with one call per
repetition. Exact factorisations are compared before timing.

| Input | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 999999937 | 0.012 | 0.061 | 4.941x |
| 1000036000099 | 0.031 | 0.072 | 2.315x |
| 1000000007 | 0.011 | 0.059 | 5.643x |
| 9999991 | 0.009 | 0.060 | 6.761x |
| 1000002936999811 | 0.601 | 0.073 | 0.122x |
| 10007000070049 | 0.078 | 0.072 | 0.925x |
| 10000300700021 | 0.311 | 0.073 | 0.237x |
| 100000980001501 | 0.034 | 0.069 | 2.043x |
| 1050809297549059047257 | 0.107 | 0.073 | 0.685x |

The library is faster in five cases and slower in four. Its performance
depends strongly on the input factor structure. In particular, the results
do not support a general claim that the library outperforms SymPy.

Reproduction: `python benchmarks/benchmark_factorisation.py`

## Modular exponentiation

The library's `modular_pow` is compared with Python's three-argument `pow`.
Five repetitions are performed, and the median time per call is reported.
The number of calls per repetition varies with input size.

| Input size | Library (µs) | Python `pow` (µs) | Library / `pow` |
|---|---:|---:|---:|
| Small | 0.8387 | 0.1912 | 4.39x |
| Medium | 26.3003 | 17.3755 | 1.51x |
| Large | 429.3702 | 333.4424 | 1.29x |
| Very large | 31230.1350 | 24454.9002 | 1.28x |

Python's built-in operation is faster in every tested case. The relative
difference decreases for larger inputs.

Reproduction: `python benchmarks/benchmark_modular_exponentiation.py`

## Modular inverse

The library's `mod_inverse` is compared with `pow(a, -1, modulus)`.
The inputs are coprime, so all inverses exist. Five repetitions are
performed, and the median time per call is reported.

| Input size | Library (µs) | Python `pow` (µs) | Library / `pow` |
|---|---:|---:|---:|
| Small | 0.8464 | 0.1932 | 4.38x |
| Medium | 1.9579 | 0.6023 | 3.25x |
| Large | 2.5112 | 0.9613 | 2.61x |
| Very large | 12.9855 | 6.1188 | 2.12x |

Python's built-in modular inverse is faster in all tested cases.

Reproduction: `python benchmarks/benchmark_modular_inverse.py`

## Sieve of Eratosthenes

The library's sieve is compared with SymPy's `primerange`. The minimum
of five repetitions is reported, with one call per repetition. SymPy's
iterator is materialised as a list, so result construction is included.

| Limit | Library (ms) | SymPy (ms) | Speedup | Number of primes |
|---:|---:|---:|---:|---:|
| 1,000 | 0.045 | 0.156 | 3.43x | 168 |
| 10,000 | 0.502 | 2.103 | 4.19x | 1,229 |
| 100,000 | 5.809 | 35.168 | 6.05x | 9,592 |
| 1,000,000 | 85.823 | 537.588 | 6.26x | 78,498 |

The prime lists are checked for exact equality. The library is faster in
all four cases. The library includes the upper limit while SymPy's
`primerange` excludes it; all tested limits are composite, so this does
not change the results.

Reproduction: `python benchmarks/benchmark_sieve.py`

## Euler's totient function

The library's `euler_totient` is compared with SymPy's `totient`.
Five repetitions are performed, and the median time per call is reported.
SymPy's cache is cleared before each measurement.

| Input | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 999 | 0.003 | 0.061 | 19.343x |
| 999983 | 0.008 | 0.108 | 13.091x |
| 1000036000099 | 0.031 | 0.143 | 4.557x |
| 1000000007 | 0.011 | 0.066 | 6.043x |
| 1000002936999811 | 0.597 | 0.134 | 0.224x |

The library is faster in four cases but slower for the largest tested
semiprime. Complete function timings include factorisation costs.

Reproduction: `python benchmarks/benchmark_totient.py`

## Möbius function

The library's `mobius` is compared with SymPy's `mobius`. Five
repetitions are performed, and the median time per call is reported.
SymPy's cache is cleared before each measurement.

| Input | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 999 | 0.0023 | 0.1334 | 57.60x |
| 999983 | 0.0085 | 0.0650 | 7.62x |
| 1000036000099 | 0.0338 | 0.1655 | 4.89x |
| 1000000007 | 0.0113 | 0.1221 | 10.76x |

The library is faster in all four tested cases. These are complete
function timings and do not isolate factorisation from the Möbius
calculation.

Reproduction: `python benchmarks/benchmark_mobius.py`

## Bounded Fermat factorisation

This experiment compares bounded Fermat searches with Pollard-Brent.
The best of seven repetitions is reported, with one call per repetition.
The Fermat search uses limits of 10, 100, 1,000 and 10,000 iterations.

| Input | Bits | Limit | Fermat (ms) | Result | Pollard-Brent (ms) |
|---:|---:|---:|---:|:---:|---:|
| 1000036000099 | 40 | 10 | 0.0005 | Found | 0.2117 |
| 1000036000099 | 40 | 100 | 0.0005 | Found | 0.2117 |
| 1000036000099 | 40 | 1000 | 0.0005 | Found | 0.2117 |
| 1000036000099 | 40 | 10000 | 0.0005 | Found | 0.2117 |
| 100000980001501 | 47 | 10 | 0.0005 | Found | 0.8430 |
| 100000980001501 | 47 | 100 | 0.0005 | Found | 0.8430 |
| 100000980001501 | 47 | 1000 | 0.0005 | Found | 0.8430 |
| 100000980001501 | 47 | 10000 | 0.0005 | Found | 0.8430 |
| 10000300700021 | 44 | 10 | 0.0015 | Not found | 0.2694 |
| 10000300700021 | 44 | 100 | 0.0118 | Not found | 0.2694 |
| 10000300700021 | 44 | 1000 | 0.1540 | Not found | 0.2694 |
| 10000300700021 | 44 | 10000 | 1.6015 | Not found | 0.2694 |
| 1050809297549059047257 | 70 | 10 | 0.0008 | Found | 18.1491 |
| 1050809297549059047257 | 70 | 100 | 0.0008 | Found | 18.1491 |
| 1050809297549059047257 | 70 | 1000 | 0.0008 | Found | 18.1491 |
| 1050809297549059047257 | 70 | 10000 | 0.0008 | Found | 18.1491 |

Fermat succeeds quickly for three selected inputs, which have factors close
enough for the search. It does not find a factor for the 44-bit input.
Very short timings are close to the practical resolution of the measurement.

Reproduction: `python benchmarks/benchmark_fermat_factorisation.py`

## Pollard-Brent block-size comparison

The experiment compares block sizes 32, 64, 128, 256 and 512. The best
of five repetitions is reported, with one call per repetition.

| Input | 32 (ms) | 64 (ms) | 128 (ms) | 256 (ms) | 512 (ms) |
|---:|---:|---:|---:|---:|---:|
| 1000036000099 | 0.2034 | 0.2128 | 0.2142 | 0.2535 | 0.2536 |
| 1000002936999811 | 0.5360 | 0.5315 | 0.5280 | 0.5274 | 0.5285 |

The fastest block size differs between the two inputs. The results do not
establish one universally optimal setting.

Reproduction: `python benchmarks/benchmark_pollard_brent.py`

## Pollard p-1 factorisation

Pollard p-1 is compared with Pollard-Brent on four composite inputs.
The best of seven repetitions is reported. Several starting bases are
tested, and the fastest successful base is reported for each bound.
This is an optimistic measurement rather than an expected runtime when
a suitable base is not known in advance.

| Input | Bound | Pollard p-1 (ms) | Result | Pollard-Brent (ms) |
|---:|---:|---:|:---:|---:|
| 1000036000099 | 100 | — | Not found | 0.2118 |
| 1000036000099 | 1000 | 0.1694 | Found | 0.2118 |
| 1000036000099 | 10000 | 1.7223 | Found | 0.2118 |
| 1000036000099 | 100000 | 18.0002 | Found | 0.2118 |
| 100000980001501 | 100 | — | Not found | 0.8477 |
| 100000980001501 | 1000 | — | Not found | 0.8477 |
| 100000980001501 | 10000 | 1.8950 | Found | 0.8477 |
| 100000980001501 | 100000 | — | Not found | 0.8477 |
| 10000300700021 | 100 | — | Not found | 0.2704 |
| 10000300700021 | 1000 | — | Not found | 0.2704 |
| 10000300700021 | 10000 | 1.7902 | Found | 0.2704 |
| 10000300700021 | 100000 | 18.6152 | Found | 0.2704 |
| 1050809297549059047257 | 100 | — | Not found | 18.1491 |
| 1050809297549059047257 | 1000 | — | Not found | 18.1491 |
| 1050809297549059047257 | 10000 | — | Not found | 18.1491 |
| 1050809297549059047257 | 100000 | — | Not found | 18.1491 |

The effectiveness of p-1 depends on the factor structure, especially the
smoothness of a prime factor minus one. Increasing the bound does not
guarantee success.

Reproduction: `python benchmarks/benchmark_pollard_p_minus_1.py`

## Pollard-Brent seed sensitivity

Nine seeds are tested on three composite inputs. The best of five
repetitions is reported for each seed. The step budget is 2,000,000,
which is higher than the production implementation's 250,000-step limit
per attempt.

| Seed | 40-bit (ms) | 47-bit (ms) | 70-bit (ms) |
|---:|---:|---:|---:|
| 0 | 0.7617 | 0.8001 | 77.5585 |
| 1 | 0.2177 | 0.8350 | 55.7088 |
| 2 | 0.7225 | 3.1046 | 40.7887 |
| 3 | 0.2149 | 0.9088 | 59.7644 |
| 4 | 0.4687 | 0.4636 | 52.4295 |
| 42 | 0.4288 | 0.1451 | 53.0830 |
| 12345 | 0.8472 | 1.0167 | 116.0973 |
| 2026 | 0.2109 | 0.8343 | 17.3293 |
| 65537 | 0.4711 | 0.2360 | 33.2909 |

All tested attempts succeeded. Runtime varies substantially by seed,
especially for the 70-bit input. No seed is consistently best.

Reproduction: `python benchmarks/benchmark_pollard_seeds.py`

## Deterministic and seeded-random Pollard-Brent strategies

The deterministic strategy is compared with a seeded-random search.
The primality check and deterministic search each use the best of five
repetitions. For each of five seeds, the best of five repetitions is
retained; the minimum, median and maximum of those five values are reported.

| Input | Primality (ms) | Deterministic (ms) | Random min (ms) | Random median (ms) | Random max (ms) |
|---:|---:|---:|---:|---:|---:|
| 1000036000099 | 0.0058 | 0.2144 | 0.2161 | 0.4693 | 0.7681 |
| 100000980001501 | 0.0071 | 0.8387 | 0.4663 | 0.8345 | 3.0021 |
| 1050809297549059047257 | 0.0340 | 17.3118 | 38.9313 | 52.3612 | 72.2387 |

The deterministic strategy is competitive with the random median for the
first two inputs and faster than all five random seeds for the 70-bit input.
The experiment measures factor search, not complete factorisation.

Reproduction: `python benchmarks/benchmark_pollard_strategies.py`

## Prime-adic, factorial and binomial valuations

The valuation benchmark calibrates the number of calls to approximately
0.1 seconds per repetition, capped at 100,000 calls. The minimum of seven
repetitions is reported in microseconds per call.

### Prime-adic valuation

| Prime exponent in input | Prime | Time (µs) | Result |
|---:|---:|---:|---:|
| $$2^{100}$$ | 2 | 7.2939 | 100 |
| $$3^{1000}$$ | 3 | 431.0667 | 1000 |
| $$5^{5000}$$ | 5 | 13904.3371 | 5000 |
| $$2^{10000}$$ | 2 | 12427.3469 | 10000 |

The large variation reflects the size and arithmetic cost of the input
integers, not simply the valuation result.

### Factorial valuation

| n | Prime | Time (µs) | Result |
|---:|---:|---:|---:|
| 1000 | 2 | 0.7702 | 994 |
| 100000 | 2 | 1.0440 | 99994 |
| 10000000 | 2 | 1.3293 | 9999992 |
| 1000000000 | 2 | 1.5679 | 999999987 |

### Binomial valuation

| n | k | Prime | Time (µs) | Result |
|---:|---:|---:|---:|---:|
| 1000 | 500 | 2 | 2.3578 | 6 |
| 100000 | 50000 | 2 | 3.2019 | 6 |
| 10000000 | 5000000 | 2 | 4.0130 | 8 |
| 1000000000 | 500000000 | 2 | 4.7098 | 13 |

The factorial and binomial valuation functions use Legendre's formula and
avoid constructing factorials or binomial coefficients. Their measured
times remain low for the tested arguments.

Reproduction: `python benchmarks/benchmark_valuation.py`

## Cyclotomic polynomials and fields

The cyclotomic benchmark compares cached polynomial lookup, field addition,
multiplication, polynomial reduction and multiplicative inversion with
SymPy 1.14.0. Five repetitions are performed and the median time per call
is reported. Garbage collection is run before measurements.

The library caches cyclotomic polynomials. Lookup timings therefore measure
cache hits, not cold construction. The number of calls per repetition is
1,000 for lookup, 20 for field arithmetic and reduction, and 5 for inversion.
The timed workflows differ between implementations:

- For polynomial lookup, the library measures cache hits, while SymPy
  constructs the polynomial during the timed call. These are not
  equivalent construction-versus-lookup measurements.
- For field arithmetic, the library reuses its cached cyclotomic
  modulus, while the SymPy reference constructs the modulus inside
  the timed operation.
- For polynomial reduction, the library reuses its cached cyclotomic
  modulus, while the SymPy modulus is constructed before timing and reused.
- For inversion, the input polynomials and moduli are prepared before
  timing. Conversion of the SymPy result to coefficient tuples is
  included in its timed operation.

The results are practical API-level comparisons, not isolated
measurements of equivalent arithmetic algorithms.

### Cached polynomial lookup

| n | Degree | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|---:|
| 5 | 4 | 0.000158 | 0.019207 | 121.606x |
| 10 | 4 | 0.000156 | 0.026231 | 168.395x |
| 20 | 8 | 0.000161 | 0.030102 | 186.577x |
| 30 | 8 | 0.000165 | 0.039796 | 240.936x |
| 60 | 16 | 0.000165 | 0.051375 | 312.267x |
| 100 | 40 | 0.000162 | 0.051309 | 317.098x |
| 120 | 32 | 0.000165 | 0.064045 | 388.831x |

These are cached lookup measurements and should not be interpreted as
polynomial-construction timings.

### Field arithmetic

| n | Operation | Library (ms) | SymPy (ms) | Speedup |
|---:|---|---:|---:|---:|
| 5 | Addition | 0.006637 | 0.154198 | 23.233x |
| 5 | Multiplication | 0.045096 | 0.192660 | 4.272x |
| 10 | Addition | 0.006516 | 0.154496 | 23.709x |
| 10 | Multiplication | 0.047667 | 0.197926 | 4.152x |
| 20 | Addition | 0.011740 | 0.168025 | 14.312x |
| 20 | Multiplication | 0.183978 | 0.330824 | 1.798x |
| 30 | Addition | 0.012870 | 0.193292 | 15.019x |
| 30 | Multiplication | 0.184269 | 0.363258 | 1.971x |
| 60 | Addition | 0.022898 | 0.213035 | 9.304x |
| 60 | Multiplication | 0.689391 | 0.791149 | 1.148x |
| 100 | Addition | 0.052125 | 0.234426 | 4.497x |
| 100 | Multiplication | 4.328709 | 3.593185 | 0.830x |
| 120 | Addition | 0.042156 | 0.248935 | 5.905x |
| 120 | Multiplication | 2.778285 | 2.426050 | 0.873x |

Addition is faster in every case. Multiplication is faster through index
60, while SymPy is faster at indices 100 and 120.

### Polynomial reduction

| n | Input degree | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|---:|
| 5 | 16 | 0.117713 | 0.152438 | 1.295x |
| 10 | 16 | 0.117309 | 0.158645 | 1.352x |
| 20 | 32 | 0.383770 | 0.440592 | 1.148x |
| 30 | 32 | 0.386288 | 0.449349 | 1.163x |
| 60 | 64 | 1.395596 | 1.424206 | 1.021x |
| 100 | 160 | 8.048975 | 7.468976 | 0.928x |
| 120 | 128 | 5.244502 | 4.906959 | 0.936x |

The library is slightly faster through index 60; SymPy is faster at indices
100 and 120.

### Multiplicative inversion

| n | Degree | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|---:|
| 5 | 4 | 0.118685 | 0.123654 | 1.042x |
| 10 | 4 | 0.154948 | 0.150189 | 0.969x |
| 20 | 8 | 0.466611 | 0.370824 | 0.795x |
| 30 | 8 | 0.542473 | 0.419218 | 0.773x |
| 60 | 16 | 3.021690 | 2.029689 | 0.672x |
| 100 | 40 | 9.955452 | 5.862641 | 0.589x |
| 120 | 32 | 35.115551 | 20.596880 | 0.587x |

Inversion is close to SymPy at degree four, but SymPy is faster in all
higher-degree cases. The results identify possible optimisation areas,
not correctness problems.

Reproduction: `python benchmarks/benchmark_cyclotomic.py`

## Quadratic fields

Exact arithmetic in quadratic fields is compared with SymPy. The tested
radicands are 2, 5, -1, -3, 6 and 13. Five repetitions are performed,
with 1,000 calls per measurement and garbage collection before timing.
The median time per call is reported. Exact results are checked against
SymPy before timing. SymPy timings include its polynomial reduction and
conversion back to coefficient pairs, while the library uses direct
coordinate formulae.

### Addition and multiplication

| d | Operation | Library (ms) | SymPy (ms) | Speedup |
|---:|---|---:|---:|---:|
| 2 | Addition | 0.002357 | 0.014737 | 6.253x |
| 2 | Multiplication | 0.005636 | 0.030881 | 5.480x |
| 5 | Addition | 0.002410 | 0.014738 | 6.116x |
| 5 | Multiplication | 0.005782 | 0.030688 | 5.308x |
| -1 | Addition | 0.002274 | 0.014570 | 6.406x |
| -1 | Multiplication | 0.005926 | 0.031186 | 5.263x |
| -3 | Addition | 0.002360 | 0.015136 | 6.415x |
| -3 | Multiplication | 0.005653 | 0.030239 | 5.350x |
| 6 | Addition | 0.002462 | 0.016608 | 6.745x |
| 6 | Multiplication | 0.005718 | 0.031031 | 5.427x |
| 13 | Addition | 0.002443 | 0.014521 | 5.944x |
| 13 | Multiplication | 0.005901 | 0.032585 | 5.522x |

### Multiplicative inversion

| d | Library (ms) | SymPy (ms) | Speedup |
|---:|---:|---:|---:|
| 2 | 0.007469 | 0.082698 | 11.072x |
| 5 | 0.007253 | 0.084064 | 11.591x |
| -1 | 0.006989 | 0.081661 | 11.685x |
| -3 | 0.007011 | 0.082175 | 11.720x |
| 6 | 0.007356 | 0.083067 | 11.293x |
| 13 | 0.007141 | 0.082623 | 11.571x |

The library is faster in all tested operations and radicands. These
measurements compare complete API workflows and do not establish general
performance superiority over SymPy.

Reproduction: `python benchmarks/benchmark_quadratic_field.py`

## Minimal polynomials in quadratic and cyclotomic fields

This benchmark compares the library's exact minimal-polynomial functions
with SymPy 1.14.0. It contains six quadratic and seven cyclotomic cases.
Five repetitions of three calls are measured; the median time per call
is reported in milliseconds. Element construction and conversion of
SymPy results into coefficient tuples are excluded from timing.

The ambient field degree and the degree of the element's minimal polynomial
are reported separately. These results are retained from the previous
recorded benchmark run; this benchmark was not rerun during the latest
benchmark review.

### Quadratic fields

| Element | Field degree | Element degree | Library (ms) | SymPy (ms) | Speedup |
|---|---:|---:|---:|---:|---:|
| $$\sqrt2$$ | 2 | 2 | 0.0033 | 0.7172 | 219.008x |
| $$1+2\sqrt3$$ | 2 | 2 | 0.0032 | 0.9581 | 298.430x |
| $$(1+\sqrt5)/2$$ | 2 | 2 | 0.0084 | 1.7267 | 204.912x |
| $$3+2\sqrt7$$ | 2 | 2 | 0.0033 | 1.4536 | 437.267x |
| $$3$$ in $$\mathbb{Q}(\sqrt7)$$ | 2 | 1 | 0.0015 | 0.1566 | 103.486x |
| $$2+(3/2)i$$ | 2 | 2 | 0.0063 | 4.1617 | 665.698x |

### Cyclotomic fields

| Element | Field degree | Element degree | Library (ms) | SymPy (ms) | Speedup |
|---|---:|---:|---:|---:|---:|
| $$\zeta_5$$ | 4 | 4 | 0.5401 | 2.5770 | 4.771x |
| $$\zeta_5+\zeta_5^{-1}$$ | 4 | 2 | 0.5486 | 14.5494 | 26.520x |
| $$\zeta_8$$ | 4 | 4 | 0.5229 | 0.1914 | 0.366x |
| $$\zeta_8+\zeta_8^{-1}$$ | 4 | 2 | 0.5491 | 6.6643 | 12.136x |
| $$\zeta_{12}+\zeta_{12}^{-1}$$ | 4 | 2 | 0.6945 | 8.5797 | 12.354x |
| $$\zeta_{15}$$ | 8 | 8 | 6.2437 | 6.5839 | 1.054x |
| $$\zeta_{20}+\zeta_{20}^{-1}$$ | 8 | 4 | 6.7797 | 106.6693 | 15.734x |

The library is faster in all six recorded quadratic cases. In the
cyclotomic cases it is faster in six of seven; SymPy is faster for
$$\zeta_8$$, and the timings are close for $$\zeta_{15}$$. These results
compare the library's specialised algorithms with SymPy's general
minimal-polynomial machinery and should not be interpreted as a general
algorithmic ranking.

Reproduction: `python benchmarks/benchmark_minimal_polynomial.py`

## Polynomial resultants

The exact resultant benchmark compares the public subresultant
implementation with the independent Sylvester-matrix determinant
implementation and SymPy 1.14.0. Fourteen cases cover degrees from
one to eight, including reversed degree order, rational coefficients
and polynomials with a common root.

Five repetitions of 500 calls are measured, and the median time per
call is reported in milliseconds. Polynomial construction and
conversion of SymPy results to Fraction are excluded from timing.
All three implementations are checked for exact agreement before
measurements are taken.

| Case | Degrees | Determinant (ms) | Subresultant (ms) | SymPy (ms) | Determinant / subresultant |
|---|---:|---:|---:|---:|---:|
| Linear / linear | 1 / 1 | 0.0156 | 0.0220 | 0.0509 | 0.707x |
| Quadratic / linear | 2 / 1 | 0.0234 | 0.0234 | 0.0472 | 1.001x |
| Quadratic / quadratic | 2 / 2 | 0.0288 | 0.0237 | 0.0576 | 1.213x |
| Quadratic / cubic | 2 / 3 | 0.0292 | 0.0220 | 0.0437 | 1.330x |
| Cubic / quadratic | 3 / 2 | 0.0342 | 0.0246 | 0.0568 | 1.392x |
| Cubic / cubic | 3 / 3 | 0.0613 | 0.0276 | 0.0661 | 2.224x |
| Cubic / quartic | 3 / 4 | 0.0589 | 0.0292 | 0.0672 | 2.017x |
| Quartic / cubic | 4 / 3 | 0.0858 | 0.0320 | 0.0864 | 2.679x |
| Quartic / quartic | 4 / 4 | 0.1087 | 0.0361 | 0.1038 | 3.009x |
| Degree 5 / degree 5 | 5 / 5 | 0.2076 | 0.0420 | 0.1313 | 4.940x |
| Degree 6 / degree 5 | 6 / 5 | 0.2335 | 0.0460 | 0.1428 | 5.072x |
| Degree 8 / degree 7 | 8 / 7 | 0.4405 | 0.0572 | 0.1835 | 7.697x |
| Rational coefficients | 2 / 2 | 0.0316 | 0.0259 | 0.0611 | 1.218x |
| Common root | 2 / 1 | 0.0159 | 0.0150 | 0.0309 | 1.057x |

The subresultant implementation is numerically faster than the
determinant implementation in thirteen of the fourteen cases. The
determinant method is faster for linear / linear; quadratic /
linear is effectively tied at the displayed precision. The final
column reports determinant time divided by subresultant time:
values above one favour subresultants, while values below one
favour the determinant method. The largest ratio is approximately
7.7 for degrees 8 / 7 in this run.

A separate strategy benchmark compared a hybrid that selects
between determinant and subresultant methods. The hybrid did not
outperform the subresultant implementation consistently and offered
no compelling overall advantage. The public implementation
therefore uses subresultants throughout, while the determinant
implementation remains an independent correctness reference.

These timings describe the tested inputs and environment. They do
not establish universal performance guarantees.

Reproduction:

- `python benchmarks/benchmark_polynomial_resultant.py`
- `python benchmarks/benchmark_polynomial_resultant_strategies.py`

## Polynomial discriminants

The polynomial discriminant benchmark compares the public exact
implementation with SymPy 1.14.0. Ten cases cover degrees one to
eight, rational coefficients and a polynomial with a repeated root.
The zero and constant polynomials are tested separately and omitted
from timing because they are handled directly as special cases.

Five repetitions of 500 calls are measured, and the median time per
call is reported in milliseconds. Polynomial construction and
conversion of SymPy results to Fraction are excluded from timing.
Both implementations are checked for exact agreement before
measurements are taken.

| Case | Degree | Library (ms) | SymPy (ms) | SymPy / library |
|---|---:|---:|---:|---:|
| Linear | 1 | 0.0109 | 0.0177 | 1.628x |
| Quadratic | 2 | 0.0282 | 0.0239 | 0.848x |
| Quadratic, negative | 2 | 0.0280 | 0.0233 | 0.833x |
| Cubic | 3 | 0.0381 | 0.0529 | 1.387x |
| Quartic | 4 | 0.0403 | 0.0337 | 0.836x |
| Quintic | 5 | 0.0602 | 0.0989 | 1.642x |
| Degree 6 | 6 | 0.0641 | 0.1078 | 1.682x |
| Degree 8 | 8 | 0.0899 | 0.2248 | 2.502x |
| Rational coefficients | 2 | 0.0316 | 0.0342 | 1.081x |
| Repeated root | 3 | 0.0328 | 0.0252 | 0.767x |

The library is faster in six of the ten cases. The final column
reports SymPy time divided by library time: values above one favour
the library, while values below one favour SymPy. The largest
observed ratio is 2.502x for the degree-eight case.

Run `python benchmarks/benchmark_polynomial_discriminant.py` to
reproduce the measurements.


## Algebraic integers in quadratic and cyclotomic fields

The benchmark compares the library's specialised algebraic-integer
membership tests with a SymPy reference based on constructing the
minimal polynomial over the rationals. A number is an algebraic
integer precisely when its monic minimal polynomial has integer
coefficients.

The measurements use Python 3.14.10 and SymPy 1.14.0. Each reported
value is the median of five repetitions. Each repetition measures
1,000 library calls and 20 SymPy calls, with garbage collection
performed before timing. Times are milliseconds per call.

### Quadratic fields

| Field | Element | Minimal polynomial | Integer? | Library (ms) | SymPy (ms) | Ratio |
|---|---|---|---:|---:|---:|---:|
| $$\mathbb Q(\sqrt2)$$ | $$\sqrt2$$ | $$x^2-2$$ | Yes | 0.002025 | 0.872495 | 430.86x |
| $$\mathbb Q(\sqrt2)$$ | $$\sqrt2/2$$ | $$2x^2-1$$ | No | 0.002331 | 0.891618 | 382.43x |
| $$\mathbb Q(\sqrt5)$$ | $$(1+\sqrt5)/2$$ | $$x^2-x-1$$ | Yes | 0.004607 | 1.191046 | 258.54x |
| $$\mathbb Q(\sqrt5)$$ | $$\sqrt5/2$$ | $$4x^2-5$$ | No | 0.004327 | 0.896472 | 207.16x |

### Cyclotomic fields

| Field | Element | Minimal polynomial | Integer? | Library (ms) | SymPy (ms) | Ratio |
|---|---|---|---:|---:|---:|---:|
| $$\mathbb Q(\zeta_5)$$ | $$\zeta_5$$ | $$x^4+x^3+x^2+x+1$$ | Yes | 0.002557 | 2.823771 | 1104.29x |
| $$\mathbb Q(\zeta_5)$$ | $$1/2$$ | $$2x-1$$ | No | 0.001564 | 0.294490 | 188.33x |
| $$\mathbb Q(\zeta_8)$$ | $$\zeta_8$$ | $$x^4+1$$ | Yes | 0.002468 | 0.273130 | 110.65x |
| $$\mathbb Q(\zeta_8)$$ | $$\zeta_8/2$$ | $$16x^4+1$$ | No | 0.002507 | 1.647324 | 657.19x |

The library's field-specific tests are substantially faster in these
cases. This is not a like-for-like algorithm comparison: the library
checks integrality directly from the known integral basis, whereas
the SymPy reference constructs a minimal polynomial. The ratios
therefore describe these implementations and inputs, not a general
performance advantage over SymPy.

Reproduction: `python benchmarks/benchmark_algebraic_integers.py`

## Integral and fractional ideals in quadratic integer rings

The benchmark covers integral ideal construction, membership, norm, principal-ideal construction, sums and products. It also measures fractional ideal construction and normalisation, rational-coordinate membership, fractional norms, inverse-ideal construction and fractional ideal products.

The test ideal is $$I=(11,\omega-4)$$ in $$\mathbb Q(\sqrt5)$$, with HNF parameters $$(a,b,c)=(11,7,1)$$. The benchmark verifies the inverse identity $$II^{-1}=\mathcal O_K$$ and other expected results before timing.

Measurements use the median of five repetitions of 1,000 calls per operation, with garbage collection before each measurement. The measurements below were obtained with Python 3.14.10. Times are in microseconds per call.

| Operation | Time (µs) |
|---|---:|
| Integral ideal construction | 4.8576 |
| Integral ideal membership | 0.6173 |
| Integral ideal norm | 0.0810 |
| Principal ideal construction | 10.4229 |
| Integral ideal sum | 8.7355 |
| Integral ideal product | 15.9050 |
| Fractional ideal construction | 0.5123 |
| Fractional ideal membership | 4.1677 |
| Fractional ideal norm | 0.4610 |
| Inverse ideal | 7.7039 |
| Fractional ideal product | 23.1020 |

These measurements are environment-dependent and are not universal performance guarantees.

Reproduce with `.venv/bin/python benchmarks/benchmark_ideals.py`.

## General number fields

The benchmark measures construction and exact arithmetic in general
number fields of degrees 2, 3, 5 and 6. The defining polynomials are
$x^2-2$, $x^3-2$, $x^5+x^2+1$ and $x^6+x+1$, respectively. Each field
is constructed using a prime that certifies irreducibility modulo that
prime.

For arithmetic, the library is compared with SymPy 1.14.0 using
selected elements with rational coefficients. Exact results are
checked for agreement before timing. Measurements use Python 3.14.10,
the median of five runs, and report microseconds per operation.

| Degree | Construction (µs) | Addition: library (µs) | Addition: SymPy (µs) | Multiplication: library (µs) | Multiplication: SymPy (µs) | Inversion: library (µs) | Inversion: SymPy (µs) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 100.00 | 19.97 | 20.61 | 55.31 | 49.38 | 206.09 | 143.76 |
| 3 | 159.03 | 20.33 | 17.00 | 74.29 | 90.45 | 319.98 | 190.54 |
| 5 | 173.73 | 24.99 | 18.72 | 182.73 | 191.49 | 654.84 | 422.37 |
| 6 | 263.37 | 34.95 | 23.84 | 267.69 | 259.58 | 924.90 | 618.10 |

The ratio SymPy/library is 1.032, 0.836, 0.749 and 0.682 for addition
in degrees 2, 3, 5 and 6, respectively. For multiplication the ratios
are 0.893, 1.218, 1.048 and 0.970. For inversion they are 0.698,
0.595, 0.645 and 0.668. A ratio above one favours the library; a ratio
below one favours SymPy.

The results show that multiplication is broadly comparable in the
tested cases, while SymPy is faster for inversion in all four degrees.
Construction time increases across these examples. These are small
microbenchmarks using selected polynomials and elements; they do not
establish general scaling behaviour or universal performance
advantages.

Reproduce with `.venv/bin/python benchmarks/benchmark_number_field.py`.

## Exact rational linear algebra

The benchmark compares exact rational matrix operations implemented by
the library with SymPy 1.14.0. Determinants are also compared with the
library's earlier private determinant implementation. The operations
are determinant, reduced row-echelon form (RREF), rank and matrix
inversion.

The test matrices are deterministic, strictly diagonally dominant
rational matrices of sizes 3, 5, 8 and 10. Exact results are checked
against the reference implementations before timing. Measurements use
Python 3.14.10 and the median of five repetitions. Matrix construction
is excluded from the timed operations.

Times are in microseconds per operation:

| Size | Determinant: library | Determinant: legacy | Determinant: SymPy | RREF: library | RREF: SymPy | Rank: library | Rank: SymPy | Inverse: library | Inverse: SymPy |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 14.94 | 14.54 | 34.69 | 43.30 | 122.95 | 41.80 | 349.77 | 81.32 | 241.06 |
| 5 | 64.19 | 66.48 | 966.67 | 191.71 | 160.41 | 234.03 | 1174.47 | 514.58 | 642.63 |
| 8 | 364.59 | 396.32 | 4364.92 | 753.32 | 351.47 | 767.50 | 1815.27 | 1600.85 | 867.35 |
| 10 | 580.01 | 593.62 | 5732.00 | 1598.02 | 434.03 | 1600.57 | 3646.10 | 3414.00 | 1337.70 |

Peak traced Python memory, in bytes, is reported separately. These
figures are measured with `tracemalloc`; they are not process resident
memory measurements.

| Size | Determinant: library | Determinant: legacy | Determinant: SymPy | RREF: library | RREF: SymPy | Rank: library | Rank: SymPy | Inverse: library | Inverse: SymPy |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2,080 | 2,080 | 1,360 | 3,496 | 10,872 | 3,496 | 12,444 | 4,784 | 17,000 |
| 5 | 4,476 | 4,476 | 33,329 | 8,824 | 16,760 | 8,824 | 28,045 | 12,400 | 33,796 |
| 8 | 10,328 | 10,360 | 95,045 | 13,436 | 29,548 | 13,468 | 84,451 | 22,672 | 60,120 |
| 10 | 14,356 | 14,356 | 166,289 | 18,484 | 35,784 | 18,516 | 153,131 | 33,416 | 90,280 |

The input coefficient sizes and resulting determinant and inverse
coefficient sizes, measured in bits, were:

| Size | Input coefficients | Determinant | RREF | Inverse |
|---:|---:|---:|---:|---:|
| 3 | 8 | 23 | 1 | 23 |
| 5 | 9 | 48 | 1 | 53 |
| 8 | 9 | 84 | 1 | 85 |
| 10 | 9 | 111 | 1 | 111 |

All test matrices are nonsingular, so their RREF is the identity
matrix. Consequently, the RREF coefficient sizes in this table do not
measure intermediate coefficient growth.

The library's determinant implementation is close to the legacy
implementation and is faster than SymPy in these tested cases. The
library's rank implementation is also faster in these measurements.
RREF and inversion comparisons are mixed: SymPy is faster for the
larger tested matrices. These are API-level comparisons, not claims
that the implementations use identical internal algorithms. The
small, dense test matrices do not establish asymptotic behaviour,
sparse-matrix performance or general coefficient-growth behaviour.

Reproduce with `.venv/bin/python benchmarks/benchmark_linear_algebra.py`.

### Integer matrix column Hermite normal form

The column HNF implementation is compared with SymPy 1.14.0 using
deterministic full-row-rank integer matrices. The tested shapes are
2 × 4, 4 × 7 and 6 × 10. Exact equality is checked before timing.

Measurements use Python 3.14.10 and the median of five repetitions.
Matrix construction and conversion to SymPy are excluded.

Times are in microseconds per operation:

| Matrix shape | Library | SymPy |
|---:|---:|---:|
| 2 × 4 | 5.76 | 26.16 |
| 4 × 7 | 22.07 | 59.00 |
| 6 × 10 | 67.83 | 139.58 |

Peak traced Python memory, in bytes:

| Matrix shape | Library | SymPy |
|---:|---:|---:|
| 2 × 4 | 1,792 | 3,880 |
| 4 × 7 | 2,736 | 5,192 |
| 6 × 10 | 4,136 | 6,952 |

Coefficient sizes, measured in bits:

| Matrix shape | Input | HNF output | HNF shape |
|---:|---:|---:|---:|
| 2 × 4 | 6 | 1 | 2 × 2 |
| 4 × 7 | 7 | 1 | 4 × 4 |
| 6 × 10 | 8 | 1 | 6 × 6 |

The library is faster and uses less traced Python memory in these
three cases. The inputs have small coefficients and the resulting
HNFs have unit-sized coefficients. These measurements do not establish
general scaling behaviour or performance for large coefficients.

Reproduce with `.venv/bin/python benchmarks/benchmark_linear_algebra.py`.

## Overall observations

The latest measurements show strong results for several specialised
operations, including Jacobi and Legendre symbols, quadratic-field
arithmetic, cached cyclotomic polynomial lookup and the sieve.

Other comparisons are mixed. Python's built-in functions outperform the
library's GCD, LCM, modular exponentiation and modular inverse operations
in the tested cases. SymPy is faster for several higher-degree cyclotomic
operations, for the tested probabilistic primality cases, and for some
factorisation inputs. Multiplicative-order performance is broadly
comparable to SymPy, while primitive-root enumeration is slower.

These observations are limited to the specific inputs, software versions,
measurement procedures and execution environment documented above.
They are useful for identifying optimisation opportunities, but they do
not establish universal performance guarantees.
