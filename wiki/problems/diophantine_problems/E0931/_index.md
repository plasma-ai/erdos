---
name: problems/diophantine_problems/E0931
title: Problem 931
desc: |
  For fixed $k_1\ge k_2\ge3$, Peilin Liu claims finiteness for disjoint
  blocks with the same prime divisors, using a height inequality stated
  in an unrefereed preprint by OpenAI.
tags:
- Number theory
status: claimed
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 931

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0931/claims/_index|claims/]]: The 2 claim pages of Problem 931. The problem's standing derives from them.

***

**Statement.** Let $k_1\geq k_2\geq 3$. Are there only finitely many $n_2\geq
n_1+k_1$ such that

$$
\prod_{1\leq i\leq k_1}(n_1+i)\textrm{ and }\prod_{1\leq j\leq k_2}(n_2+j)
$$

have the same prime factors?

**Formulation.** Following the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/931.lean),
we ask for finiteness of the pairs $(n_1,n_2)$ of nonnegative integers for
each fixed $k_1\ge k_2\ge3$. For fixed $n_1$ the second block uses only
primes dividing the first product, so Størmer's theorem leaves only
finitely many possibilities for its first two terms. Display (10) on
p. 29 of
[[../library/diophantine_problems/erdos_1976_problems_results_number_theoretic_properties_consecutive/_index|Erdős's 1976 paper]]
assumes only $\min(k_1,k_2)\ge3$ and permits the shorter block first.

**Status.**
[[problems/diophantine_problems/E0931/claims/2026_12_12_liu|Peilin Liu]]
and
[[problems/diophantine_problems/E0931/claims/2026_12_15_an|Xiru An]]
claim finiteness for each fixed pair of lengths in the stated order.
Liu's argument depends on Theorem A of OpenAI's unrefereed
*Vojta's conjecture and strong Bombieri–Lang*.

**Source.** [erdosproblems.com/931](https://www.erdosproblems.com/931), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #931,
https://www.erdosproblems.com/931.

**References.**

- [Er76d] Erdős, P., Problems and results on number theoretic properties of
  consecutive integers and related questions. Proceedings of the Fifth Manitoba
  Conference on Numerical Mathematics (Univ. Manitoba, Winnipeg, Man., 1975)
  (1976), 25-44.
- [Gu04] Guy, Richard K., Unsolved problems in number theory. 3rd ed., Problem
  Books in Mathematics, Springer, New York (2004), xviii+437 pp.; section
  B35 "Products of consecutive numbers with the same prime factors", printed
  p. 138, which states the question for
  $(m+1)\cdots(m+k)$ and $(n+1)\cdots(n+l)$ with $k\ge l\ge3$, gives the
  examples $2\cdots10$ with $14\cdot15\cdot16$ and $48\cdot49\cdot50$ and
  $2\cdots12$ with $98\cdot99\cdot100$, and records Erdős's conjecture that
  for $k=l\ge3$ this happens only finitely many times; for $k>l$ Guy states
  only the question. Guy cites Erdős, Amer. Math. Monthly 87 (1980),
  391--392. Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/931.lean).
An's
[[../library/diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/erdos_931|Lean theorem]]
states the affirmative answer, including $n_1=0$ and $n_2=n_1+k_1$.

## Current assessment

In
[[../library/number_theory/liu_2026_number_theory_notes/erdos_931|Liu's claim]]
the earlier block must be at least as long as the later one. This
includes adjacent blocks, equal lengths and $n_1=0$. For fixed
$n_2$, the order bounds $n_1$, so finiteness of the second coordinates
and finiteness of the pairs are equivalent. No uniform bound over the
lengths or effective list of exceptions follows here.

Liu marks the two sets of negative shifts and both infinities on a
product of projective lines. OpenAI's Theorem A states a height
inequality counting each prime of contact once, even when it divides
both products. Assuming this inequality, equal prime support bounds the
coordinates off a proper closed set. An infinite family would put
infinitely many pairs on one curve. At good primes the coordinates cannot
reduce to a marked value on just one side. Siegel's theorem leaves a
rational curve with at most two points accounting for all poles and
unmatched preimages.

The two coordinates are now polynomials or Laurent polynomials. Equal
orders at the poles are impossible by averaging over the fibres. Liu
bounds the remaining ratios of orders and uses differential identities
to rule them all out. These arguments leave the shorter-first version
of the 1976 question outside the conclusion.

An credits Liu with the strategy and finite data and gives a different
reduction to the pair of functions.

The sources examined on 2026-12-20 include Erdős's display, Venkat's
preprint, Liu's notes, An's manuscript source and the Lean entry theorem.
The independent review of Liu's argument covers the application of
Theorem A and the finite calculations. The proof of Theorem A and
An's separate proof remain unchecked here.

## Known Results

Venkat claims infinitely many pairs of lengths $3,4$ in that order. His
[[../library/diophantine_problems/venkat_2026_equal_prime_divisors_disjoint_blocks_consecutive_integers/theorem_1_1|Pell construction]]
begins with $34,35,36$ and $48,49,50,51$. This part of the unordered
1976 question is outside the scope of Liu's claim. Venkat's
[[../library/diophantine_problems/venkat_2026_equal_prime_divisors_disjoint_blocks_consecutive_integers/theorem_2_1|counting theorem]]
claims $O_{k_1,k_2,\varepsilon}(X^{2/3+\varepsilon})$ pairs with first
terms at most $X$, for every $\varepsilon>0$, in either length order.
Such a bound allows an infinite sparse family.

Liu's
[[../library/number_theory/liu_2026_number_theory_notes/erdos_931_power_separation|separation note]]
derives $n_2>n_1^{1+\delta}$ for some $\delta>0$ depending on the lengths,
apart from finitely many pairs, under the same height inequality. His
[[../library/number_theory/liu_2026_number_theory_notes/erdos_931|finiteness argument]]
uses Theorem A of OpenAI's Vojta preprint and Siegel's theorem. An's
[[../library/diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/theorem_d_5_1|Theorem D.5.1]]
uses radical estimates on a surface and on curves from OpenAI's Lean
development.

The $S$-unit count of Lemma 3.2 of Pollack, Pomerance and Treviño
([[research/erdos_49/lemma_3_2_reconstruction|reconstruction]]) concerns pairs
at a fixed difference, not products of blocks;
[[research/erdos_49/connections|the Problem 49 connections page]] records the
failed transfer.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/_index|an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria]]
- [[../library/diophantine_problems/venkat_2026_equal_prime_divisors_disjoint_blocks_consecutive_integers/_index|venkat_2026_equal_prime_divisors_disjoint_blocks_consecutive_integers]]
- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_931|liu_2026_number_theory_notes / erdos_931]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_931_power_separation|liu_2026_number_theory_notes / erdos_931_power_separation]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_931_proposition|liu_2026_number_theory_notes / erdos_931_proposition]]

<!-- END problem library links -->
