---
name: problems/diophantine_problems/E0943
title: Problem 943
desc: |
  Asks whether the number of ways to write $n$ as a sum of two powerful numbers
  is $n^{o(1)}$.
tags:
- Number theory
- Powerful numbers
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 943

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0943/claims/_index|claims/]]: The 6 claim pages of Problem 943, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $A$ be the set of powerful numbers (if $p\mid n$ then
$p^2\mid n$). Is it true that

$$
1_A\ast 1_A(n)=n^{o(1)}
$$

for every $n$?

**Status.** Peilin Liu, the solver Slide4Carla, Roy van Rijn and Chey
Loveday each claim the upper bound. For every $\varepsilon>0$ they claim
that the number of ordered representations is at most $n^\varepsilon$
for all sufficiently large $n$.

**Source.** [erdosproblems.com/943](https://www.erdosproblems.com/943), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #943,
https://www.erdosproblems.com/943.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/943.lean).
Liu, van Rijn and Loveday give Lean developments of this statement.
Conjectures.io reports a Lean proof by Slide4Carla.

## Current assessment

The notation $n^{o(1)}$ is read as an upper bound, as in the
formal-conjectures statement. For $n>0$, allowing zero among the powerful
numbers adds only $(0,n)$ and $(n,0)$ when $n$ is powerful, and no pairs
otherwise. A bound of $O_\varepsilon(n^\varepsilon)$ for every
$\varepsilon>0$ gives the stated eventual bound even with these two
extra pairs, by using $\varepsilon/2$ and absorbing the constant.

Liu and van Rijn use height estimates on tuples of representations.
The estimates count primes dividing the target only once across the
tuple. This lets the authors bound the number of representations with
large squarefree factors. Loveday uses a higher-dimensional abc estimate
to treat arbitrary positive weights. All three arguments invoke
unrefereed results from OpenAI's work on Vojta's conjecture.

The assessment covers the cited manuscripts, Lean statements and
verification reports through 20 December 2026. The four proofs of the
upper bound have not been independently checked here. The Conjectures.io
record for Slide4Carla gives the target and the check but no proof text.

## Known Results

[[problems/diophantine_problems/E0943/claims/2026_03_18_chojecki|Przemyslaw Chojecki]]
and
[[problems/diophantine_problems/E0943/claims/2026_10_19_plasma_ai|Plasma AI]]
each claim the bound $O_\varepsilon(n^{2/5+\varepsilon})$.
The argument of [[theory/number_theory/L24_powerful_sum_bound/_index|L24]]
uses a uniform quadratic norm count and three complementary dyadic
bounds. The [[research/powerful_numbers_and_products/_index|research account]]
locates the loss when the squarefree cube factors vary.

On 12 December 2026,
[[problems/diophantine_problems/E0943/claims/2026_12_12_liu|Liu]]
claimed $O_\varepsilon(n^\varepsilon)$ without any coprimality
restriction. Conjectures.io dates its check of
[[problems/diophantine_problems/E0943/claims/2026_12_13_slide4carla|Slide4Carla's proof]]
to 13 December. In a manuscript posted that day,
[[problems/diophantine_problems/E0943/claims/2026_12_13_van_rijn|van Rijn]]
claims $O_\varepsilon(X^\varepsilon)$ ordered pairs $a,b\le X$ of
positive powerful integers with $a+b=n$ or $a-b=n$, uniformly for
$X\ge2$ and $1\le n\le2X$. In a preprint of 14 December,
[[problems/diophantine_problems/E0943/claims/2026_12_14_loveday|Loveday]]
claims at most $n^\varepsilon$ ordered pairs with $ua+vb=n$ for all
large $n$, uniformly over all positive integer weights $u,v$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/_index|loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers]]
- [[../library/diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/erdos_943|loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers / erdos_943]]
- [[../library/diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/weighted|loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers / weighted]]
- [[../library/diophantine_problems/slide4carla_2026_erdos_problem_943/_index|slide4carla_2026_erdos_problem_943]]
- [[../library/diophantine_problems/slide4carla_2026_erdos_problem_943/target|slide4carla_2026_erdos_problem_943 / target]]
- [[../library/diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/_index|van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples]]
- [[../library/diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/erdos_943|van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples / erdos_943]]
- [[../library/diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/theorem_1_1|van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples / theorem_1_1]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_943|liu_2026_number_theory_notes / erdos_943]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_943_theorem_1|liu_2026_number_theory_notes / erdos_943_theorem_1]]

<!-- END problem library links -->
