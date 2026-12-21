---
name: graph_coloring/zagaynov_2026_erdos_917_variants_three_dvd/not_three_dvd
title: The eighteen-color counterexample
desc: |
  The submission claims examples exceeding $1.001(5/12)n^2$ edges at
  arbitrarily large orders for chromatic number eighteen.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/zagaynov_2026_erdos_917_variants_three_dvd/_index|Zagaynov]],
[Lean file](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/Erdos917.erdos_917.variants.three_dvd.lean),
`OMA.not_three_dvd` and `OMA.disproof`.

**Statement.** Let $g_k(n)$ be the maximum number of edges among $n$-vertex
graphs of chromatic number $k$ critical under both vertex and edge deletion.
The file claims the negation of

$$
\forall k\ge6,\quad 3\mid k\implies
g_k(n)\sim\tfrac12(1-1/\lfloor k/3\rfloor)n^2.
$$

Its proof targets $k=18$, claiming graphs with more than $5005n^2/12000$
edges at arbitrarily large orders. This exceeds $5n^2/12$, so the same
examples would refute the formula for the edge-deletion convention.

**Proof pointer.** The file's `critical_edge` singles out indispensable
edges between modules. The proof uses `extract` to retain them in a
critical subgraph, then `numeric` to contradict the relative error bound
$1/1000$ on a tail.

**Read status.** Claims checked. The header, formal target and final
deduction were read. The supporting lemmas were not verified.
