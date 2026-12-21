---
name: problems/set_theory/E0593
title: Problem 593
desc: |
  Asks for a characterization of the finite $3$-uniform hypergraphs that appear
  in every $3$-uniform hypergraph of uncountable chromatic number.
tags:
- Set theory
- Graph theory
- Hypergraphs
- Chromatic number
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 593

[[problems/set_theory/_index|..]]

[[problems/set_theory/E0593/claims/_index|claims/]]: The 2 claim pages of Problem 593, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Characterize those finite 3-uniform hypergraphs which appear in
every 3-uniform hypergraph of chromatic number $>\aleph_0$.

**Status.** Claimed. Eric Li and Samuil Petkov claim the same classification.
Bloom's catalog labeled the problem OPEN and erdosproblems.com showed no
verdict on either proof claim when read on 2026-10-06.

**Source.** [erdosproblems.com/593](https://www.erdosproblems.com/593), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #593,
https://www.erdosproblems.com/593.

**References.**

- [EGH75] Erdős, P. and Galvin, F. and Hajnal, A., On set-systems having large
  chromatic number and not containing prescribed subsystems. (1975), 425-513.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/593.lean).
Both authors supply Lean developments. Petkov's
[[../library/set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic|registered theorem]]
quantifies over hosts in the same universe as the finite system.

## Current assessment

[[problems/set_theory/E0593/claims/2026_06_23_li|Eric Li]] and
[[problems/set_theory/E0593/claims/2026_07_15_petkov|Samuil Petkov]]
claim that a finite triple system is forced by uncountable chromatic number
exactly when, after removal of isolated vertices, distinct triples share at
most one point, each triple meets a bridge in the incidence graph and every
Berge cycle is even. Copies need not be induced. Petkov credits Li's June
preprint with the first public classification. His alternative proof also
uses sequence lifts to construct hosts avoiding forbidden configurations.
Li's preprint also addresses [[problems/set_theory/E1177/_index|Problem 1177]].

The sources checked include erdosproblems.com, Li's arXiv record, the two
authors' repositories and, on 2026-12-20, Petkov's Palomar and Hexagon
postings. Neither proof was independently reviewed or built here.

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
