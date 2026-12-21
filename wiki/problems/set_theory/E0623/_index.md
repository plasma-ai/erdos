---
name: problems/set_theory/E0623
title: Problem 623
desc: |
  Asks whether every set mapping on a set $X$ of size $\aleph_\omega$, a
  function $f$ from the finite subsets of $X$ to $X$ with $f(A)\notin A$, has an
  infinite independent set.
tags:
- Set theory
status: claimed
claim: independent
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 623

[[problems/set_theory/_index|..]]

[[problems/set_theory/E0623/claims/_index|claims/]]: The 3 claim pages of Problem 623, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $X$ be a set of cardinality $\aleph_\omega$ and $f$ be a
function from the finite subsets of $X$ to $X$ such that $f(A)\not\in A$ for all
$A$. Must there exist an infinite $Y\subseteq X$ that is independent - that is,
for all finite $B\subset Y$ we have $f(B)\not\in Y$?

**Status.** Claimed.
[[problems/set_theory/E0623/claims/2026_06_04_lee|Lee]]
claims independence from ZFC, with the positive answer equiconsistent
with a measurable cardinal and the negative answer equiconsistent with
ZFC alone.
[[problems/set_theory/E0623/claims/2025_01_06_koepke|Komjáth's survey]]
credits the positive equiconsistency to Koepke.
[[problems/set_theory/E0623/claims/2026_08_21_crawford|Crawford]]
also claims consistency of the positive answer from a measurable cardinal.

**Source.** [erdosproblems.com/623](https://www.erdosproblems.com/623), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #623,
https://www.erdosproblems.com/623.

**References.**

- [Er99] Erdős, Paul, A selection of problems and results in combinatorics.
  Combin. Probab. Comput. (1999), 1-6.
- [ErHa58] Erdős, P. and Hajnal, A., On the structure of set mappings. Acta
  Math. Acad. Sci. Hungar. 9 (1958), 111-131.

**Formalization.** The
[Formal Conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/9d259649abe0b02d7a25f7589b872db679b35e21/FormalConjectures/ErdosProblems/623.lean)
states the question. Lee's development covers the equivalence with
Koepke's property.
[[../library/set_theory/xiang_2026_unified_first_order_zfc_constructibility_forcing_framework_lean_4/theorem_4_1|Xiang's Lean development]]
also reports both non-entailments relative to a model of ZFC with a
measurable cardinal.

## Current assessment

Koepke's
[[../library/set_theory/koepke_1984_consistency_strength_free_subset_property_omega/theorem_4_4|forcing theorem]]
produces a model of the free-subset property for structures with countably
many symbols from a measurable cardinal. Coding $f$ by one function for
each arity gives a positive answer in that model. The
[[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/problem_33|2025 survey]]
credits Koepke with equiconsistency for the set-mapping relation itself
but gives no reduction back to structures.

[[../library/set_theory/lee_2026_erdos_problem_623_free_subset_property/corollary_5_1|Lee's argument]]
passes through mappings with countable forbidden sets to get both
directions. Xiang's formalization claims independence with the measurable
cardinal assumption on consistency. It does not give the lower bound on
consistency strength of the positive answer.

The assessment covers the catalog, its forum and proof-claims tab,
Koepke's paper, Lee's manuscript and Crawford's summary. Komjáth's
Problem 33 commentary and Xiang's statements were read on 20 December
2026. The proofs were not independently verified or replayed here.

## Known Results

Erdős and Hajnal [ErHa58] gave counterexamples for
$\aleph_0\le|X|<\aleph_\omega$. A
[Palomar entry by liuhua](https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000007&version=1)
of 8 December 2026 reports a Lean proof in this smaller range. Only the
entry and challenge statement were read. Erdős [Er99] suggested that the
$\aleph_\omega$ case might be undecidable, as the catalog records.

Ritvik Nayak's forum post of 25 April 2026 reports that a counterexample
would have a fiber of size $\aleph_\omega$. Crawford describes the
positive consistency argument as found independently of Lee's. Xiang's
paper (§4.1) credits a link between single-valued mappings and the
structure property to Komjáth (1988), a paper not examined here.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/set_theory/erdos_1958_structure_set_mappings/_index|erdos_1958_structure_set_mappings]]
- [[../library/set_theory/erdos_1958_structure_set_mappings/problem_1|erdos_1958_structure_set_mappings / problem_1]]
- [[../library/set_theory/erdos_1958_structure_set_mappings/theorem_2|erdos_1958_structure_set_mappings / theorem_2]]
- [[../library/set_theory/koepke_1984_consistency_strength_free_subset_property_omega/_index|koepke_1984_consistency_strength_free_subset_property_omega]]
- [[../library/set_theory/koepke_1984_consistency_strength_free_subset_property_omega/theorem_2_2|koepke_1984_consistency_strength_free_subset_property_omega / theorem_2_2]]
- [[../library/set_theory/koepke_1984_consistency_strength_free_subset_property_omega/theorem_4_4|koepke_1984_consistency_strength_free_subset_property_omega / theorem_4_4]]
- [[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|komjath_2025_erdos_hajnal_problem_list]]
- [[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/problem_33|komjath_2025_erdos_hajnal_problem_list / problem_33]]
- [[../library/set_theory/lee_2026_erdos_problem_623_free_subset_property/_index|lee_2026_erdos_problem_623_free_subset_property]]
- [[../library/set_theory/lee_2026_erdos_problem_623_free_subset_property/corollary_5_1|lee_2026_erdos_problem_623_free_subset_property / corollary_5_1]]
- [[../library/set_theory/lee_2026_erdos_problem_623_free_subset_property/proposition_2_2|lee_2026_erdos_problem_623_free_subset_property / proposition_2_2]]
- [[../library/set_theory/lee_2026_erdos_problem_623_free_subset_property/proposition_3_1|lee_2026_erdos_problem_623_free_subset_property / proposition_3_1]]
- [[../library/set_theory/lee_2026_erdos_problem_623_free_subset_property/proposition_4_3|lee_2026_erdos_problem_623_free_subset_property / proposition_4_3]]
- [[../library/set_theory/lee_2026_erdos_problem_623_free_subset_property/theorem_1_1|lee_2026_erdos_problem_623_free_subset_property / theorem_1_1]]
- [[../library/set_theory/xiang_2026_unified_first_order_zfc_constructibility_forcing_framework_lean_4/_index|xiang_2026_unified_first_order_zfc_constructibility_forcing_framework_lean_4]]
- [[../library/set_theory/xiang_2026_unified_first_order_zfc_constructibility_forcing_framework_lean_4/theorem_4_1|xiang_2026_unified_first_order_zfc_constructibility_forcing_framework_lean_4 / theorem_4_1]]

<!-- END problem library links -->
