---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_911
title: Leung's Erdos911.erdos_911
desc: |
  Mira Leung's Lean proof gives a uniform superlinear lower bound in
  the density for the size Ramsey number divided by the edge count.
created: 2026-12-20T02:39:18Z
updated: 2026-12-21T22:27:08Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures Proofs]],
[erdos-911](https://github.com/miraleung/formal-conjectures-proofs/tree/1c0bc1e398939d7f6bb512efbb0c844a60a33041/erdos-911),
`Solution.lean`, theorem `Erdos911.erdos_911`. Palomar registered
[PALOMAR-2026-12-09-000058 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000058&version=1)
on 9 December 2026. The project’s `formalization.yaml` lists Apache-2.0
and credits Gemini with assistance.

**Statement.** There is a real function $f$ with $f(x)/x\to+\infty$
as $x\to+\infty$ and a real $C_0$ such that for every $C\ge C_0$ and
every finite simple graph $G$ of order $n>0$ with $e(G)\ge Cn$, one has
$f(C)e(G)<\hat R(G)$. The size Ramsey number counts edges of a host
forcing a monochromatic copy of $G$ in every two-coloring.

**Proof pointer.** The proof applies `Erdos911Ws44.erdos_911_assembled`
to the polynomial degree and local sparsity reductions, a diversity
estimate and the bounds for narrow degrees and incidence graphs.
The project identifies the source as
[[ramsey_theory/howe_et_al_2026_size_ramsey_numbers_high_average_degree/theorem_1_1|Howe, Huffman, Kohlmeyer and Kruer's Theorem 1.1]].

**Read status.** Proof verified for `Erdos911.erdos_911` by
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt|kernel replay]]
and an independently
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_911/grade|graded statement review]]
on 2026-12-21. The challenge and the final application in `Solution.lean`
were also read. The theorem gives no specified growth rate beyond
superlinear growth.

**Bears on.** The target affirms the statement of
[[../wiki/problems/ramsey_theory/E0911/_index|Problem 911]].
