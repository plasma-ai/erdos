---
name: problems/graph_coloring/E0738
title: Problem 738
desc: |
  Every triangle-free graph of infinite chromatic number contains every
  finite tree as an induced subgraph.
tags:
- Graph theory
- Chromatic number
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 738

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E0738/claims/_index|claims/]]: The 1 claim page of Problem 738, one per claimant's result. The problem's
standing derives from it.

***

**Statement.** If $G$ has infinite chromatic number and is triangle-free
(contains no $K_3$) then must $G$ contain every tree as an induced subgraph?

**Statement (modified).** If $G$ has infinite chromatic number and is
triangle-free (contains no $K_3$) then must $G$ contain every finite tree
as an induced subgraph?

**Notes.** erdosproblems.com attributes the question to Gyárfás. The
[[../library/graph_coloring/scott_2018_survey_chi_boundedness/conjecture_3_1|Gyárfás–Sumner conjecture]]
concerns finite trees, and the formal-conjectures statement below
explicitly requires the tree to be finite. Allowing infinite trees would
give a negative answer. Take the disjoint union of finite triangle-free
graphs of unbounded chromatic number, for example the iterated Mycielski
graphs starting from $K_2$. The union has infinite chromatic number but
all its components are finite.

**Status.** Yes. Jedrzej Hodor, Freddie Illingworth, Piotr Micek and
Raphael Steiner
[[problems/graph_coloring/E0738/claims/2026_12_16_hodor_illingworth_micek_steiner|proved the finite Gyárfás–Sumner theorem]].
Its triangle-free case gives the assertion by de Bruijn–Erdős compactness.

**Source.** [erdosproblems.com/738](https://www.erdosproblems.com/738), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #738,
https://www.erdosproblems.com/738.

**Formalization.**
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/7424cd74dc8cb7085662442e23285d9fbaa6d8d2/FormalConjectures/ErdosProblems/738.lean)
states the finite-tree question. The four authors' Lean theorem
[[../library/graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner|GS.gyarfas_sumner]]
concerns finite hosts. Hong Haomiao's separate
[[../library/graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/erdos_738|Erdos738.erdos_738]]
imports the finite result and formalizes the compactness argument.

## Current assessment

Fix a finite tree $T$. If $G$ omits $T$ as an induced subgraph, every
finite induced subgraph of $G$ also omits $T$ and has clique number at
most two. The finite theorem gives one bound $c(T,2)$ on all their
chromatic numbers. By de Bruijn–Erdős compactness, $G$ would then have
a finite coloring, contrary to hypothesis.

This gives an
[[research/methods/chromatic_threshold_interfaces|equivalence with the finite bound]]
for triangle-free graphs. If the bound failed, the disjoint union of
finite counterexamples of unbounded chromatic number would omit $T$
because $T$ is connected.

## Known Results

Scott and Seymour's survey records the finite bound for
[[../library/graph_coloring/scott_2018_survey_chi_boundedness/item_3_4|paths]]
and for
[[../library/graph_coloring/scott_2018_survey_chi_boundedness/item_3_5|trees of radius two and certain subdivisions]].
The same compactness argument gives the assertion for these families.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/_index|hodor_et_al_2026_proof_gyarfas_sumner_conjecture]]
- [[../library/graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner|hodor_et_al_2026_proof_gyarfas_sumner_conjecture / gyarfas_sumner]]
- [[../library/graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/_index|hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge]]
- [[../library/graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/de_bruijn_erdos|hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge / de_bruijn_erdos]]
- [[../library/graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/erdos_738|hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge / erdos_738]]
- [[../library/graph_coloring/scott_2018_survey_chi_boundedness/_index|scott_2018_survey_chi_boundedness]]
- [[../library/graph_coloring/scott_2018_survey_chi_boundedness/conjecture_3_1|scott_2018_survey_chi_boundedness / conjecture_3_1]]
- [[../library/graph_coloring/scott_2018_survey_chi_boundedness/item_3_3|scott_2018_survey_chi_boundedness / item_3_3]]
- [[../library/graph_coloring/scott_2018_survey_chi_boundedness/item_3_4|scott_2018_survey_chi_boundedness / item_3_4]]
- [[../library/graph_coloring/scott_2018_survey_chi_boundedness/item_3_5|scott_2018_survey_chi_boundedness / item_3_5]]
- [[../library/graph_coloring/scott_2018_survey_chi_boundedness/item_3_6|scott_2018_survey_chi_boundedness / item_3_6]]

<!-- END problem library links -->
