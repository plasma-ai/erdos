---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_566
title: The Palomar port of Erdos566.erdos_566
desc: |
  Howe, Huffman, Kohlmeyer and Kruer's disproof, ported by Mira Leung,
  gives a graph satisfying the local edge bound that is not Ramsey
  size linear.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T00:51:15Z
---

***

**Source.** Will Howe, Grant Huffman, Jensen Kohlmeyer, Liam Kruer and
Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures Proofs]],
[erdos-566](https://github.com/miraleung/formal-conjectures-proofs/tree/8408bf583121c0af9081233c56d573ab5d8e6ca0/erdos-566),
`Solution.lean`, theorem `Erdos566.erdos_566`. Palomar registered
[PALOMAR-2026-12-08-000004 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000004&version=1)
on 8 December 2026. The record lists Apache-2.0 for the port.

**Statement.** There is a finite simple graph $G$ in which every set
of $k\ge2$ vertices spans at most $2k-3$ edges, yet no real $c>0$ bounds
$R(G,H)$ by $c\,e(H)$ for every finite simple graph $H$ without isolated
vertices.

**Proof pointer.** The port rewrites its target as the negation of
`Erdos566.OriginalStatement` and applies `original_statement_false`,
the theorem of the original development accompanying
[[ramsey_theory/howe_et_al_2026_locally_sparse_graph_superlinear_ramsey_growth/theorem_1_1|Howe, Huffman, Kohlmeyer and Kruer's Theorem 1.1]].

**Read status.** Proof verified for `Erdos566.erdos_566` by
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_2|kernel replay]]
and a
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_566/report|statement review]]
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_566/grade|graded independently]]
on 2026-12-22. The challenge and the final application in `Solution.lean`
were also read. The reviewed theorem specifies neither bipartiteness
nor $2$-degeneracy of $G$, and gives no clique sequence or growth rate.

**Bears on.** The target negates the modified statement of
[[../wiki/problems/ramsey_theory/E0566/_index|Problem 566]].
