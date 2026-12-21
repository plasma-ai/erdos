---
name: problems/extremal_graph_theory/E1035
title: Problem 1035
desc: |
  Asks whether there is a constant $c>0$ such that every graph on $2^n$ vertices
  with minimum degree greater than $(1-c)2^n$ contains the $n$-dimensional
  hypercube $Q_n$.
tags:
- Graph theory
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:39:15Z
---

# Problem 1035

[[problems/extremal_graph_theory/_index|..]]

[[problems/extremal_graph_theory/E1035/claims/_index|claims/]]: The 2 claim pages of Problem 1035, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** Is there a constant $c>0$ such that every graph on $2^n$ vertices
with minimum degree $>(1-c)2^n$ contains the $n$-dimensional hypercube $Q_n$?

**Status.** Cinna Davis and, separately, Will Howe, Grant Huffman, Jensen
Kohlmeyer and Liam Kruer claim an affirmative answer. The latter give
$c=1/(2\cdot10^{250})$.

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

The
[[problems/extremal_graph_theory/E1035/claims/2026_12_12_davis|Davis manuscript]]
and the
[[problems/extremal_graph_theory/E1035/claims/2026_12_12_howe_huffman_kohlmeyer_kruer|paper of Howe, Huffman, Kohlmeyer and Kruer]]
both claim a constant for hosts of exactly the cube's order. Both seek a
permutation placing one parity class so that Hall's theorem places the
other. Davis uses weights on pairs of possible images. The second paper
fixes a family of tests before choosing the permutation. Either conclusion
would remove the premise of the two fallback questions in [Er93].

The comparison covers both December manuscripts and the Lean statement
of Howe and coauthors. Neither proof has been independently checked here.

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
