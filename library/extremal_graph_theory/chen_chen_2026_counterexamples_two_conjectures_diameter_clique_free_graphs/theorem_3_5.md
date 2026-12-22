---
name: extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_3_5
title: "Theorem 3.5. Diameter counterexamples for odd numbers of colors"
desc: |
  For odd $k\ge7$ and $\delta\ge5k^4$, connected $k$-colorable
  graphs of minimum degree $\delta$ have unbounded excess over
  $(3-2/k)n/\delta$.
created: 2026-12-22T05:31:33Z
updated: 2026-12-22T05:31:33Z
---

***

## Statement

Fix an odd integer $k\ge7$ and an integer $\delta\ge5k^4$. Put

$$
\begin{aligned}
U&=\left\lceil\frac{\delta}{3(k-1)}\right\rceil,\qquad
R=\left\lceil\frac{\delta}{k-1}\right\rceil,\\
V&=\left\lceil\frac{(3k-5)\delta}{3(k-1)(k-3)}\right\rceil,\\
w&=6U+(k-3)V+k(k-3)R+k-2.
\end{aligned}
$$

For every integer $\mu\ge2$ there exists a connected $k$-colorable,
hence $K_{k+1}$-free, graph of minimum degree exactly $\delta$,
order $n=\mu w$ and diameter $D=\mu(3k-5)-2$. At fixed $k,\delta$
the excess $D-(3-2/k)n/\delta$ tends to infinity with $\mu$.

**Source.** [[extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/_index|Chen and Chen, v1]],
Theorem 3.5 on pp. 9–10, with $w$ defined on p. 9.

**Read status.** Proof verified in the
[[../wiki/problems/extremal_graph_theory/E0612/claims/evidence/verify/whole_claim/review|whole-claim review]]
and [[../wiki/problems/extremal_graph_theory/E0612/claims/evidence/verify/whole_claim/grade|independent grade]],
including the extra vertex and all three ceilings.

## Proof sketch

Put $Q=3k-5$. The authors build $\mu$ periods of $Q-1$ layers,
with one junction between each successive pair of periods.
The resulting blow-up has $\mu w-1$ vertices in $\mu Q-1$ layers.
Its minimum degree is at least $\delta$, and a greedy coloring
uses at most $k$ colors. The two end layers realize diameter
$\beta=\mu Q-2$.

Choose a vertex $x$ in the middle layer. Add one vertex $y$ with
exactly $\delta$ neighbors chosen among those of $x$. Give $y$ the
color of $x$. Replacing $y$ by $x$ in a walk preserves adjacency,
so no old distance decreases. Every old vertex is within
$\beta/2$ of $x$, and $y$ is at distance two from $x$. Thus the
diameter is unchanged and the minimum degree is exactly $\delta$.

Write $f=k-1-2/(3(k-1))$. The three ceilings give
$0<w-\delta f<k^2-k+1$. Consequently

$$
Q-\left(3-\frac2k\right)\frac w\delta
>\frac{2}{3k(k-1)}-\frac3{5k^2}>0.
$$

This is the increase in the excess per period.

## Dependencies

The layered graph definitions on pp. 2–3 and Lemmas 3.1–3.4 on
pp. 8–9. The diameter argument in Lemma 3.4 uses the same distance
calculation as [[extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_2_7|Theorem 2.7]].

## Bears on

- [[../wiki/problems/extremal_graph_theory/E0612/_index|Problem 612]].
  This is the odd case of the amended conjecture. Only the even
  construction is used to refute part (ii) of the original problem.
