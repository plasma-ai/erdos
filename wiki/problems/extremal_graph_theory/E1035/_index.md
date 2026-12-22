---
name: problems/extremal_graph_theory/E1035
title: Problem 1035
desc: |
  Asks whether there is a constant $c>0$ such that every graph on $2^n$ vertices
  with minimum degree greater than $(1-c)2^n$ contains the $n$-dimensional
  hypercube $Q_n$.
tags:
- Graph theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:46:47Z
---

# Problem 1035

[[problems/extremal_graph_theory/_index|..]]

[[problems/extremal_graph_theory/E1035/claims/_index|claims/]]: The 2 claim pages of Problem 1035, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** Is there a constant $c>0$ such that every graph on $2^n$ vertices
with minimum degree $>(1-c)2^n$ contains the $n$-dimensional hypercube $Q_n$?

**Status.** Yes.
[[problems/extremal_graph_theory/E1035/claims/2026_12_12_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
proved that $c=1/(2\cdot10^{250})$ works in every dimension for
simple undirected graphs. The copy is spanning and the host may
have extra edges.

**Source.** [erdosproblems.com/1035](https://www.erdosproblems.com/1035),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1035,
https://www.erdosproblems.com/1035.

**References.**

- [Er93] Erdős, Paul, Some of my favorite solved and unsolved problems in
  graph theory. Quaestiones Math. 16 (1993), 333--350. Chapter V, problem
  10, printed pp. 345--346: "Is it true that there is a fixed $\epsilon>0$
  so that every graph of $2^n$
  vertices every vertex of which has degree $>(1-\epsilon)2^n$ contains the
  $n$-dimensional cube $C^{(n)}$", the problem's question (the survey's
  $C^{(n)}$ is $Q_n$), followed by two fallback problems should it fail: I,
  the smallest $m>2^n$ for which minimum degree $>(1-\epsilon)2^n$ (or
  $(1-\epsilon)m$) on $m$ vertices forces $C^{(n)}$; II, the $u_n$ for which
  minimum degree $>2^n-u_n$ on $2^n$ vertices forces the cube (printed
  "$C^{(m)}$" on p. 346). Stated without proof or reference. Library home:
  [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]].

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1035.lean).
Howe, Huffman, Kohlmeyer and Kruer supply a
[Lean development](https://github.com/Ghuffy1/erdos-1035)
with an adapted statement and cube definition.

## Current assessment

The [[research/graph_ramsey_interfaces/finite_reduction_obstructions|parameter comparison]]
explains why embedding each fixed cube $Q_d$ in sufficiently large hosts
does not imply a spanning $Q_n$ in a host of order $2^n$. The dimension
now grows with the host, and a threshold depending on $d$ may exceed
$2^d$. This observation by Plasma AI concerns the scope of that argument.

[[../library/extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1|Theorem 1 of Howe, Huffman, Kohlmeyer and Kruer]]
uses a single constant for hosts of exactly the cube's order.
Through dimension $10^{130}$, the authors minimize the number of
cube edges sent to nonedges by a bijection. Any such edge would
allow a swap reducing that number. Above that dimension the two
parity classes of the cube can occupy any prescribed equal partition
of the host.

Deleting one bit identifies each parity class with the binary words
of length $n-1$. Two vertices of opposite parity are adjacent in
the cube exactly when their shorter words agree or differ in one bit. In
[[../library/extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2|Theorem 2]]
the authors place one side by a permutation. They arrange that
the common neighborhoods required for the other side satisfy
Hall's condition, giving distinct images for all remaining vertices.

[[problems/extremal_graph_theory/E1035/claims/2026_12_12_davis|Cinna Davis's project]]
claims the same qualitative result by a separate argument using
a weighted permutation. The affirmative answer removes the premise
of the two fallback questions in [Er93]. No optimal value of $c$
is asserted.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/davis_2026_solved_conjectures/_index|davis_2026_solved_conjectures]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1035|davis_2026_solved_conjectures / erdos_1035]]
- [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]]
- [[../library/extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/_index|howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree]]
- [[../library/extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1|howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree / theorem_1]]
- [[../library/extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2|howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree / theorem_2]]

<!-- END problem library links -->
