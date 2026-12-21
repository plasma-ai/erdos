---
name: ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_i
title: Erdos1182.erdos_1182.parts.i
desc: |
  Liesegang claims $f(n)=\Theta(n^{3/2}\sqrt{\log n})$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/_index|Liesegang]],
`Solution.lean`, `erdos_1182.parts.i`. Definitions are in
`Erdos1182/Defs.lean`.

**Statement.** Let $f(n)$ be the maximum number of edges in a
connected simple $n$-vertex graph $G$ satisfying $R(K_3,G)=2n-1$.
The claimed order of $f(n)$ is $n^{3/2}\sqrt{\log n}$, up to positive
constant factors for all sufficiently large $n$.

**Proof pointer.** In `Erdos1182/Final.lean` the upper argument reduces
to `blockerStatement`. For a dense subgraph with controlled maximum degree,
a triangle-free graph meets the image of an edge under every injection.
The README describes the concentration estimates for the triangle-free
process and a lower construction joining a vertex to disjoint cliques
and isolated vertices.

**Read status.** Claims checked. The theorem and definitions were read,
with the final steps. The proof was not rebuilt or replayed.

**Bears on.** Part (i) concerns the existential threshold of
[[../wiki/problems/ramsey_theory/E1182/_index|Problem 1182]].
