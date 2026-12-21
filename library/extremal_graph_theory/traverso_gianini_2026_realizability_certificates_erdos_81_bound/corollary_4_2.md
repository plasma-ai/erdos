---
name: extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2
title: Corollary 4.2 of Note I
desc: |
  Traverso Gianini claims a bound of $\lfloor n(n+1)/6\rfloor+b$ on the
  number of pieces of order at most four for every chordal graph.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/_index|Traverso Gianini]],
Note I, v1.0, Corollary 4.2 (p. 5), equation (4.5).

**Statement.** There is an integer $b\ge0$ such that for every chordal
graph $G$ on $n$ vertices, writing $c_4$ for the minimum number of
cliques in an edge partition with all pieces of order at most four,

$$
\operatorname{cp}(G)\le c_4(G)\le\lfloor n(n+1)/6\rfloor+b
\le n^2/6+n/6+b.
$$

**Proof pointer.** The proof uses $b=N^2$ for the threshold in
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1|Theorem 4.1]].
Below that threshold each edge can be taken separately.
`ErdosSeriesNotes.note_I_erdos81_all_orders` in `ErdosNotesSolution.lean`,
lines 484--490, takes the partition and its bound from
`Erdos81Note.erdos81_all_orders`.

**Read status.** Claims checked against the print and Lean statement on
2026-12-20. The deduction was read. The imported proof was not replayed.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]]. For
  $n\ge1$ the right side is at most $n^2/6+(b+1/6)n$.
