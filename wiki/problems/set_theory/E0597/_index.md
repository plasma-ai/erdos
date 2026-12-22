---
name: problems/set_theory/E0597
title: Problem 597
desc: |
  A bipartite graph of size $\aleph_1$ with no $K_{\aleph_0,\aleph_0}$ refutes
  $\omega_1^2\to(\omega_1\omega,G)^2$. The assertion for all finite
  $K_4$-free graphs is independent of ZFC if ZFC is consistent.
tags:
- Graph theory
- Ramsey theory
- Set theory
parts:
- general
- finite
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:01:40Z
---

# Problem 597

[[problems/set_theory/_index|..]]

[[problems/set_theory/E0597/claims/_index|claims/]]: The 6 claim pages of Problem 597, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $G$ be a graph on at most $\aleph_1$ vertices which contains
no $K_4$ and no $K_{\aleph_0,\aleph_0}$ (the complete bipartite graph with
$\aleph_0$ vertices in each class). Is it true that

$$
\omega_1^2 \to (\omega_1\omega, G)^2?
$$

What about finite $G$?

**Formulation.** Erdős first asked the question with $K_4$ as the only
excluded subgraph, in the paragraph after Problem 3 of
[[../library/set_theory/erdos_1987_problems_finite_infinite_graphs/_index|Erdős 1987]]
(printed p. 224): "Perhaps if $G$ is any graph of power $\aleph_1$ which
contains no $K_4$ then $\omega_1^2 \rightarrow (\omega_1\omega,G)^2$." In
the same paragraph he reports that Baumgartner had just shown
$\omega_1^2\not\to(\omega_1\omega,K(\aleph_0,\aleph_0))^2$. If this holds,
it rules out the first formulation, since the biclique is $K_4$-free and
can be enlarged by isolated vertices to size $\aleph_1$. Erdős then
asks whether excluding both $K(4)$ and $K(\aleph_0,\aleph_0)$ suffices
and whether it may be necessary to restrict $G$ to finite order. He gives
Baumgartner's relation without proof or hypotheses.
[[problems/set_theory/E0597/claims/2026_09_09_li|Li's claim]]
takes it as a hypothesis. For finite $G$ the two forms coincide, since no
finite graph contains $K_{\aleph_0,\aleph_0}$. erdosproblems.com states the
problem with both excluded subgraphs, and that question sets the standing.

**Status.** Solved. Howe, Huffman, Kohlmeyer and Kruer give a
counterexample to the general assertion in ZFC. The finite assertion
is independent of ZFC if ZFC is consistent. Bloom's catalog labels the
problem open.

**Source.** [erdosproblems.com/597](https://www.erdosproblems.com/597), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #597,
https://www.erdosproblems.com/597.

**Formalization.**
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/597.lean)
states both questions. Howe, Huffman, Kohlmeyer and Kruer claim a Lean
disproof of the first and formal independence of a first-order encoding
of the second. Li's development assumes the negative biclique relation.

## Current assessment

The red set must have inherited order type $\omega_1\cdot\omega$.
A blue copy is an injection preserving edges. Extra blue edges are
allowed, and the copy has no order constraint.

For the first question,
[[problems/set_theory/E0597/claims/2026_11_12_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
give a connected bipartite counterexample of diameter at most three.
Their blue graph joins strictly nested intervals. Every set of type
$\omega_1\omega$ contains a blue edge, yet every nonempty induced
subgraph has a vertex of at most countable degree. This excludes a
tree with $\aleph_1$ children at each vertex. Two additional vertices
in the target give the diameter bound while preserving both exclusions.
[[problems/set_theory/E0597/claims/2026_12_03_yu|Yu's proposed counterexample]]
uses an enumeration increasing within each row to bound the rank of any
blue rooted copy by its starting row.

Howe, Huffman, Kohlmeyer and Kruer fix one finite $K_4$-free graph
$H_0$ in ZFC. Under the continuum hypothesis the relation fails for $H_0$.
Martin's axiom for $\aleph_1$ dense sets gives the relation for every
finite graph by Baumgartner's partition theorem. If ZFC is consistent,
the
[[../library/set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/corollary_1_3|two independence conclusions]]
apply to the universal finite question and to the single assertion for
$H_0$. Some individual finite targets are already settled in ZFC.

Plasma AI accepted the four authors' written proof of 12 November 2026
after
[[problems/set_theory/E0597/claims/evidence/verify/whole_claim/report|independent mathematical review]]
and a separate
[[problems/set_theory/E0597/claims/evidence/verify/whole_claim/grade|grade]]
on 22 December 2026. The review checked Baumgartner's result as stated
by Chen, Garti and Weinert and the relative consistency inputs in
Neeman's notes. Baumgartner's chapter and the cited theorem number
were unavailable for direct checking. Sources read on 20 December 2026 include
Formal Conjectures, the authors' repository and prize submission,
Hexagon, Zenodo and Palomar. No Lean proof was rebuilt.

## Known Results

[[problems/set_theory/E0597/claims/1971_09_01_erdos_hajnal|Erdős and Hajnal]]
proved $\omega_1^2\to(\omega_1\omega,3)^2$ in ZFC, covering every graph
on at most three vertices. Under $\mathrm{MA}_{\aleph_1}$,
[[problems/set_theory/E0597/claims/1989_01_01_baumgartner|Baumgartner's theorem]]
states $\omega_1\omega\to(\omega_1\omega,n)^2$ for every finite $n$.
Restriction to that initial segment suffices for any $n$-vertex target.

[[problems/set_theory/E0597/claims/2026_07_27_white|White and Claude]]
claim the relation in ZFC for finite $K_4$-free block graphs by closure
under disjoint unions and one-point sums. Their reduction to $2$-connected
targets leaves $C_4$ and $K_4-e$ outside this class.
[[problems/set_theory/E0597/claims/2026_09_09_li|Alex Chengyu Li]]
claims a bipartite counterexample of size $\aleph_1$ conditional on
Baumgartner's negative relation for $K_{\aleph_0,\aleph_0}$. The two
counterexamples discussed above avoid that hypothesis.

The
[Palomar entry by Stone Mele](https://palomar-registry.org/entry?id=PALOMAR-2026-12-06-000080&version=1)
of 6 December 2026 claims that the negative biclique relation holds
under the continuum hypothesis and fails under a consequence of
$\mathrm{MA}_{\aleph_1}$. This concerns Li's hypothesis. The Statement
excludes that biclique as a target.

[[research/erdos_1171/connections|The Problem 1171 connections page]] holds
author-recorded research relating this question to
[[problems/set_theory/E1171/_index|Problem 1171]].
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/set_theory/baumgartner_1989_remarks_partition_ordinals/_index|baumgartner_1989_remarks_partition_ordinals]]
- [[../library/set_theory/baumgartner_1989_remarks_partition_ordinals/main_theorem|baumgartner_1989_remarks_partition_ordinals / main_theorem]]
- [[../library/set_theory/chen_2018_cardinal_characteristics_continuum_partitions/_index|chen_2018_cardinal_characteristics_continuum_partitions]]
- [[../library/set_theory/erdos_1987_problems_finite_infinite_graphs/_index|erdos_1987_problems_finite_infinite_graphs]]
- [[../library/set_theory/erdos_1987_problems_finite_infinite_graphs/problem_3|erdos_1987_problems_finite_infinite_graphs / problem_3]]
- [[../library/set_theory/garti_2025_problem_erdos_hajnal/_index|garti_2025_problem_erdos_hajnal]]
- [[../library/set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/_index|howe_et_al_2026_erdos_problem_597_finite_target_independence]]
- [[../library/set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/corollary_1_3|howe_et_al_2026_erdos_problem_597_finite_target_independence / corollary_1_3]]
- [[../library/set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_1|howe_et_al_2026_erdos_problem_597_finite_target_independence / theorem_1_1]]
- [[../library/set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_2|howe_et_al_2026_erdos_problem_597_finite_target_independence / theorem_1_2]]
- [[../library/set_theory/yu_2026_erdos_problem_597_zfc_counterexample_countable_ranks/_index|yu_2026_erdos_problem_597_zfc_counterexample_countable_ranks]]
- [[../library/set_theory/yu_2026_erdos_problem_597_zfc_counterexample_countable_ranks/theorem_1|yu_2026_erdos_problem_597_zfc_counterexample_countable_ranks / theorem_1]]

<!-- END problem library links -->
