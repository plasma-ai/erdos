---
name: graph_coloring/koch_2026_edge_intersections_least_half_uniformity/theorem_1
title: Theorem 1 on half intersections
desc: |
  Koch claims $2|A\cap B|\ge r$ for two distinct edges, with no finiteness
  restriction on the family.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/koch_2026_edge_intersections_least_half_uniformity/_index|Koch]],
version 1.0, Theorem 1, p. 1, and `HalfIntersection.lean`, line 246,
`HalfIntersection.exists_half_intersection`.

**Statement.** Let $H$ be a family of sets of size $r\ge4$. Assume every
two members meet and every two-coloring of $\bigcup H$ leaves a member
monochromatic. Koch claims that some distinct $A,B\in H$ satisfy
$|A\cap B|\ge\lceil r/2\rceil$. The family may be infinite.

**Proof pointer.** In §2 Koch fixes an edge $E$ and chooses a smallest
finite set outside it supporting, for each $v\in E$, an edge meeting $E$
only at $v$. With $s$ the largest intersection size, counting incidences
gives $r\le2s+1$. At equality each outside vertex used would occur $s+1$
times, forcing $s+1$ to divide $2$.

**Read status.** Claims checked. The printed theorem and corresponding
Lean statement were compared, and the counting argument was read. No
formal proof was replayed.
