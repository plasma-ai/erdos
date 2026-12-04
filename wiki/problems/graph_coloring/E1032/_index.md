---
name: problems/graph_coloring/E1032
title: Problem 1032
desc: |
  Asks whether, for arbitrarily large $n$, some $4$-chromatic critical graph on
  $n$ vertices has minimum degree $\gg n$. Such a graph has chromatic number
  $4$, and deleting any edge drops it to $3$.
tags:
- Graph theory
- Chromatic number
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-04T04:44:24Z
---

# Problem 1032

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E1032/claims/_index|claims/]]: The 1 claim page of Problem 1032, one per claimant's result; the problem's standing derives from them.

***

**Statement.** We say that a graph is $4$-chromatic critical if it has chromatic
number $4$, and removing any edge decreases the chromatic number to $3$.

Is there, for arbitrarily large $n$, a $4$-chromatic critical graph on $n$
vertices with minimum degree $\gg n$?

**Status.** Claimed: a pending Lean proof submitted to Conjectures.io under the
handle EthanYang
([[problems/graph_coloring/E1032/claims/2026_10_24_ethanyang|its claim page]])
claims the answer no: every $4$-chromatic critical graph on $n$ vertices has
minimum degree $o(n)$.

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
added on 29 October 2026. The Lean refutation of Conjectures.io's own
statement of the question is described on
[[problems/graph_coloring/E1032/claims/2026_10_24_ethanyang|its claim page]].

## Current assessment

The [[research/finite_graph_coloring_obstructions/_index|explicit Toft-family argument]]
gives 4-chromatic edge-critical graphs on $4s$ vertices with
$s^2+4s$ edges but minimum degree three, for odd $s\ge3$. It includes
colorings after every type of edge deletion and exact checks for
$s=3,5,7$. The dense bipartite core illustrates why a subgraph chosen
only to improve minimum degree can lose the required chromatic number
and criticality. This author-recorded obstruction does not rule out the
requested constructions, and no broader standing survey is supplied.

A Lean proof submitted to Conjectures.io under the handle EthanYang, which, as
Conjectures.io's record states, its kernel verified on 24 October 2026, on Lean
`v4.35.0-rc2`, and Conjectures.io certified, claims the answer no: for every
$\varepsilon>0$, every $4$-chromatic critical graph on enough vertices $n$ has a
vertex of degree less than $\varepsilon n$. It is a pending full claim on
[[problems/graph_coloring/E1032/claims/2026_10_24_ethanyang|its claim page]],
and the problem's standing is claimed.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]]
- [[../library/graph_coloring/erdos_1988_some_aspects_my_work_gabriel_dirac/_index|erdos_1988_some_aspects_my_work_gabriel_dirac]]
- [[../library/graph_coloring/erdos_1988_some_aspects_my_work_gabriel_dirac/conjecture_p112|erdos_1988_some_aspects_my_work_gabriel_dirac / conjecture_p112]]
- [[../library/graph_coloring/jensen_2002_dense_critical_vertex_critical_graphs/_index|jensen_2002_dense_critical_vertex_critical_graphs]]
- [[../library/graph_coloring/jensen_2002_dense_critical_vertex_critical_graphs/theorem_3|jensen_2002_dense_critical_vertex_critical_graphs / theorem_3]]
- [[../library/graph_coloring/simonovits_1972_colour_critical_graphs/_index|simonovits_1972_colour_critical_graphs]]
- [[../library/graph_coloring/simonovits_1972_colour_critical_graphs/theorem_5|simonovits_1972_colour_critical_graphs / theorem_5]]
- [[../library/graph_coloring/simonovits_1972_colour_critical_graphs/theorem_6|simonovits_1972_colour_critical_graphs / theorem_6]]

<!-- END problem library links -->
