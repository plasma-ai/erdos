---
name: problems/factorials_binomials/E0700
title: Problem 700
desc: |
  Asks, for composite $n$ and $f(n)=\min_{1<k\le n/2}\gcd(n,\binom{n}{k})$,
  which $n$ have $f(n)=n/P(n)$, where $P(n)$ is the largest prime factor of $n$,
  whether $f(n)>n^{1/2}$ infinitely often, and whether $f(n)\ll_A n/(\log n)^A$
  for every $A>0$.
tags:
- Number theory
- Binomial coefficients
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 700

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0700/claims/_index|claims/]]: The 4 claim pages of Problem 700, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** Let

$$
f(n)=\min_{1<k\leq n/2}\textrm{gcd}\left(n,\binom{n}{k}\right).
$$

Characterise those composite $n$ such that $f(n)=n/P(n)$, where $P(n)$ is the
largest prime dividing $n$. Are there infinitely many composite $n$ such that
$f(n)>n^{1/2}$?  Is it true that, for every composite $n$,

$$
f(n) \ll_A \frac{n}{(\log n)^A}
$$

for every $A>0$?

**Formulation.** erdosproblems.com, like the formal-conjectures file, takes
$P(n)$ to be the largest prime dividing $n$. Erdős and Szekeres [ErSz78] use $P$
for a greatest prime factor on p. 97, but at their inequality (7) on p. 98,
$f(n)\le n/P(n)$ for composite $n$, they define $P(n)$ as the greatest prime
power dividing $n$, and on p. 99 they ask to characterize the composite $n$
with $f(n)=n/P(n)$; their deduction (9) of $f(n)<(1+o(1))n/\log n$ from (7),
which the erdosproblems.com commentary repeats, needs that reading. The two
readings agree for squarefree $n$ but not in general: $f(12)=3$ equals $12/4$
but not $12/3$, and under erdosproblems.com's reading every prime square is an
equality case, since $f(p^2)=p$. This page's standing targets the
erdosproblems.com wording; the first question is open under both readings.

**Status.** The classification and the general upper bound remain open.
[[problems/factorials_binomials/E0700/claims/2026_07_24_white|White and Claude]]
claimed a positive answer to the second question on 24 July 2026. The
[[problems/factorials_binomials/E0700/claims/2026_07_27_price|argument submitted by Price]]
three days later gives infinitely many products of three primes with
$f(n)\sim n^{2/3}$. It is credited by erdosproblems.com to GPT 5.6 Sol Pro
prompted by Price.
[[problems/factorials_binomials/E0700/claims/2026_11_21_tresmontant|Tresmontant]]
claims an elementary proof.

**Source.** [erdosproblems.com/700](https://www.erdosproblems.com/700), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #700,
https://www.erdosproblems.com/700.

**References.**

- [ErSz78] Erdős, P. and Szekeres, G., Some number theoretic problems on
  binomial coefficients. Austral. Math. Soc. Gaz. 5 (1978), 97-99. Library
  home:
  [[../library/factorials_binomials/erdos_1978_number_theoretic_problems_binomial_coefficients/_index|erdos_1978_number_theoretic_problems_binomial_coefficients]].

**Formalization.**
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/700.lean)
states all three questions and the prime-power variant. Its 9 December
2026 version marks the second question solved and links the
[[problems/factorials_binomials/E0700/claims/2026_12_04_ukniusanqian_alt|Lean development by ukniusanqian-alt]].
The statement file itself uses `sorry` (read 2026-12-20).

## Current assessment

Let $p<q<r$ be primes with $q-p<r-q$ and $2(r-p)^2<p$. The key step in
the argument submitted by Price is that $f(pqr)=pq$. Since $r<pq$, this
exceeds $\sqrt{pqr}$. The construction gives infinitely many equality
cases for $f(n)=n/P(n)$, without characterizing them all. The growth
$n^{2/3}$ along this family is compatible with the proposed upper bound
for every fixed $A$.

The reading covered the erdosproblems.com record, the July and November
reports on *Erdős Problem a Day*, the Palomar entry and the Lean statements.
The outside Lean development was not replayed here.

## Known Results

The
[[../library/factorials_binomials/white_claude_2026_how_small_can_gcd_get/prime_triples|July report]]
claims a dichotomy for $p>10(r-p)^2$. Increasing gaps give $pq$ and the
other triples give $p$. Both that report and Price's argument use
Maynard's theorem to produce increasing gaps.

[[../library/factorials_binomials/tresmontant_2026_independent_proof_part_b_problem_700/theorem|Tresmontant's proof]]
instead uses Chebyshev's bound to find many primes in a short interval.
Comparing distances to the last prime then gives increasing gaps. The
[[../library/factorials_binomials/ukniusanqian_alt_2026_erdos_problem_700_part_b/erdos_700_parts_ii|Lean adaptation]]
uses the lower bound $f(pqr)\ge pq$, sufficient for the second question.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/factorials_binomials/erdos_1978_number_theoretic_problems_binomial_coefficients/_index|erdos_1978_number_theoretic_problems_binomial_coefficients]]
- [[../library/factorials_binomials/erdos_1978_number_theoretic_problems_binomial_coefficients/inequality_6|erdos_1978_number_theoretic_problems_binomial_coefficients / inequality_6]]
- [[../library/factorials_binomials/erdos_1978_number_theoretic_problems_binomial_coefficients/inequality_7|erdos_1978_number_theoretic_problems_binomial_coefficients / inequality_7]]
- [[../library/factorials_binomials/erdos_1978_number_theoretic_problems_binomial_coefficients/inequality_8|erdos_1978_number_theoretic_problems_binomial_coefficients / inequality_8]]
- [[../library/factorials_binomials/erdos_1978_number_theoretic_problems_binomial_coefficients/inequality_9|erdos_1978_number_theoretic_problems_binomial_coefficients / inequality_9]]
- [[../library/factorials_binomials/tresmontant_2026_independent_proof_part_b_problem_700/_index|tresmontant_2026_independent_proof_part_b_problem_700]]
- [[../library/factorials_binomials/tresmontant_2026_independent_proof_part_b_problem_700/theorem|tresmontant_2026_independent_proof_part_b_problem_700 / theorem]]
- [[../library/factorials_binomials/ukniusanqian_alt_2026_erdos_problem_700_part_b/_index|ukniusanqian_alt_2026_erdos_problem_700_part_b]]
- [[../library/factorials_binomials/ukniusanqian_alt_2026_erdos_problem_700_part_b/erdos_700_parts_ii|ukniusanqian_alt_2026_erdos_problem_700_part_b / erdos_700_parts_ii]]
- [[../library/factorials_binomials/white_claude_2026_how_small_can_gcd_get/_index|white_claude_2026_how_small_can_gcd_get]]
- [[../library/factorials_binomials/white_claude_2026_how_small_can_gcd_get/prime_triples|white_claude_2026_how_small_can_gcd_get / prime_triples]]

<!-- END problem library links -->
