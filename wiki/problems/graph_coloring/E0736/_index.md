---
name: problems/graph_coloring/E0736
title: Problem 736
desc: |
  Asks whether, for every graph $G$ of chromatic number $\aleph_1$ and every
  cardinal $m$, there is a graph of chromatic number $m$ all of whose finite
  subgraphs occur in $G$.
tags:
- Graph theory
- Chromatic number
status: claimed
claim: disproved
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

**Status.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer
[[problems/graph_coloring/E0736/claims/2026_11_11_howe_huffman_kohlmeyer_kruer|claim a counterexample in ZFC]]
at $m=(2^{\aleph_0})^+$. Komjáth and Shelah [KoSh05] proved it consistent
with ZFC that one graph of chromatic number $\aleph_1$ fails the
requirement for all $m>\aleph_2$.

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

**Formalization.** The
[Lean development](https://github.com/Ghuffy1/erdos736-jsp)
states the continuum bound as `Erdos736.full_solution` and the negative
answer as `Erdos736.erdos_736`.

## Current assessment

Howe, Huffman, Kohlmeyer and Kruer claim a graph $G$ of chromatic number
$\aleph_1$ admitting, for each $j\ge0$, a finite coloring that excludes
monochromatic odd closed walks of length at most $2j+3$. If every finite
subgraph of $H$ embeds into $G$, compactness transfers these colorings to
$H$. The sequence of colors at each vertex would split $H$ into at most
$2^{\aleph_0}$ bipartite classes. Thus the proposed $G$ would preclude
any $G_m$ for $m>2^{\aleph_0}$, without a hypothesis on the continuum.

The
[[problems/graph_coloring/E0736/claims/2002_12_04_komjath_shelah|Komjáth–Shelah consistency result]]
gives a graph of size and chromatic number $\aleph_1$ in a model where
every such $H$ has chromatic number at most $\aleph_2$. It follows that
ZFC, if consistent, cannot prove a positive answer. Theorem 4 of the
same paper gives a consistent positive result for starting chromatic
numbers at least $\aleph_2$. The erdosproblems.com commentary credits
the consistency result to Komjáth alone; the paper is joint and attributes
Theorem 3 to Komjáth. Erdős printed Taylor's conjecture, with the broader
question about the families $\mathcal{F}_\alpha$, in his 1981 problem paper
([[../library/set_systems/erdos_1981_combinatorial_problems_which_i_would_most/_index|card]]),
and Problem 2 of Erdős, Hajnal and Shelah
([[../library/graph_coloring/erdos_1974_general_properties_chromatic_numbers/_index|card]])
would have answered it positively.

Search scope: the erdosproblems.com problem page and discussion thread (label
NOT PROVABLE; no comments, proof claims or formalized statement), the Crossref
record of the journal paper, the arXiv version of the paper, and the community
database. The prize submission, Hexagon manuscript and Lean conclusions
were read on 20 December 2026. The construction was not independently
verified and the Lean development was not built.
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
