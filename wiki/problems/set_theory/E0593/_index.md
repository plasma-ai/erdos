---
name: problems/set_theory/E0593
title: Problem 593
desc: |
  Samuil Petkov gives a Lean proof of Eric Li's classification of the
  finite triple systems that occur in every triple system of uncountable
  chromatic number.
tags:
- Set theory
- Graph theory
- Hypergraphs
- Chromatic number
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:05:49Z
---

# Problem 593

[[problems/set_theory/_index|..]]

[[problems/set_theory/E0593/claims/_index|claims/]]: The 2 claim pages of Problem 593, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Characterize those finite 3-uniform hypergraphs which appear in
every 3-uniform hypergraph of chromatic number $>\aleph_0$.

**Formulation.** A copy is an injection of the vertices taking triples
to triples. The host may contain additional triples on the image.
A coloring is proper if no triple is monochromatic. These conventions
follow §1 of [EGH75], which poses the question as
[[../library/set_theory/erdos_1975_set_systems_having_large_chromatic_number/problem_10|Problem 10]].

**Status.** A finite triple system occurs in every triple system of
uncountable chromatic number exactly when, after deleting isolated
vertices, distinct triples meet in at most one point, every triple
is incident with a bridge in the incidence graph and every Berge cycle
has even length.
[[problems/set_theory/E0593/claims/2026_06_23_li|Eric Li]]
first posted the classification.
[[problems/set_theory/E0593/claims/2026_07_15_petkov|Samuil Petkov]]
gave an alternative proof in Lean.

**Source.** [erdosproblems.com/593](https://www.erdosproblems.com/593), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #593,
https://www.erdosproblems.com/593.

**References.**

- [EGH75] Erdős, P. and Galvin, F. and Hajnal, A., On set-systems having large
  chromatic number and not containing prescribed subsystems. (1975), 425-513.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/593.lean).
Petkov's
[[../library/set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic|Lean theorem]]
proves both directions for non-induced copies. Li also supplies a Lean
development.

## Current assessment

The incidence graph joins each triple to its three points. At least one
of those three incidences must be a bridge, an edge whose deletion
disconnects its endpoints. A Berge cycle of length $m$ gives a simple
cycle of length $2m$ in this graph and conversely. Thus the cycle test
requires every simple cycle to have length divisible by four. Isolated
vertices do not affect the test. A host of uncountable chromatic number
has uncountably many vertices, so a copy of the reduced system always
extends to the isolated vertices.

Petkov credits
[[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|Li's Theorem 1.1]]
with the first public proof. For sufficiency Petkov cuts the incidence
graph along bridges and builds the required copy from expansions of
bipartite graphs. For necessity he constructs a host omitting the given
system whenever a test fails. The bridge and parity obstructions use
Li's sequence lifts. Li's preprint also addresses
[[problems/set_theory/E1177/_index|Problem 1177]].

## Known Results

For graphs, the erdosproblems.com commentary notes that every graph of
uncountable chromatic number contains every finite bipartite graph but may
omit any specified odd cycle. For triples, Petkov's
[[../library/set_theory/petkov_2026_obligatory_triple_systems_atoms_spectra_decompositions/theorem_a|Theorem A]]
states the equivalent construction from expansions of finite bipartite
graphs and edgeless systems by disjoint unions and one-point amalgamations.
The preprint also studies canonical decompositions and the possible numbers
of vertices, triples and components.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/graph_coloring/erdos_1995_problems_combinatorial_set_theory/_index|erdos_1995_problems_combinatorial_set_theory]]
- [[../library/graph_coloring/erdos_1995_problems_combinatorial_set_theory/section_6|erdos_1995_problems_combinatorial_set_theory / section_6]]
- [[../library/set_theory/erdos_1975_set_systems_having_large_chromatic_number/_index|erdos_1975_set_systems_having_large_chromatic_number]]
- [[../library/set_theory/erdos_1975_set_systems_having_large_chromatic_number/problem_10|erdos_1975_set_systems_having_large_chromatic_number / problem_10]]
- [[../library/set_theory/erdos_1975_set_systems_having_large_chromatic_number/theorem_14_4|erdos_1975_set_systems_having_large_chromatic_number / theorem_14_4]]
- [[../library/set_theory/erdos_1975_set_systems_having_large_chromatic_number/theorem_3_8|erdos_1975_set_systems_having_large_chromatic_number / theorem_3_8]]
- [[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/_index|li_2026_resolution_erdos_problems_593_1177_obligatory]]
- [[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|li_2026_resolution_erdos_problems_593_1177_obligatory / theorem_1_1]]
- [[../library/set_theory/petkov_2026_classification_obligatory_triple_systems/_index|petkov_2026_classification_obligatory_triple_systems]]
- [[../library/set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic|petkov_2026_classification_obligatory_triple_systems / is_obligatory_iff_isolated_reduction_intrinsic]]
- [[../library/set_theory/petkov_2026_obligatory_triple_systems_atoms_spectra_decompositions/_index|petkov_2026_obligatory_triple_systems_atoms_spectra_decompositions]]
- [[../library/set_theory/petkov_2026_obligatory_triple_systems_atoms_spectra_decompositions/theorem_a|petkov_2026_obligatory_triple_systems_atoms_spectra_decompositions / theorem_a]]

<!-- END problem library links -->
