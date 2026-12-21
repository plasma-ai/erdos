---
name: extremal_graph_theory/wang_2026_cycles_many_chords_inverse_ackermann_bound/theorem_1_1
title: Theorem 1.1
desc: |
  Wang claims $f(n)=\Theta(n\mathcal A(n)/\log\mathcal A(n))$ for
  the maximum edge count when every cycle has fewer chords than vertices.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/wang_2026_cycles_many_chords_inverse_ackermann_bound/_index|Wang]],
arXiv:2612.28629v1, Theorem 1.1 and the definition following it on p. 2.

**Statement.** Let $f(n)$ be the largest number of edges of an $n$-vertex
graph in which every cycle has fewer chords than vertices. For integers
$k\ge1$ and $i\ge0$ put $F_0(k)=2^{k^2}$ and $F_{i+1}(k)=F_i^{\circ k}(k)$,
where the superscript denotes $k$ iterations. Set

$$
\mathcal A(n)=\max\bigl(\{1\}\cup\{k\in\mathbb N:k\ge2,\ F_k(k)\le n\}\bigr).
$$

Wang claims there are absolute constants $0<c<C$ such that for all
sufficiently large $n$,

$$
c\,n\frac{\mathcal A(n)}{\log\mathcal A(n)}
\le f(n)\le C\,n\frac{\mathcal A(n)}{\log\mathcal A(n)}.
$$

**Proof pointer.** In Section 5.1, put $p=\mathcal A(n)$. The construction
of Proposition 5.1 gives $\lfloor n/2\rfloor$ vertices of degree
$\lfloor c' p/\log p\rfloor$ on one side of a bipartite graph for a small
constant $c'>0$. Local sparsity controls short cycles. Removing one edge
from a longer cycle allows a bound for a covering path to control its
chords. Isolated vertices bring the order to $n$. Sections 2–4 seek the
opposite bound by marking disjoint cycles with outside neighbors and
using repeated marks to join cycles. The degree estimates in Section 3.1
invoke Christoph et al. [8] and Janzer and Sudakov [20].

**Read status.** Claims checked against pp. 1–2. The overview, parts of
the upper bound and the lower bound deduction were read for structure.
The cycle-joining argument and recursive estimates were not verified.

**Bears on.** Since $\mathcal A(n)$ grows without bound, the lower
estimate alone would answer
[[../wiki/problems/extremal_graph_theory/E0642/_index|Problem 642]]
in the negative.
