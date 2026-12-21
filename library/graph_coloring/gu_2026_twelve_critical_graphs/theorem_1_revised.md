---
name: graph_coloring/gu_2026_twelve_critical_graphs/theorem_1_revised
title: Theorem 1 in the revised manuscript on dense critical graphs
desc: |
  Gu claims critical graph sequences with limiting density $(k-4)/(2(k-2))$
  for even $k\ge8$ and $(k-5)/(2(k-3))$ for odd $k\ge9$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/gu_2026_twelve_critical_graphs/_index|Gu]], Theorem 1,
p. 1 in both the [revised Zenodo v7](https://doi.org/10.5281/zenodo.22569201)
and [Hexagon v1](https://hexagonmath.org/pdf/2612.00037v1).
The Zenodo archive gives `dense_critical_graphs` in
`Erdos917/General/Main.lean`.

**Statement.** For each integer $k\ge8$, Gu claims a sequence of finite
simple graphs $G_s$ of chromatic number $k$ whose proper subgraphs are all
$(k-1)$-colorable. Their orders tend to infinity and

$$
\lim_{s\to\infty}\frac{e(G_s)}{|V(G_s)|^2}=c_k=
\begin{cases}
(k-4)/(2(k-2)) & k\text{ even},\\
(k-5)/(2(k-3)) & k\text{ odd}.
\end{cases}
$$

**Proof pointer.** Hexagon §4 takes $k=2t+2$, a $K_t$-saturated graph
on $v$ vertices of maximum degree $O_t(\sqrt v)$ and an odd parameter
asymptotic to $v^{1/4}$. In Proposition 4 the missing edges between the
$t$ large parts have vanishing relative density. Joining a vertex gives
the odd case.

**Read status.** Claims checked. The two statements, the Lean declaration
and the limiting count in §4 were read on 20 December 2026. The criticality
argument and formal proof were not verified.
