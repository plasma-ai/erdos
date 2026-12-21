---
name: extremal_graph_theory/white_2026_butterfly_constant_triangle_degree_sums/theorem_1_1
title: Theorem 1.1, the butterfly constant for triangle degree sums
desc: |
  White claims a lower bound proportional to the number of edges per
  vertex and an upper example within five of the leading term for every
  order at least 100.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/white_2026_butterfly_constant_triangle_degree_sums/_index|White]],
Theorem 1.1 (Main Theorem), p. 2.

**Statement.** Let $y_0$ be the least real zero of

$$
384Y^7+1744Y^6-832Y^5-86712Y^4+379016Y^3-697963Y^2+617212Y-215708.
$$

Write $M(G)$ for the maximum, over triangles of $G$, of the sum of the
degrees in $G$ of their three vertices. For every integer $n\ge3$ and
every simple $n$-vertex graph $G$ with $e(G)>n^2/4$, White claims

$$
M(G)\ge\frac{4e(G)}n y_0>y_0n.
$$

For each $n\ge100$ he claims a simple $n$-vertex graph with exactly
$\lfloor n^2/4\rfloor+1$ edges and $M(G)<y_0n+5$. Thus the minimum $h(n)$
over the graphs in the first assertion is $y_0n+O(1)$ and
$h(n)/n\to y_0$.

**Proof pointer.** Sections 1.1–1.2 treat the polynomial and rounding.
Sections 1.3 and 2 describe the reduction to finite step graphons and
exclusions of dense maximizers by inequalities and finite certificates.
The
[Lean entry file](https://github.com/stephenwhite-research/math/blob/cd890f1207c62dbd4ef1860ad7663d723419362a/lean/erdos-1033/Erdos1033Proof.lean)
states the upper bound in `erdos_1033_full_conjecture` and the scaled lower
bound separately in `erdos_1033_scaled_lower_bound`. It specifies the root
by local uniqueness in $(1.463877226961,1.463877226962)$.

**Read status.** Claims checked against p. 2 and the entry declarations.
The definitions of the development's number system and graphs, the proof
modules and the finite certificates have not been audited here.

**Bears on.** Both the estimate and the proposed lower bound in
[[../wiki/problems/extremal_graph_theory/E1033/_index|Problem 1033]],
since $y_0<2(\sqrt3-1)$.
