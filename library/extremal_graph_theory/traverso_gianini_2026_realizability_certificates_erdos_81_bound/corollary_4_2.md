---
name: extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2
title: Corollary 4.2 of Note I and Theorem A of Paper IV
desc: |
  Traverso Gianini proves that $\lfloor n(n+1)/6\rfloor+b$ cliques of
  order at most four suffice for every chordal graph on $n$ vertices,
  with $b$ absolute.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:39:11Z
---

***

**Source.**
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/_index|Traverso Gianini]],
Note I, v1.0, Corollary 4.2 (p. 5), equation (4.5), and Paper IV,
Theorem A, `ErdosPaperIV.theorem_A` in `PaperIVChallenge.lean`,
lines 437--439.

**Statement.** There is an integer $b\ge0$ such that for every chordal
graph $G$ on $n$ vertices, writing $c_4$ for the minimum number of
cliques in an edge partition with all pieces of order at most four,

$$
\operatorname{cp}(G)\le c_4(G)\le\lfloor n(n+1)/6\rfloor+b
\le n^2/6+n/6+b.
$$

**Proof pointer.** Note I uses $b=N^2$ for the threshold in
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1|Theorem 4.1]].
Below that threshold each edge can be taken separately.
`ErdosSeriesNotes.note_I_erdos81_all_orders` in `ErdosNotesSolution.lean`,
lines 484--490, takes the partition and its bound from
`Erdos81Note.erdos81_all_orders`.

The proof in `PaperIVSolution.lean`, lines 573--579, applies
`PaperIV.Erdos81AllOrders.erdos81_all_orders_additive`. The same $b$
works for every chordal graph. The resulting partition witnesses the
upper bound on $c_4(G)$, and allowing larger pieces can only decrease
the minimum.

**Read status.** Proof verified for the displayed inequalities through
Paper IV. The
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/verify/replay_receipt|kernel replay]]
and
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 cover Theorem A. For Note I the deduction and Lean
statement were read on 2026-12-20. Its separate proof was not replayed.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]]. For
  $n\ge1$ the right side is at most $n^2/6+(b+1/6)n$. At $n=0$ use
  the empty partition.
