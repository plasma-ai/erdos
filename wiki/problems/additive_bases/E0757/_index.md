---
name: problems/additive_bases/E0757
title: Problem 757
desc: |
  Asks for the best constant $c$ such that $n$ reals whose every four-element
  subset $B$ has $\lvert B-B\rvert\ge11$ contain a Sidon set of size $cn$.
tags:
- Geometry
- Distances
- Sidon sets
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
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

**Status.** [[problems/additive_bases/E0757/claims/2026_12_14_liu|Peilin Liu]]
and [[problems/additive_bases/E0757/claims/2026_12_14_an|Xiru An]]
claim that the best constant is $5/9$. Both claim the matching lower
bound for an anonymous construction giving the upper bound.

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

The four-point condition rules out equal pair sums on four distinct points.
An equality involving three distinct points is a three-term progression.
Thus deleting a set that meets every nonconstant three-term progression
leaves a Sidon set. Both arguments claim such a deletion of at most
$4|A|/9$ points.

An identifies an exception to a connectivity argument in Liu's first
manuscript. The center of a five-edge configuration can leave two disjoint
triples when removed. An treats this case by a degree estimate, Liu in
version 3 by comparing ranks.

The assessment covers the two manuscripts and their final Lean statements.
It includes no independent proof verification, replay or comprehensive
search.

## Known Results

[[../library/additive_bases/ma_2026_largest_sidon_subsets_weak_sidon_sets/theorem_1_6|Ma and Tang's Theorem 1.6]]
states $9/17\le c\le4/7$. The
[[research/four_point_sidon_certificates/_index|four-point certificate analysis]]
checks that their fourteen-point example has largest Sidon subset of
size eight and discusses the bound for sets of up to fifteen points.

An [anonymous submission](https://erdosproblemaday.com/submission/7bkzb8)
to Erdős Problem a Day on 17 October 2026 claims examples on $11+9K$ points
with largest Sidon subset of size $7+5K$ for all integers $K\ge0$. The
ratio tends to $5/9$.
[[../library/number_theory/liu_2026_number_theory_notes/erdos_757|Liu's Theorem 1]]
and
[[../library/additive_bases/an_2026_sharp_sidon_proportion_erdos_problem_757/theorem_1|An's Theorem 1]]
claim this proportion is always achievable.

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
