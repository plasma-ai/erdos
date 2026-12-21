---
name: problems/set_theory/E0595
title: Problem 595
desc: |
  Asks whether there is an infinite $K_4$-free graph that is not a union of
  countably many triangle-free graphs.
tags:
- Graph theory
- Set theory
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 595

[[problems/set_theory/_index|..]]

[[problems/set_theory/E0595/claims/_index|claims/]]: The 3 claim pages of Problem 595, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is there an infinite graph $G$ which contains no $K_4$ and is not
the union of countably many triangle-free graphs?

**Status.** Claimed. Epoch AI and toktatop report constructions. Bloom's
catalog labeled Problem 595 OPEN and the identical first question of
[[problems/set_theory/E1174/_index|Problem 1174]] NOT DISPROVABLE, crediting
Shelah's consistency theorem.

**Source.** [erdosproblems.com/595](https://www.erdosproblems.com/595), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #595,
https://www.erdosproblems.com/595.

**References.**

- [Fo70] Folkman, Jon, Graphs with monochromatic complete subgraphs in every
  edge coloring. SIAM J. Appl. Math. (1970), 19-24.
- [NeRo75] Nešetřil, Jaroslav and Rödl, Vojtěch, Type theory of
  partition properties of graphs. (1975), 405-412.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/595.lean).
Both [[problems/set_theory/E0595/claims/2026_12_10_gpt_6_2_astra|GPT-6.2 Astra]]
and [[problems/set_theory/E0595/claims/2026_12_14_toktatop|toktatop]] have
Lean developments for the full statement. The
[Palomar entry of 15 December](https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000040&version=1)
by znhjsnb concerns only the finite variant here.

## Current assessment

Bloom's catalog labeled the problem OPEN and its remarks record only the finite
analog: Folkman [Fo70] for two colors and Nešetřil and Rödl [NeRo75] for
every $n$ proved that there is a $K_4$-free graph that is not the union of
$n$ triangle-free graphs, which is Folkman's Theorem 1 with $k_1=k_2=3$
(result page
[[../library/set_theory/folkman_1970_graphs_monochromatic_complete_subgraphs_every_edge/theorem_1|theorem_1]])
and its extension to every number of colors. The question itself, whether
one $K_4$-free graph defeats countably many colors, has a consistent positive
answer: Shelah (Lecture Notes in Math. 1401, 1989, Lemma 5.1 with $k(*)=3$
and $\mu=\aleph_0$) proved by forcing, with no large cardinal (the claim page
gives the reason), that such a graph can exist, so if ZFC is consistent it
cannot refute a positive answer; this is the accepted partial claim on
[[problems/set_theory/E0595/claims/1989_01_01_shelah|Shelah 1989]], with the
value `not_disprovable` that erdosproblems.com gives the identical first
question of Problem 1174. Komjáth's 2025 survey (Problem 53) lists
existence in ZFC as open.

Two constructions claim to force a monochromatic triangle under every
countable edge coloring. A triangle-free cover would contradict this by
coloring each edge with the first index covering it. In
[[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_595|Epoch AI's Lean proof]],
each vertex has a triangle-free neighborhood in earlier layers. In
[[../library/set_theory/toktatop_2026_candidate_solution_erdos_problem_595/theorem_1|toktatop's draft]],
the first difference of binary sequences restricts which edges can
cross a split. Both rules exclude a four-clique. The latter paper also
claims a proof in ZFC.

The sources checked on 2026-12-20 include the two repositories, Epoch
AI's report, Erdős Problem a Day and Palomar. Erdős Problem a Day reports
rebuilding both developments on 15 December. Neither proof was built
or independently reviewed here.

## Known Results

Any witness must have more than $\mathfrak c=2^{\aleph_0}$ vertices.
Otherwise assign distinct binary sequences to the vertices and color each
edge by the first coordinate where the sequences differ. Each color gives
a bipartite graph.
[Jared Wilder's repository](https://github.com/jaredwilder/erdos595-barrier-tower)
reports a formalization. The abstracts of Yi Yu's
[first](https://doi.org/10.5281/zenodo.24732895) and
[second](https://doi.org/10.5281/zenodo.24765530) notes describe further
necessary conditions on complete tripartite subgraphs of a witness.

The question is the first question of [[problems/set_theory/E1174/_index|Problem 1174]]
in other words. [[research/erdos_1171/connections|The Problem 1171 connections page]]
holds author-recorded research on the reach of that folder's finite-color
partition relations here; it is not a claim.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|epoch_ai_2026_lean_open_problems_results]]
- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_595|epoch_ai_2026_lean_open_problems_results / erdos_595]]
- [[../library/set_theory/erdos_1967_decomposition_graphs/_index|erdos_1967_decomposition_graphs]]
- [[../library/set_theory/erdos_1967_decomposition_graphs/definitions|erdos_1967_decomposition_graphs / definitions]]
- [[../library/set_theory/erdos_1967_decomposition_graphs/item_2_7|erdos_1967_decomposition_graphs / item_2_7]]
- [[../library/set_theory/erdos_1967_decomposition_graphs/section_5_display_1|erdos_1967_decomposition_graphs / section_5_display_1]]
- [[../library/set_theory/erdos_1967_decomposition_graphs/theorem_1|erdos_1967_decomposition_graphs / theorem_1]]
- [[../library/set_theory/erdos_1967_decomposition_graphs/theorem_6|erdos_1967_decomposition_graphs / theorem_6]]
- [[../library/set_theory/erdos_1967_decomposition_graphs/theorem_7|erdos_1967_decomposition_graphs / theorem_7]]
- [[../library/set_theory/erdos_1987_problems_finite_infinite_graphs/_index|erdos_1987_problems_finite_infinite_graphs]]
- [[../library/set_theory/erdos_1987_problems_finite_infinite_graphs/problem_5|erdos_1987_problems_finite_infinite_graphs / problem_5]]
- [[../library/set_theory/folkman_1970_graphs_monochromatic_complete_subgraphs_every_edge/_index|folkman_1970_graphs_monochromatic_complete_subgraphs_every_edge]]
- [[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|komjath_2025_erdos_hajnal_problem_list]]
- [[../library/set_theory/shelah_1989_consistency_positive_partition_theorems_graphs_models/_index|shelah_1989_consistency_positive_partition_theorems_graphs_models]]
- [[../library/set_theory/shelah_1989_consistency_positive_partition_theorems_graphs_models/conclusion_1_6|shelah_1989_consistency_positive_partition_theorems_graphs_models / conclusion_1_6]]
- [[../library/set_theory/shelah_1989_consistency_positive_partition_theorems_graphs_models/conclusion_4_2|shelah_1989_consistency_positive_partition_theorems_graphs_models / conclusion_4_2]]
- [[../library/set_theory/shelah_1989_consistency_positive_partition_theorems_graphs_models/lemma_5_1|shelah_1989_consistency_positive_partition_theorems_graphs_models / lemma_5_1]]
- [[../library/set_theory/toktatop_2026_candidate_solution_erdos_problem_595/_index|toktatop_2026_candidate_solution_erdos_problem_595]]
- [[../library/set_theory/toktatop_2026_candidate_solution_erdos_problem_595/theorem_1|toktatop_2026_candidate_solution_erdos_problem_595 / theorem_1]]

<!-- END problem library links -->
