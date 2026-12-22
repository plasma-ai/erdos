---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_573
title: "Erdos573.erdos_573: the triangle and four-cycle asymptotic"
desc: |
  Leung's Lean formalization of the construction of Howe, Huffman, Kohlmeyer
  and Kruer proves that the proposed asymptotic fails for graphs of girth at
  least five.
created: 2026-12-20T02:39:18Z
updated: 2026-12-21T22:27:08Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures proofs]],
[`erdos-573`](https://github.com/miraleung/formal-conjectures-proofs/tree/1c0bc1e398939d7f6bb512efbb0c844a60a33041/erdos-573),
`Solution.lean`, `Erdos573.erdos_573`. This is the version registered on
8 December 2026 in
[Palomar, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000010&version=1).
The header and `formalization.yaml` give Apache-2.0 (read 20 December 2026).
The latter credits Gemini with assistance.

**Statement.** Let $m(n)$ be the largest number of edges of a simple graph
on $n$ vertices without a triangle or a four-cycle as a subgraph. The Lean
theorem states unconditionally that $m(n)\not\sim(n/2)^{3/2}$.

**Proof pointer.** `Solution.lean` applies `Erdos573Clean.erdos_573_disproof`
of `Erdos573/Asymptotics.lean` to the maximum defined by
`cycleExtremalNumber`. Leung adapts
[[extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/theorem_1_1|the construction of Howe, Huffman, Kohlmeyer and Kruer]]
over fields of size $659^{h+1}$. The comparison for $h\ge1$ uses a fixed
factor $100001/100000$ above the proposed leading term.

**Read status.** Proof verified for `Erdos573.erdos_573` by
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt|kernel replay]]
and an independently
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_573/grade|graded statement review]]
on 2026-12-21. The final reduction, README and closing numerical
comparison were also read. The reviewed theorem gives no particular
sequence of orders or numerical lower bound on the ratio.

## Bears on

- [[../wiki/problems/extremal_graph_theory/E0573/_index|Problem 573]] asks
  whether the ratio tends to one. Leung formalizes the negative answer.
