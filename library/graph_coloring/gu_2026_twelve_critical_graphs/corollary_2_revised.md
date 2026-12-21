---
name: graph_coloring/gu_2026_twelve_critical_graphs/corollary_2_revised
title: Corollary 2 in the revised manuscript on dense critical graphs
desc: |
  Gu claims larger coefficients than Toft's for $k\ge8$ except nine,
  refuting the proposed asymptotic for multiples of three from twelve on.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/gu_2026_twelve_critical_graphs/_index|Gu]], Corollary 2,
p. 2 in the revised Zenodo v7 and Hexagon v1. The revised Zenodo archive
gives `corollary_two` in `Erdos917/General/Comparisons.lean`.

**Statement.** Let $g_k(n)$ maximize the edge count among graphs on $n$
vertices of chromatic number $k$ with every proper subgraph
$(k-1)$-colorable. With $c_k$ as in
[[graph_coloring/gu_2026_twelve_critical_graphs/theorem_1_revised|Theorem 1]],
Gu claims for $k\ge8$, $k\ne9$, that

$$
\limsup_{n\to\infty}g_k(n)/n^2\ge c_k>
\tfrac12-\frac{3}{2k-\delta_k},
\qquad (\delta_{3m},\delta_{3m+1},\delta_{3m+2})=(0,8/7,44/23).
$$

For $3\mid k$ and $k\ge12$ the right side is exactly the coefficient
proposed in [[../wiki/problems/graph_coloring/E0917/_index|Problem 917]].
The same contradiction applies to the edge-critical maximum $f_k\ge g_k$.

**Proof pointer.** Compare the maximum with the edge count along the
sequence of Theorem 1. The strict inequality reduces to $k>6-\delta_k$
for even $k$ and $k>9-\delta_k$ for odd $k$.

**Read status.** Claims checked. The statements, definitions, coefficient
comparison and Lean declaration were read on 20 December 2026. The proof
of Theorem 1 was not verified.
