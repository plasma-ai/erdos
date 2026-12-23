---
name: problems/group_theory/E1160
title: Problem 1160
desc: |
  For every integer $m\ge0$, the number of isomorphism classes of
  groups of order $n$ attains its maximum over $1\le n\le 2^m$ at $2^m$.
tags:
- Group theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T22:56:30Z
---

# Problem 1160

[[problems/group_theory/_index|..]]

[[problems/group_theory/E1160/claims/_index|claims/]]: The 5 claim pages of Problem 1160, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $g(n)$ denote the number of groups of order $n$. If $n\leq
2^m$ then $g(n)\leq g(2^m)$.

**Status.** [[problems/group_theory/E1160/claims/2026_12_06_heugh|Aydin Heugh]]
proves the inequality for every integer $m\ge0$ and $1\le n\le2^m$,
counting groups up to isomorphism.
[[problems/group_theory/E1160/claims/2026_12_05_guillabert_camelo|Max Guillabert and C. Camelo]]
claimed a proof a day earlier, on 5 December 2026. At $m=0$ the only group is
the trivial group. If order zero is allowed, $g(0)=0$.

**Source.** [erdosproblems.com/1160](https://www.erdosproblems.com/1160),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1160,
https://www.erdosproblems.com/1160.

**References.**

- [BNV07] Blackburn, Simon R. and Neumann, Peter M. and Venkataraman, Geetha,
  Enumeration of finite groups. (2007), xii+281.
- [Pa03] I. Pantelidakis, On the Number of Non-isomorphic Groups of the Same
  Order. DPhil Thesis, University of Oxford (2003).

**Formalization.** Plasma AI's
[[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/_index|separate Lean development]] includes
the comparison through exponent 15, other families of orders and
conditional results. No complete formal proof of the Statement is
claimed.

## Current assessment

Heugh's [version 5](https://doi.org/10.5281/zenodo.24912759) reduces
the target to the smallest $m$ with $n\le2^m$. Taking the direct
product with a group of order two preserves distinct isomorphism
classes, so the counts at powers of two never decrease.
For $n=2^a q$ with $q>1$ odd, the target order is
$2^{a+\lceil\log_2 q\rceil}$. Heugh counts central extensions at
that order. Weighting the possible kernels keeps the total contribution
of any one group at most one, even when it has several quotient types.
Estimates for quadratic forms and finite computations complete the
comparison. This proves the weak pointwise bound. Strictness below
the endpoint and a bound on the sum are separate questions.

[[problems/group_theory/E1160/claims/2026_12_05_guillabert_camelo|Guillabert and Camelo]]
posted the earliest full claim located, on 5 December 2026.
It includes strict inequality for $m\ge2$
and $1\le n<2^m$. Heugh's first public release was on 6 December.
On 16 December [[problems/group_theory/E1160/claims/2026_12_16_meng|Meng]]
claimed the stronger strict sum bound from $m=7$ and deduced the
pointwise comparison at all exponents. Meng also gives a correction
to the converse in Guillabert and Camelo's Lemma 3.3. These two
strict claims remain unverified here.

In a [[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/written_proof|paper]]
of 17 December,
[[problems/group_theory/E1160/claims/2026_12_17_plasma_ai|Plasma AI]]
gives a separate computer-assisted argument for the pointwise
inequality, strict in the same range as Guillabert and Camelo's.
It uses the classification of finite simple groups and
presentation estimates from version 3 of Li and Qiao's unrefereed
preprint. The Lean comparison for all orders from $m=35740$ assumes
two facts about simple groups. The all-exponent theorem assumes four
inputs.

Blackburn, Neumann and Venkataraman [BNV07, Question 22.16] ask for the
strict inequality $g(n)<g(2^m)$ for $1<n<2^m$. They could not trace
the origin of the conjecture and mention both Erdős and Graham Higman.
Their Question 22.18 proposes the stronger inequality
$\sum_{n<2^m}g(n)\le g(2^m)$ for all sufficiently large $m$, perhaps from $m=7$
on.

The erdosproblems.com commentary credits Pantelidakis [Pa03] with the case of
odd $n$ and $m\ge3619$, a pending partial claim on
[[problems/group_theory/E1160/claims/2003_01_01_pantelidakis|its claim page]].
The thesis is not available, and its citation is disputed: erdosproblems.com
gives the title *On the Number of Non-isomorphic Groups of the Same Order* and
the year 2003, while the Mathematics Genealogy Project lists an Oxford D.Phil.
of 2004 titled *Contributions to the Enumeration of Finite Groups*. A comment in
the erdosproblems.com discussion thread (3 September 2026), using published
tables of $g(n)$ (OEIS A000001), checks the inequality for all $n\le2048$; it is
a thread post and has no claim page.

**Search.** The search of 7 October 2026 covered the erdosproblems.com
page, discussion and proof claims, the community database and the
Mathematics Genealogy Project. The proof-claims tab then had no entry.

On 18 December 2026 the search covered the group theory library, the
problem's references, literature and repository searches for Problem
1160 and counts of groups below powers of two, the
[community database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml),
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1160.lean),
the [erdosproblems.ai discussion](https://erdosproblems.ai/api/v1/problems/1160/discussion),
the GitHub papers and Heugh's Zenodo records. The erdosproblems.com
discussion was available through earlier notes and cited posts only.
The search does not cover private or deleted material. The dates on
the claim pages refer to public postings located in these sources.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/_index|plasma_ai_2026_group_counts_below_powers_of_two]]
- [[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/finite_comparisons|plasma_ai_2026_group_counts_below_powers_of_two / finite_comparisons]]
- [[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/growth|plasma_ai_2026_group_counts_below_powers_of_two / growth]]
- [[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/large_exponents|plasma_ai_2026_group_counts_below_powers_of_two / large_exponents]]
- [[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/restricted_orders|plasma_ai_2026_group_counts_below_powers_of_two / restricted_orders]]
- [[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/written_proof|plasma_ai_2026_group_counts_below_powers_of_two / written_proof]]

<!-- END problem library links -->
