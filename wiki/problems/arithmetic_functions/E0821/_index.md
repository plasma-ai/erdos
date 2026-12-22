---
name: problems/arithmetic_functions/E0821
title: Problem 821
desc: |
  For every $\epsilon>0$, infinitely many positive integers $n$ have
  more than $n^{1-\epsilon}$ preimages under Euler's totient function.
  OpenAI derives this from a count of primes with smooth predecessors.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:01:15Z
---

# Problem 821

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E0821/claims/_index|claims/]]: The 3 claim pages of Problem 821, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $g(n)$ count the number of $m$ such that $\phi(m)=n$. Is it
true that, for every $\epsilon>0$, there exist infinitely many $n$ such that

$$
g(n) > n^{1-\epsilon}?
$$

**Formulation.** Here $\phi$ is Euler's totient function, $m,n$ are
positive integers and $\epsilon$ is real.

**Status.** Yes.
[[problems/arithmetic_functions/E0821/claims/2026_10_06_openai|OpenAI]]
proved that for each $\epsilon>0$ the strict inequality holds at
infinitely many distinct $n$. The supremum of the exponents $c$ for
which $g(n)>n^c$ infinitely often is $1$.

**Source.** T. F. Bloom, [Erdős Problem #821](https://www.erdosproblems.com/821),
accessed 2026-09-04. The page gives 1 October 2025 as its last edit.

**References.**

- [BaHa98] Baker, R. C. and Harman, G., Shifted primes without large prime
  factors. Acta Arith. (1998), 331-361.
- [Er35b] Erdős, P., On the normal number of prime factors of $p-1$ and some
  related problems concerning Euler's $\varphi$-function. Quart. J. Math.
  (1935), 205-213.
- [Er74b] Erdős, P., Remarks on some problems in number theory. Math.
  Balkanica (1974), 197-202.
- [Li22] J. D. Lichtman, Primes in arithmetic progressions to large moduli and
  shifted primes without large prime factors. arXiv:2211.09641 (2022).
- [LuPo11] Luca, Florian and Pollack, Paul, An arithmetic function arising from
  Carmichael's conjecture. J. Théor. Nombres Bordeaux (2011), 697-714.
- [OAI26] OpenAI, *Weighted dilation graphs, smooth shifted primes and
  totient fibers*, manuscript dated 24 September 2026, released 6 October
  2026. Theorems 1.1 and 1.2, p. 1.

**Formalization.** The statement
[`erdos_821` in formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9d259649abe0b02d7a25f7589b872db679b35e21/FormalConjectures/ErdosProblems/821.lean)
has a `sorry` body at the linked revision. The result here rests on
the written proof.

## Current assessment

The proof constructs many different inputs to $\phi$ with relatively
few possible outputs. For a product of distinct primes
$p$, its totient is the product of the integers $p-1$. If those
predecessors have only small prime factors, the resulting totients
draw their factors from a small set of primes.

**The prime count.** Write $P^+(m)$ for the largest prime factor of
$m>1$. For each fixed $\delta>0$, OpenAI's
[[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_2|Theorem 1.2]]
and the observation after (1.1) give at least $x^{1-o(1)}$ primes
$p\in(2x,5x]$ with $P^+(p-1)\le x^\delta$ for all sufficiently
large $x$. The estimate may depend on $\delta$. A positive proportion
of the primes, as in the sufficient condition in Bloom's commentary,
would be stronger.

**From primes to totients.** OpenAI's
[[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_1|Theorem 1.1]]
uses the product argument of Erdős and Pomerance [OAI26, §8, pp. 65–66].
Take $0<4\delta<\epsilon<1$ and apply the prime count at $x=X/5$.
There are more than $X^{1-\delta}$ eligible primes up to $X$ for
large $X$. With $k=\lfloor X^{2\delta}\rfloor$, their products taken
$k$ at a time give more than $X^{(1-3\delta)k}$ distinct integers.
Their totients are at most $X^k$ and have only $X^{o(k)}$ possible
values. Some $n$ therefore has
$g(n)\ge X^{(1-3\delta-o(1))k}>n^{1-\epsilon}$. These multiplicities
grow without bound, and each individual fiber is finite by Lemma 8.1.
This gives infinitely many $n$. Larger $\epsilon$ follow immediately.

**Earlier results.** Bloom's commentary credits Pillai with unbounded
multiplicity and Erdős [Er35b] with $g(n)>n^c$ infinitely often for
some $c>0$. Corollary 1 of
[[problems/arithmetic_functions/E0821/claims/1998_01_01_baker_harman|Baker and Harman]]
gives the exponent $0.7039$ [BaHa98]. The preprint of
[[problems/arithmetic_functions/E0821/claims/2022_11_14_lichtman|Lichtman]]
states $g(n)\ge n^{0.7156}$ infinitely often [Li22, Corollary 1.3].
Its Theorem 1.1 allows a smoothness exponent strictly below $0.2844$,
so the same transfer gives a strict inequality at $0.7156$. Those
fixed exponents cover only part of the question. The arguments
below about other counting problems are separate from the proof.

## Progress

The collision estimate of the accepted Problem 416 proof counts pair
representations $b(p-1)$ of a value, at most $d(n)$ of them per value, and so
bears neither way on the fiber count $g(n)$; the obstruction is recorded on
[[research/erdos_416/connections|the connections page of the Problem 416 folder]].

## Known Results

Multiplying a totient by convenient integers (Ford's Theorem 2; Lemma 4.1 of
Pollack, Pomerance and Treviño) preserves multiplicity and never increases it,
so that mechanism does not bear on large fibers;
[[research/erdos_49/connections|the Problem 49 connections page]] records the
failed transfer.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/baker_1998_shifted_primes_without_large_prime_factors/_index|baker_1998_shifted_primes_without_large_prime_factors]]
- [[../library/arithmetic_functions/erdos_1935_normal_number_prime_factors_related_problems/_index|erdos_1935_normal_number_prime_factors_related_problems]]
- [[../library/arithmetic_functions/ford_1998_distribution_totients/_index|ford_1998_distribution_totients]]
- [[../library/arithmetic_functions/lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/_index|lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted]]
- [[../library/arithmetic_functions/lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/corollary_1_3|lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted / corollary_1_3]]
- [[../library/arithmetic_functions/lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_1|lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted / theorem_1_1]]
- [[../library/arithmetic_functions/lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_4|lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted / theorem_1_4]]
- [[../library/arithmetic_functions/luca_2011_arithmetic_function_arising_carmichael_s_conjecture/_index|luca_2011_arithmetic_function_arising_carmichael_s_conjecture]]
- [[../library/arithmetic_functions/luca_2011_arithmetic_function_arising_carmichael_s_conjecture/theorem_1_3|luca_2011_arithmetic_function_arising_carmichael_s_conjecture / theorem_1_3]]
- [[../library/arithmetic_functions/openai_2026_poisson_dirichlet_law_prime_predecessors/_index|openai_2026_poisson_dirichlet_law_prime_predecessors]]
- [[../library/arithmetic_functions/openai_2026_poisson_dirichlet_law_prime_predecessors/theorem_1_1|openai_2026_poisson_dirichlet_law_prime_predecessors / theorem_1_1]]
- [[../library/arithmetic_functions/openai_2026_poisson_dirichlet_law_prime_predecessors/theorem_7_1|openai_2026_poisson_dirichlet_law_prime_predecessors / theorem_7_1]]
- [[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers]]
- [[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_1|openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers / theorem_1_1]]
- [[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_2|openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers / theorem_1_2]]
- [[../library/integer_sequences/erdos_1956_pseudoprimes_carmichael_numbers/_index|erdos_1956_pseudoprimes_carmichael_numbers]]
- [[../library/integer_sequences/erdos_1956_pseudoprimes_carmichael_numbers/remark_p206|erdos_1956_pseudoprimes_carmichael_numbers / remark_p206]]
- [[../library/integer_sequences/pomerance_1989_two_methods_elementary_analytic_number_theory/_index|pomerance_1989_two_methods_elementary_analytic_number_theory]]
- [[../library/integer_sequences/pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_4_1|pomerance_1989_two_methods_elementary_analytic_number_theory / theorem_4_1]]
- [[../library/integer_sequences/pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_4_4|pomerance_1989_two_methods_elementary_analytic_number_theory / theorem_4_4]]
- [[../library/integer_sequences/pomerance_1989_two_methods_elementary_analytic_number_theory/theorem_4_6|pomerance_1989_two_methods_elementary_analytic_number_theory / theorem_4_6]]
- [[../library/number_theory/bloom_2026_erdos_problems_openai_proofs/_index|bloom_2026_erdos_problems_openai_proofs]]

<!-- END problem library links -->
