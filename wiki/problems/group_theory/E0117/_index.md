---
name: problems/group_theory/E0117
title: Problem 117
desc: |
  Guillaume Lecomte proves that the least number $h(n)$ of Abelian
  subgroups sufficient to cover any group with no $n+1$ pairwise
  noncommuting elements satisfies $h(n)^{1/n}\to\sqrt2$. This includes
  infinite groups.
tags:
- Group theory
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:32:36Z
---

# Problem 117

[[problems/group_theory/_index|..]]

[[problems/group_theory/E0117/claims/_index|claims/]]: The 3 claim pages of Problem 117, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $h(n)$ be minimal such that any group $G$ with the property
that any subset of $>n$ elements contains some $x\neq y$ such that $xy=yx$ can
be covered by at most $h(n)$ many Abelian subgroups.

Estimate $h(n)$ as well as possible.

**Status.**
[[problems/group_theory/E0117/claims/2026_08_18_lecomte|Guillaume Lecomte]]
determines the exponential growth rate for all groups, finite or infinite.
He proves

$$
\log_2 h(n)=\frac{n}{2}+O\!\left(\sqrt n\,(\log(n+2))^3\right),
\qquad h(n)^{1/n}\to\sqrt2.
$$

The estimate answers the question as posed. The optimal error and the
exact values of $h(n)$ are separate questions.

**Source.** [erdosproblems.com/117](https://www.erdosproblems.com/117), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #117,
https://www.erdosproblems.com/117.

**References.**

- [Er97f] Erdős, Paul, Some unsolved problems. Combinatorics, geometry and
  probability (Cambridge, 1993) (1997), 1-10.
  [[../library/extremal_graph_theory/erdos_1997_some_unsolved_problems/_index|library card, chapter at pp. 1-10]].
- [Py87] Pyber, L., The number of pairwise noncommuting elements and the index
  of the centre in a finite group. J. London Math. Soc. (2) (1987), 287-295.

**Formalization.** In Lean,
[[../library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/_index|haoruilee]]
proves the
[[../library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic|logarithmic estimate]]
and the
[[../library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_root_limit|root limit]]
for the least bound over all groups.
[[../library/analysis/plby_2026_lean_proofs/erdos_117|Boris Alexeev's development]]
also states the estimate and limit. Neither gives a general exact formula.

## Current assessment

Write $\omega(G)$ for the greatest size of a pairwise noncommuting set
when these sizes are bounded. Extraspecial $2$-groups give the lower
bound. For the upper bound the Lean proof assigns each $G$ with
$\omega(G)\le n$ a finite group with the same constraint. An Abelian
cover of this finite group lifts to one of $G$ with no more subgroups.
The proof first covers a nilpotent normal subgroup of the finite group,
then extends the cover. Since $\sqrt n\,(\log(n+2))^3=o(n)$, the
upper and lower bounds give the same exponential base.

Lecomte also claims
[[problems/group_theory/E0117/claims/2026_10_12_lecomte|the exact value from 63 onward]]
and, in November,
[[problems/group_theory/E0117/claims/2026_11_11_lecomte|the exact value for every positive integer]].
His
[[../library/group_theory/lecomte_2026_abelian_covers_index_centre_group/theorem_1_1|November formula]]
gives $1$ for $n=1,2$, $n$ for $3\le n\le6$, $10$ for $n=7,8$, and
$1+2^{\lfloor(n-1)/2\rfloor}$ for $n\ge9$. For $n\ge9$ he identifies
the extremizers up to isoclinism with extraspecial $2$-groups of order
$2^{1+2\lfloor(n-1)/2\rfloor}$. The upper bound compares covers and
noncommuting sets in fibers of a quotient. Passing to finite isoclinic
representatives includes infinite groups.

For $n\ge3$ Lecomte also claims $h(n)=1+\sqrt{\zeta(n)}$, where
$\zeta(n)$ is the maximum of $[G:Z(G)]$ under $\omega(G)\le n$. Only
the comparison with $\zeta$ uses his
[[../library/group_theory/lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity/_index|central-index preprint]].

The October and November proofs remain unverified here.

## Known Results

Pyber [Py87] proved exponential bounds $c_1^n<h(n)<c_2^n$ for absolute
constants $c_2>c_1>1$ and sufficiently large $n$. The upper bound uses
his estimate for the index of the center of a finite group with bounded
$\omega(G)$. The lower bound comes from extraspecial $2$-groups, an
example Erdős [Er97f] attributes to Isaacs. See
[[../library/group_theory/pyber_1987_number_pairwise_non_commuting_elements_index/_index|Pyber 1987]].

Lecomte's
[[../library/group_theory/lecomte_2026_eventual_exactness_rigidity_abelian_covers_groups/theorem_1_1|October theorem]]
claims that equality for $n\ge63$ holds precisely for groups with derived
subgroup of order two and elementary Abelian central quotient of rank
$2\lfloor(n-1)/2\rfloor$. His November paper claims this characterization
down to $n=9$.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/plby_2026_lean_proofs/erdos_117|plby_2026_lean_proofs / erdos_117]]
- [[../library/extremal_graph_theory/erdos_1997_some_unsolved_problems/_index|erdos_1997_some_unsolved_problems]]
- [[../library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/_index|haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization]]
- [[../library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos117_h_is_least|haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization / erdos117_h_is_least]]
- [[../library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos117_h_univ_eq|haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization / erdos117_h_univ_eq]]
- [[../library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_root_limit|haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization / erdos_117_root_limit]]
- [[../library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic|haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization / erdos_117_sharp_asymptotic]]
- [[../library/group_theory/lecomte_2026_abelian_covers_index_centre_group/_index|lecomte_2026_abelian_covers_index_centre_group]]
- [[../library/group_theory/lecomte_2026_abelian_covers_index_centre_group/theorem_1_1|lecomte_2026_abelian_covers_index_centre_group / theorem_1_1]]
- [[../library/group_theory/lecomte_2026_eventual_exactness_rigidity_abelian_covers_groups/_index|lecomte_2026_eventual_exactness_rigidity_abelian_covers_groups]]
- [[../library/group_theory/lecomte_2026_eventual_exactness_rigidity_abelian_covers_groups/theorem_1_1|lecomte_2026_eventual_exactness_rigidity_abelian_covers_groups / theorem_1_1]]
- [[../library/group_theory/lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity/_index|lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity]]
- [[../library/group_theory/lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity/corollary_1_4|lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity / corollary_1_4]]
- [[../library/group_theory/lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity/theorem_1_1|lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity / theorem_1_1]]
- [[../library/group_theory/lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity/theorem_1_2_v|lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity / theorem_1_2_v]]
- [[../library/group_theory/pyber_1987_number_pairwise_non_commuting_elements_index/_index|pyber_1987_number_pairwise_non_commuting_elements_index]]
- [[../library/group_theory/pyber_1987_number_pairwise_non_commuting_elements_index/corollary_p287|pyber_1987_number_pairwise_non_commuting_elements_index / corollary_p287]]
- [[../library/group_theory/pyber_1987_number_pairwise_non_commuting_elements_index/example_p288|pyber_1987_number_pairwise_non_commuting_elements_index / example_p288]]
- [[../library/group_theory/pyber_1987_number_pairwise_non_commuting_elements_index/lemma_3_1|pyber_1987_number_pairwise_non_commuting_elements_index / lemma_3_1]]
- [[../library/group_theory/pyber_1987_number_pairwise_non_commuting_elements_index/theorem_6_1|pyber_1987_number_pairwise_non_commuting_elements_index / theorem_6_1]]

<!-- END problem library links -->
