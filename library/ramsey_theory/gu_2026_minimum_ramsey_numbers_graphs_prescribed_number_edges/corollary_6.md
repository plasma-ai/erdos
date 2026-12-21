---
name: ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/corollary_6
title: Corollary 6 on the two edge thresholds
desc: |
  Gu claims $f(n)=\Theta(n^{3/2}\sqrt{\log n})$ and $F(n)=\Theta(n)$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/_index|Gu]],
Hexagon v1, Corollary 6, p. 10.

**Statement.** Call a connected $n$-vertex graph $G$ good if
$R(K_3,G)=2n-1$. Gu claims that the largest edge count of such a graph
has order $n^{3/2}\sqrt{\log n}$, whereas the largest edge threshold up
to which every connected $n$-vertex graph is good has order $n$.

**Proof pointer.** With $m=e(G)$ one has $n-1\le m<n^2$.
[[ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/theorem_1|Theorem 1]]
would therefore imply $m=O(n^{3/2}\sqrt{\log n})$ for a good graph.
Gu cites Burr, Erdős, Faudree, Rousseau and Schelp for the lower bounds
and Brandt for the linear upper bound. Page 10 also cites
[[ramsey_theory/nikiforov_rousseau_2009_ramsey_goodness_beyond/theorem_5_1|Nikiforov and Rousseau's obstruction]]
for that upper bound.

**Read status.** Claims checked. The corollary and deduction on p. 10
were read. The inputs were not independently verified here.

**Bears on.** These are both estimates of
[[../wiki/problems/ramsey_theory/E1182/_index|Problem 1182]]
to within constant factors.
