---
name: problems/graph_coloring/E1032
title: Problem 1032
desc: |
  Every $4$-chromatic critical graph on $n$ vertices has minimum
  degree at most $112n/\log n$, ruling out linear growth.
tags:
- Graph theory
- Chromatic number
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:33:45Z
---

# Problem 1032

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E1032/claims/_index|claims/]]: The 2 claim pages of Problem 1032, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** We say that a graph is $4$-chromatic critical if it has chromatic
number $4$, and removing any edge decreases the chromatic number to $3$.

Is there, for arbitrarily large $n$, a $4$-chromatic critical graph on $n$
vertices with minimum degree $\gg n$?

**Status.** No. The
[[problems/graph_coloring/E1032/claims/2026_12_21_davis|proof in the collection of OpenAI Codex and Cinna Davis]]
gives $\delta(G)\log n\le112n$ for every such graph. The collection
credits [[problems/graph_coloring/E1032/claims/2026_10_24_ethanyang|Ethan Yang]]
with the earlier upper estimate. In particular the minimum degree
is $o(n)$.

**Source.** [erdosproblems.com/1032](https://www.erdosproblems.com/1032),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1032,
https://www.erdosproblems.com/1032.

**References.**

- [Er93] Erdős, Paul, Some of my favorite solved and unsolved problems in
  graph theory. Quaestiones Math. 16 (1993), 333--350; Chapter IV, printed
  p. 341. Erdős poses the question in the words "Is there a 4-chromatic
  critical graph on $n$ vertices every vertex of which has degree
  $>\epsilon n$ (for some $\epsilon>0$)", says he asked it more than twenty
  years earlier, and notes that Dirac's original example is $6$-chromatic
  critical with every degree above $n/2$. He reports the problem still open
  for $4$- and $5$-chromatic graphs, and names the independent constructions
  of Simonovits [36] and Toft [37] of $4$-chromatic critical graphs on $n$
  vertices with every degree greater than $cn^{1/3}$ as the best result known
  to him. erdosproblems.com cites p. 341 ([Er93,p.341]), where the library card
  locates the passage. Library home:
  [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]].
- [Si72] Simonovits, M., On colour-critical graphs. Studia Sci. Math. Hungar.
  (1972), 67-81.
- [To72] Toft, B., Two theorems on critical $4$-chromatic graphs. Studia Sci.
  Math. Hungar. (1972), 83-89.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1032.lean),
added on 29 October 2026. The
[[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1032_degree_bound|Lean upper bound]]
uses the edge-deletion convention here, allowing isolated vertices.
The formal-conjectures statement also requires vertex criticality,
so the negative answer applies there too. Yang's
[[problems/graph_coloring/E1032/claims/2026_10_24_ethanyang|Conjectures.io submission]]
uses the edge-deletion convention.

## Current assessment

For each oriented edge $uv$ choose a three-coloring of $G-uv$.
It must give $u$ and $v$ the same color, since otherwise it would
color $G$. It gives every other edge distinct endpoint colors.
Thus each edge is monochromatic at exactly two indices, its two
orientations. The
[[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1032_degree_bound|counting argument]]
bounds the number of indices in terms of the colors available at
each vertex. Comparing this with the degree sum gives the estimate
above. For any $\varepsilon>0$, a graph with
$\delta(G)\ge\varepsilon n$ must have $n\le\exp(112/\varepsilon)$.

The stronger question of the maximum possible minimum degree also
requires a lower bound. The
[collection's note](https://itsdavis.com/solved-conjectures/results/erdos-1032-order/)
claims a matching construction of order $n/\log n$ for every
sufficiently large $n$.

The [[research/finite_graph_coloring_obstructions/_index|explicit Toft-family argument]]
gives 4-chromatic edge-critical graphs on $4s$ vertices with
$s^2+4s$ edges but minimum degree three, for odd $s\ge3$. It includes
colorings after every type of edge deletion and exact checks for
$s=3,5,7$. The dense bipartite core illustrates why a subgraph chosen
only to improve minimum degree can lose the required chromatic number
and criticality.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/davis_2026_solved_conjectures/_index|davis_2026_solved_conjectures]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1032_degree_bound|davis_2026_solved_conjectures / erdos_1032_degree_bound]]
- [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]]
- [[../library/graph_coloring/erdos_1988_some_aspects_my_work_gabriel_dirac/_index|erdos_1988_some_aspects_my_work_gabriel_dirac]]
- [[../library/graph_coloring/erdos_1988_some_aspects_my_work_gabriel_dirac/conjecture_p112|erdos_1988_some_aspects_my_work_gabriel_dirac / conjecture_p112]]
- [[../library/graph_coloring/jensen_2002_dense_critical_vertex_critical_graphs/_index|jensen_2002_dense_critical_vertex_critical_graphs]]
- [[../library/graph_coloring/jensen_2002_dense_critical_vertex_critical_graphs/theorem_3|jensen_2002_dense_critical_vertex_critical_graphs / theorem_3]]
- [[../library/graph_coloring/simonovits_1972_colour_critical_graphs/_index|simonovits_1972_colour_critical_graphs]]
- [[../library/graph_coloring/simonovits_1972_colour_critical_graphs/theorem_5|simonovits_1972_colour_critical_graphs / theorem_5]]
- [[../library/graph_coloring/simonovits_1972_colour_critical_graphs/theorem_6|simonovits_1972_colour_critical_graphs / theorem_6]]

<!-- END problem library links -->
