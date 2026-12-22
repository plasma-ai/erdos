---
name: problems/graph_coloring/E0736
title: Problem 736
desc: |
  Some graph $G$ of chromatic number $\aleph_1$ has the property that
  every graph whose finite subgraphs occur in $G$ has chromatic number
  at most the continuum. This refutes Taylor's conjecture.
tags:
- Graph theory
- Chromatic number
status: solved
claim: disproved
erdosproblems_label: not provable
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 736

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E0736/claims/_index|claims/]]: The 2 claim pages of Problem 736, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $G$ be a graph with chromatic number $\aleph_1$. Is there,
for every cardinal number $m$, some graph $G_m$ of chromatic number $m$ such
that every finite subgraph of $G_m$ is a subgraph of $G$?

**Status.** No. Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer
[[problems/graph_coloring/E0736/claims/2026_11_11_howe_huffman_kohlmeyer_kruer|construct one graph]]
$G$ of chromatic number $\aleph_1$ for which no such $G_m$ exists for
any $m>2^{\aleph_0}$. In particular, take the cardinal successor of the
continuum, $m=(2^{\aleph_0})^+$.

The question is Walter Taylor's conjecture at $\aleph_1$. The general form
replaces $\aleph_1$ by any uncountable cardinal $\kappa$. Erdős asked more
broadly which families $\mathcal{F}_\alpha$ of finite graphs contain all the
finite subgraphs of some graph of chromatic number $\aleph_\alpha$.

**Source.** [erdosproblems.com/736](https://www.erdosproblems.com/736), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #736,
https://www.erdosproblems.com/736.

**References.**

- [KoSh05] Komjáth, Péter and Shelah, Saharon, Finite subgraphs of uncountably
  chromatic graphs. J. Graph Theory (2005), 28-38.

**Formalization.** The four authors prove the continuum bound in
[`Erdos736.full_solution`](https://github.com/Ghuffy1/erdos736-jsp/blob/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59/Erdos736.lean#L1884-L1890)
and the negative answer in
[`Erdos736.erdos_736`](https://github.com/Ghuffy1/erdos736-jsp/blob/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59/Erdos736.lean#L1899-L1907).

## Current assessment

In the proof of
[[../library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1|Theorem 1.1]],
the authors give a finite coloring of $G$ for each integer $j\ge0$
with no monochromatic odd closed walk of length at most $2j+3$.
If every finite subgraph of $H$ occurs in $G$, each finite part of $H$
inherits such a coloring. Copies are injective and may have extra edges.
Compactness gives a coloring of all of $H$ for each $j$.

Group vertices of $H$ by their sequences of colors. There are at most
$2^{\aleph_0}$ groups. An odd cycle within one group would violate the
coloring condition for large enough $j$, so each group is bipartite.
Two colors per group still use at most $2^{\aleph_0}$ colors in all.
This bound requires no continuum hypothesis.

The
[[problems/graph_coloring/E0736/claims/2002_12_04_komjath_shelah|Komjáth–Shelah consistency result]]
[KoSh05] gives a graph of size and chromatic number $\aleph_1$ in a
model where every such $H$ has chromatic number at most $\aleph_2$.
Thus ZFC, if consistent, cannot prove a positive answer. The joint paper
credits
[[../library/set_theory/komjath_2002_finite_subgraphs_uncountably_chromatic_graphs/theorem_3|Theorem 3]]
to Komjáth. Its
[[../library/set_theory/komjath_2002_finite_subgraphs_uncountably_chromatic_graphs/theorem_4|Theorem 4]]
gives a consistent positive result in a different model for starting
chromatic numbers at least $\aleph_2$ and targets of chromatic number
at least $m$.

Erdős printed Taylor's conjecture and the broader question about the
families $\mathcal{F}_\alpha$ in his
[[../library/set_systems/erdos_1981_combinatorial_problems_which_i_would_most/_index|1981 problem paper]].
A positive answer to
[[../library/graph_coloring/erdos_1974_general_properties_chromatic_numbers/problem_2|Problem 2]]
of Erdős, Hajnal and Shelah would have given graphs $H$ of arbitrarily
large chromatic number whose finite subgraphs all occur in $G$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/graph_coloring/erdos_1974_general_properties_chromatic_numbers/_index|erdos_1974_general_properties_chromatic_numbers]]
- [[../library/graph_coloring/erdos_1974_general_properties_chromatic_numbers/problem_2|erdos_1974_general_properties_chromatic_numbers / problem_2]]
- [[../library/graph_coloring/erdos_1974_general_properties_chromatic_numbers/theorem_1|erdos_1974_general_properties_chromatic_numbers / theorem_1]]
- [[../library/graph_coloring/erdos_1974_general_properties_chromatic_numbers/theorem_2|erdos_1974_general_properties_chromatic_numbers / theorem_2]]
- [[../library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/_index|howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs]]
- [[../library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/proposition_2_1|howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs / proposition_2_1]]
- [[../library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1|howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs / theorem_1_1]]
- [[../library/ramsey_theory/erdos_1975_problems_results_finite_infinite_graphs/_index|erdos_1975_problems_results_finite_infinite_graphs]]
- [[../library/ramsey_theory/erdos_1975_problems_results_finite_infinite_graphs/conjecture_p183_taylor|erdos_1975_problems_results_finite_infinite_graphs / conjecture_p183_taylor]]
- [[../library/set_systems/erdos_1981_combinatorial_problems_which_i_would_most/_index|erdos_1981_combinatorial_problems_which_i_would_most]]
- [[../library/set_theory/komjath_2002_finite_subgraphs_uncountably_chromatic_graphs/_index|komjath_2002_finite_subgraphs_uncountably_chromatic_graphs]]
- [[../library/set_theory/komjath_2002_finite_subgraphs_uncountably_chromatic_graphs/theorem_3|komjath_2002_finite_subgraphs_uncountably_chromatic_graphs / theorem_3]]
- [[../library/set_theory/komjath_2002_finite_subgraphs_uncountably_chromatic_graphs/theorem_4|komjath_2002_finite_subgraphs_uncountably_chromatic_graphs / theorem_4]]

<!-- END problem library links -->
