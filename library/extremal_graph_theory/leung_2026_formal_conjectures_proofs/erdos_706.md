---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_706
title: Leung's Erdos706.erdos_706
desc: |
  Mira Leung disproves a polynomial bound for the chromatic number
  of finite distance graphs in the Euclidean plane in terms of the
  number of forbidden distances.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T00:51:15Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures Proofs]],
[erdos-706](https://github.com/miraleung/formal-conjectures-proofs/tree/1c0bc1e398939d7f6bb512efbb0c844a60a33041/erdos-706),
`Solution.lean`, theorem `Erdos706.erdos_706`, in the version registered
on 9 December 2026 as
[PALOMAR-2026-12-09-000020 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000020&version=1).
The project's `formalization.yaml` names Leung, credits Gemini with
assistance and gives Apache-2.0 (read 20 December 2026).

**Statement.** For every natural $C$ and arbitrarily large integers $r$
there are a finite set of points in the Euclidean plane and $r$ distinct
positive reals such that joining exactly the distinct pairs at those
distances gives a graph of chromatic number greater than $r^C$.

**Proof pointer.** The proof applies `not_erdos_706_of_haar_rigidity` to
`wild_haar_rigidity` in namespace `Erdos706.Ws38`. The project credits
[Howe, Huffman, Kohlmeyer and Kruer](https://hexagonmath.org/2611.00779v1)
and describes a spectral argument with the distances $160000^i$ for
$0\le i<r$.

**Read status.** Proof verified for `Erdos706.erdos_706` by
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_2|kernel replay]]
and a
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_706/report|statement review]]
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_706/grade|graded independently]]
on 2026-12-22. The final application of the rigidity result was also
read. The reviewed theorem specifies no distances or exponential rate.

**Bears on.** This answers the polynomial question in
[[../wiki/problems/graph_coloring/E0706/_index|Problem 706]] in full.
It gives only a lower bound along a sequence for the broader request
to estimate $L(r)$.
