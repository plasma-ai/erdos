---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_706
title: Leung's Erdos706.erdos_706
desc: |
  Mira Leung's Lean development states that no fixed power of the number of
  forbidden distances bounds the chromatic number for all large counts.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures Proofs]],
[erdos-706](https://github.com/miraleung/formal-conjectures-proofs/tree/1c0bc1e398939d7f6bb512efbb0c844a60a33041/erdos-706),
`Solution.lean`, theorem `Erdos706.erdos_706`, in the version registered
on 9 December 2026 as
[PALOMAR-2026-12-09-000020 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000020&version=1).
The project's `formalization.yaml` names Leung and gives Apache-2.0
(read 20 December 2026).

**Statement.** For every natural $C$ and arbitrarily large integers $r$
there are a finite set of points in the Euclidean plane and $r$ distinct
positive reals such that joining exactly the distinct pairs at those
distances gives a graph of chromatic number greater than $r^C$.

**Proof pointer.** The proof applies `not_erdos_706_of_haar_rigidity` to
`wild_haar_rigidity` in namespace `Erdos706.Ws38`. The project credits
Howe, Huffman, Kohlmeyer and Kruer and describes a spectral argument with
the distances $160000^i$ for $0\le i<r$.

**Read status.** Claims checked. The challenge, final theorem and its
application of the rigidity result were read on 20 December 2026. The
component proofs were not verified and the development was not built.

**Bears on.**
[[../wiki/problems/graph_coloring/E0706/_index|Problem 706]] asks whether
such a power bound exists.
