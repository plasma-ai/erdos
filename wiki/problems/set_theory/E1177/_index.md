---
name: problems/set_theory/E1177
title: Problem 1177
desc: |
  Eric Li proves the size bound and the transfer between uncountable
  chromatic numbers for triple systems avoiding a finite system. Two
  separately avoidable systems need not be jointly avoidable.
tags:
- Set theory
- Chromatic number
- Hypergraphs
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:39:02Z
---

# Problem 1177

[[problems/set_theory/_index|..]]

[[problems/set_theory/E1177/claims/_index|claims/]]: The 1 claim page of Problem 1177, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $G$ be a finite $3$-uniform hypergraph, and let $F_G(\kappa)$
denote the collection of $3$-uniform hypergraphs with chromatic number $\kappa$
not containing $G$.

If $F_G(\aleph_1)$ is not empty then there exists $X\in F_G(\aleph_1)$ of
cardinality at most $2^{2^{\aleph_0}}$.

If both $F_G(\aleph_1)$ and $F_H(\aleph_1)$ are non-empty then
$F_G(\aleph_1)\cap F_H(\aleph_1)$ is non-empty.

If $\kappa,\lambda$ are uncountable cardinals and $F_G(\kappa)$ is non-empty
then $F_G(\lambda)$ is non-empty.

**Formulation.** A triple system is a simple $3$-uniform hypergraph.
Containment means an injection on vertices taking triples to triples.
Extra triples on the image are allowed. The chromatic number is the
least number of colors in a vertex coloring with no monochromatic
triple. Size counts vertices.

**Status.** [[problems/set_theory/E1177/claims/2026_06_23_li|Eric Li]]
proves that the answers are yes, no and yes. The size bound holds,
and avoidance at one uncountable chromatic number implies avoidance
at every such number. Two triples sharing a pair and the loose
$7$-cycle can each be avoided at $\aleph_1$, but no uncountably
chromatic system avoids both.

**Source.** [erdosproblems.com/1177](https://www.erdosproblems.com/1177),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1177,
https://www.erdosproblems.com/1177.

**References.**

- [Va99] Some of Paul's favorite problems, booklet for the conference "Paul
  Erdős and his mathematics", Budapest, July 1999.
  [[../library/number_theory/various_1999_some_pauls_favorite_problems/_index|Item 7.94]]
  (p. 14) attributes the questions to Erdős, Galvin and Hajnal.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1177.lean).
Li also reports a Lean formalization of his answers.

## Current assessment

By [[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_3|Li's spectrum theorem]],
the uncountable $\kappa$ with $F_G(\kappa)$ nonempty form either the
empty class or the class of all uncountable cardinals. The first case
holds exactly for the obligatory systems of
[[problems/set_theory/E0593/_index|Problem 593]]. After deletion of
isolated vertices they are linear (two distinct triples share at most
one vertex), each triple meets a bridge in the point-triple incidence
graph, and every simple cycle of that graph has length divisible by four.

Li constructs an avoiding system of each uncountable chromatic number
$\lambda$ whenever a test fails. A nonlinear $G$ is absent from his
[[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|linear system]]
of chromatic number $\lambda$. For a linear $G$, Li builds a triple
system from a graph on $\lambda$ vertices of chromatic number $\lambda$.
The construction preserves the chromatic number. If some triple of $G$
meets no bridge, even the complete graph works. Otherwise an incidence
cycle of length $2m$ for odd $m$ would force a graph cycle of length
$m$. An [[../library/set_theory/erdos_1966_chromatic_number_graphs_set_systems/theorem_7_4|Erdős–Hajnal graph]]
without such a cycle therefore suffices. At $\lambda=\aleph_1$ these
last two constructions use at most $2^{\aleph_0}$ vertices and the
first uses at most $2^{2^{\aleph_0}}$.

For the counterexample in
[[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_4|Li's Corollary 1.4]],
avoiding two triples sharing a pair forces linearity. The loose
$7$-cycle is obtained by adjoining a distinct new vertex to each edge of
a graph $7$-cycle. It fails the incidence cycle test, yet
[[../library/graph_coloring/reiher_2024_graphs_large_girth/linearly_obligatory_cycles|Hajnal and Komjáth's theorem]]
puts it in every linear triple system of uncountable chromatic number.

In [Va99], parts (a) and (b) ask about uncountable chromatic number
without fixing it at $\aleph_1$. Part (c) is the transfer assertion.
Applying it first gives an avoiding system at $\aleph_1$ in (a), so
the same size bound follows. The counterexample answers (b) because
the exclusion of a common host holds at every uncountable cardinal.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/graph_coloring/reiher_2024_graphs_large_girth/_index|reiher_2024_graphs_large_girth]]
- [[../library/graph_coloring/reiher_2024_graphs_large_girth/linearly_obligatory_cycles|reiher_2024_graphs_large_girth / linearly_obligatory_cycles]]
- [[../library/number_theory/various_1999_some_pauls_favorite_problems/_index|various_1999_some_pauls_favorite_problems]]
- [[../library/set_theory/erdos_1975_set_systems_having_large_chromatic_number/_index|erdos_1975_set_systems_having_large_chromatic_number]]
- [[../library/set_theory/erdos_1975_set_systems_having_large_chromatic_number/corollary_9_7|erdos_1975_set_systems_having_large_chromatic_number / corollary_9_7]]
- [[../library/set_theory/erdos_1975_set_systems_having_large_chromatic_number/problem_10|erdos_1975_set_systems_having_large_chromatic_number / problem_10]]
- [[../library/set_theory/erdos_1975_set_systems_having_large_chromatic_number/problem_9|erdos_1975_set_systems_having_large_chromatic_number / problem_9]]
- [[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/_index|li_2026_resolution_erdos_problems_593_1177_obligatory]]
- [[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_3|li_2026_resolution_erdos_problems_593_1177_obligatory / corollary_1_3]]
- [[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_4|li_2026_resolution_erdos_problems_593_1177_obligatory / corollary_1_4]]
- [[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|li_2026_resolution_erdos_problems_593_1177_obligatory / theorem_1_1]]
- [[../library/set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|li_2026_resolution_erdos_problems_593_1177_obligatory / theorem_1_2]]

<!-- END problem library links -->
