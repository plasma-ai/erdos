---
name: graph_coloring/gupta_2026_erdos_problem_836_intersecting_hypergraphs/r_le_two_mul_of_inter_le
title: Gupta's bound on the uniformity
desc: |
  For an intersection cap $t\ge2$, Gupta claims that a finite intersecting
  $r$-uniform hypergraph without a proper two-coloring has $r\le2t$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/gupta_2026_erdos_problem_836_intersecting_hypergraphs/_index|Gupta]],
`Solution.lean`, `Erdos836.erdos_836.variants.r_le_two_mul_of_inter_le`,
with the argument in `Erdos836/Proof.lean`, theorem at line 323.

**Statement.** Let $r,t$ be natural numbers with $t\ge2$. Let $H$ be a
finite family of $r$-element sets, intersecting and without a proper
two-coloring. If $|A\cap B|\le t$ whenever $A,B\in H$ are distinct,
Gupta claims $r\le2t$.

**Proof pointer.** The proof passes to a critical subfamily and uses
Price's minimal blue class argument. In `le_two_mul_of_counts`, if
$r>2t$, the incidence bounds force $r=2t+1$ and all the multiplicities
in the sum $r(r-1)$ to equal $t+1$. Hence $t+1$ divides $(2t+1)2t$,
which is congruent to $2$ modulo $t+1$.

**Read status.** Claims checked. The theorem and the reduction to the
incidence count were read, without checking the proof.
