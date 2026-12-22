---
name: problems/additive_bases/E0757
title: Problem 757
desc: |
  The best constant is $5/9$. If every four-element subset $B$ of a
  set of $n$ reals has $\lvert B-B\rvert\ge11$, the set has a Sidon
  subset of size at least $5n/9$.
tags:
- Geometry
- Distances
- Sidon sets
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:01:40Z
---

# Problem 757

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0757/claims/_index|claims/]]: The 2 claim pages of Problem 757, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $A\subset \mathbb{R}$ be a set of size $n$ such that every
subset $B\subseteq A$ with $\lvert B\rvert =4$ has $\lvert B-B\rvert\geq 11$.
Find the best constant $c>0$ such that $A$ must always contain a Sidon set of
size $\geq cn$.

**Status.** Solved. The best constant is $5/9$ by
[[problems/additive_bases/E0757/claims/2026_12_14_liu|Peilin Liu's proof]]
and the anonymous construction for sharpness verified in §16 of that
proof. The site record labels the problem open.

**Source.** [erdosproblems.com/757](https://www.erdosproblems.com/757), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #757,
https://www.erdosproblems.com/757.

**References.**

- [GyLe95] Gyárfás, András and Lehel, Jenő, Linear sets with five distinct
  differences among any four elements. J. Combin. Theory Ser. B (1995), 108-118.
- [MaTa26] J. Ma and Q. Tang, Largest Sidon subsets in weak Sidon sets.
  arXiv:2602.23282 (2026).

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/757.lean).
Liu and An each give Lean statements of admissibility at $5/9$ and of the
supremum of all admissible proportions.

## Current assessment

Each positive distance gives two signed differences, and zero gives one
more. Thus every four points determine at least five positive distances.
A repeated sum on four distinct points would repeat two distances. A
nontrivial sum equality on three points is a three-term progression,
since Sidon sums include doubles. Hence the maximum Sidon size $h(A)$
equals $n-\tau$, where $\tau$ is the minimum number of points meeting
all nonconstant three-term progressions.

Liu's Theorem 2 gives $9\tau\le4n-2$ for $n>0$, so $9h(A)\ge5n+2$.
The empty set satisfies the requested bound directly. For positive
sizes the guarantee is strict, but the examples below have ratios
tending to $5/9$. This makes $5/9$ the largest uniform constant.

[[problems/additive_bases/E0757/claims/2026_12_14_an|Xiru An]]
claims the same answer and points out a connectivity exception in
version 1 of Liu's Lemma 10. Removing the center of a five-edge
configuration can leave two disjoint triples. An uses a degree estimate.
Liu's version 3 allows the exception and excludes it where needed by
comparing ranks in §14.1.

Plasma AI accepted both directions of Liu's written proof in version 3
after
[[problems/additive_bases/E0757/claims/evidence/verify/whole_claim/report|independent review]]
and a separate
[[problems/additive_bases/E0757/claims/evidence/verify/whole_claim/grade|grade]]
on 22 December 2026. The
[[problems/additive_bases/E0757/claims/evidence/verify/whole_claim/_index|independent checker]]
reproduces the finite mathematical tests. The review did not run Liu's
program, assess An's proof or verify a Lean development.

## Known Results

[[../library/additive_bases/ma_2026_largest_sidon_subsets_weak_sidon_sets/theorem_1_6|Ma and Tang's Theorem 1.6]]
states $9/17\le c\le4/7$. The
[[research/four_point_sidon_certificates/_index|four-point certificate analysis]]
checks that their fourteen-point example has largest Sidon subset of
size eight and discusses the bound for sets of up to fifteen points.

An [anonymous submission](https://erdosproblemaday.com/submission/7bkzb8)
to Erdős Problem a Day on 17 October 2026 gives examples on $11+9K$
points with largest Sidon subset of size $7+5K$ for all integers $K\ge0$.
The proof of
[[../library/number_theory/liu_2026_number_theory_notes/erdos_757|Liu's Theorem 1]]
verifies these sizes. Restricting the first sufficiently large example
to any $n$ points also gives the asymptotic upper bound for all sizes.
[[../library/additive_bases/an_2026_sharp_sidon_proportion_erdos_problem_757/theorem_1|An's Theorem 1]]
is a separate claim for the sharp proportion.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/an_2026_sharp_sidon_proportion_erdos_problem_757/_index|an_2026_sharp_sidon_proportion_erdos_problem_757]]
- [[../library/additive_bases/an_2026_sharp_sidon_proportion_erdos_problem_757/theorem_1|an_2026_sharp_sidon_proportion_erdos_problem_757 / theorem_1]]
- [[../library/additive_bases/ma_2026_largest_sidon_subsets_weak_sidon_sets/_index|ma_2026_largest_sidon_subsets_weak_sidon_sets]]
- [[../library/additive_bases/ma_2026_largest_sidon_subsets_weak_sidon_sets/theorem_1_5|ma_2026_largest_sidon_subsets_weak_sidon_sets / theorem_1_5]]
- [[../library/additive_bases/ma_2026_largest_sidon_subsets_weak_sidon_sets/theorem_1_6|ma_2026_largest_sidon_subsets_weak_sidon_sets / theorem_1_6]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_757|liu_2026_number_theory_notes / erdos_757]]

<!-- END problem library links -->
