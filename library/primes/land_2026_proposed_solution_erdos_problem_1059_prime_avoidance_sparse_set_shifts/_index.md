---
name: primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts
title: "Land: Prime avoidance for a sparse set of shifts"
desc: |
  For any prescribed $o(\log X)$ distinct integer shifts in
  $[1,X]$, Johan Land finds a prime in $(2X,3X]$ giving only
  composite differences for large $X$. Taking factorials as the
  shifts answers Erdős Problem 1059.
license: unstated
created: 2026-12-22T05:33:55Z
updated: 2026-12-22T05:33:55Z
---

# Land: Prime avoidance for a sparse set of shifts

[[primes/_index|..]]

[[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/corollary_1|corollary_1]]: For every sufficiently large integer $m$, some prime in
$(2m!,3m!]$ has composite difference from every smaller factorial.

[[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/evidence/_index|evidence/]]: Independent review and grade for the sparse-shift theorem and
its application to factorial differences in Problem 1059.

[[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/theorem_1|theorem_1]]: For every fixed $K(X)=o(\log X)$ and all sufficiently large $X$,
each list of at most $K(X)$ distinct integers in $[1,X]$ admits
a prime in $(2X,3X]$ giving only composite differences.

***

Johan Land, *A proposed solution to Erdős Problem 1059: Prime
avoidance for a sparse set of shifts*, 5 September 2026, 9 pp.
The [manuscript](https://github.com/beetree/math_erdos_1059/blob/fc55de6105bbfc6108e8e40aa784950d54c7c079/erdos_1059_full_proof.pdf)
is the revised text identified on p. 1. Land credits GPT-6-Astra,
Fable 5.1 and Gemini 3.8 there.

**Digest.** The prime must work for the whole list of shifts at
once. Land weights primes so that the weighted mean number of
differences lacking a divisor from an auxiliary set of primes
is less than one. The number is a nonnegative integer, so it
vanishes at some prime of positive weight. The auxiliary primes
are smaller than every difference.

- [[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/theorem_1|Theorem 1]]
  allows any prescribed bound $K(X)=o(\log X)$ on the number of
  distinct shifts. The threshold depends only on $K$.
- [[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/corollary_1|Corollary 1]]
  takes $X=m!$. The interval for the prime ends before $(m+1)!$,
  so the allowed list covers every smaller factorial.

**Method.** Land credits §4 of OpenAI's *Improved Long Gaps
Between Primes* for the truncated product and reciprocal-logarithm
coefficients. He proves the estimates needed here and bounds the
primitive-character coefficients of the square of the product.
This permits averaging over primes using Vaughan's mean value
inequality in the form of Akbary and Hambrook, Theorem 1.2.

**License.** On 22 December 2026 no license for the manuscript
was found in the PDF, the README or at the root of the
[repository](https://github.com/beetree/math_erdos_1059/tree/fc55de6105bbfc6108e8e40aa784950d54c7c079).
The licenses under `third_party/` concern the bundled dependencies.
No source file is held because no recorded license permits
redistribution of the manuscript.

**Read status.** Proof verified for Theorem 1 and Corollary 1
in §§1–5, pp. 1–7, on the stated external estimates. The
[[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/evidence/verify/whole_claim/_index|review record]]
gives the sources and the independent grade of 22 December 2026.
The manuscript's numerical checks, its account of other reviews
and the separate Lean development are outside that judgment.

**Bears on.**

- [[../wiki/problems/primes/E1059/_index|Problem 1059]].
  The factorial specialization gives an unbounded set of primes.
