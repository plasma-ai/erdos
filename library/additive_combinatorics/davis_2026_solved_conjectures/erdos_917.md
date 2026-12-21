---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_917
title: Dense critical graphs from two selected grids
desc: |
  Davis claims an edge lower bound of $(k-5)n^2/(2(k-4))-O_k(n^{3/2})$
  for every fixed $k\ge7$, refuting the prediction at nine colors.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Cinna Davis,
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures]],
[Dense critical graphs from two selected grids](https://github.com/1337isnot1337/solved-conjectures/blob/2f6d08539cadee5d031d48443c5890e7971b3f40/results/erdos-917-critical-graphs/PROOF.md),
opening theorem, revision of 11 December 2026. The repository's `LICENSE`
gives MIT, read 20 December 2026.

**Statement.** Write $t=k-4$ for a fixed integer $k\ge7$. For all
sufficiently large $n$ Davis claims an $n$-vertex $k$-chromatic graph in
which every edge deletion lowers the chromatic number, with at least

$$
\frac{t-1}{2t}n^2-O_t(n^{3/2})
$$

edges. He also claims a sequence of orders going to infinity with every
proper subgraph $(k-1)$-colorable and the same limiting edge density
$(t-1)/(2t)$ relative to squared order. For
[[../wiki/problems/graph_coloring/E0917/_index|Problem 917]], $k=9$ gives
$2/5$ in place of the predicted $1/3$.

**Proof pointer.** The construction completely joins $t$ independent
grids. Two adjacent vertices select distinct grids. Odd cycles force a
cell in each selected grid to take the same color. A coloring after
deletion of any specified edge between grids shows that every such edge
survives in a minimal subgraph. Padding with isolated vertices gives the
edge-deletion version.

**Formalization.** In the
[Lean revision of 18 December](https://github.com/1337isnot1337/solved-conjectures/tree/d4d2f269779610cfb43d7b2c25455af6687fc8cc/lean/Conjectures),
`Erdos917Bounds.lean`, `lower_bound` takes the error constant $10t+5$,
and `nine_disproof` negates convergence to $1/3$.
`Erdos917Critical.lean` gives `critical_sequence`. The accompanying
verification note describes paths with incompatible endpoint colors in
the formal construction.

**Read status.** Claims checked. The theorem, grid construction, deletion
argument and Lean conclusions were read on 20 December 2026. No proof,
finite check or build was verified here.
