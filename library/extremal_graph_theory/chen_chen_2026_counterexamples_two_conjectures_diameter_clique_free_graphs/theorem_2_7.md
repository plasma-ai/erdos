---
name: extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_2_7
title: "Theorem 2.7. Diameter counterexamples for even numbers of colors"
desc: |
  For $r\ge4$ and large fixed $\delta$, connected $2r$-colorable
  graphs of minimum degree $\delta$ have unbounded excess over
  $(3r-1)n/(r\delta)$.
created: 2026-12-22T05:31:33Z
updated: 2026-12-22T05:31:33Z
---

***

## Statement

Fix integers $r\ge4$ and $\delta\ge6(6r-5)(2r-1)(3r-1)$. Write
$t=2r-1$, $m=3r-1$, $P=6r-5$ and $\lambda=\lceil\delta/m\rceil$.
For each integer $p\ge1$ there is a connected $2r$-colorable graph
with minimum degree exactly $\delta$, order $n$ and diameter $D$
given by

$$
n=p(t\delta-\lambda-1)+4r\delta+1,\qquad D=pP+4.
$$

In particular the graph is $K_{2r+1}$-free, and $D-mn/(r\delta)$
tends to infinity as $p\to\infty$ for every such fixed $r,\delta$.

**Source.** [[extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/_index|Chen and Chen, v1]],
Theorem 2.7, pp. 6–7. In §2 the paper uses $d$ for $m$ and
$\tau$ for $t$. The minimum degree is $\delta$.

**Read status.** Proof verified in the
[[../wiki/problems/extremal_graph_theory/E0612/claims/evidence/verify/whole_claim/review|whole-claim review]]
and [[../wiki/problems/extremal_graph_theory/E0612/claims/evidence/verify/whole_claim/grade|independent grade]],
including the rounding, both end layers and the count of junctions.

## Proof sketch

Use $p$ periods of $P$ layers between two initial and three final
layers. Each layer in the base graph is a clique, and the only
edges across layers join consecutive layers completely. Give each
base vertex an independent set of size equal to its weight. Adjacent
layers together have at most $2r$ base vertices, so a greedy coloring
of the base graph gives the required coloring of the blow-up.

Every vertex has degree equal to the total weight of its own layer
and the adjacent layers, less the size of its own independent set.
The bounds on the rounded weights in Lemmas 2.1–2.5 keep this degree
at least $\delta$, with equality in layer 6. Distances between
layers are the differences of their indices. Within a layer the
distance is at most two. Thus the diameter is $pP+4$.

In Lemma 2.6 the paired layer totals telescope. The $t-1$ unit
weights per period and the special layer of weight
$\delta-\lambda-t$ give total weight
$(t-1)(1+\delta)+\delta-\lambda-t=t\delta-\lambda-1$ per period.
The final junction occurs just once, among the five other layers.
This count matters. Since $mt-rP=1$,

$$
D-\frac{mn}{r\delta}
=p\frac{m(\lambda+1)-\delta}{r\delta}
 +4-\frac{m(4r\delta+1)}{r\delta}.
$$

The numerator in the slope is at least $m$, with equality when
$m\mid\delta$. One extra vertex in every period would erase the
slope in exactly that divisible case.

## Dependencies

The definitions on pp. 2–3 and Lemmas 2.1–2.6 on pp. 3–6.
The comparison uses $3-2/(2r)=m/r$.

## Bears on

- [[../wiki/problems/extremal_graph_theory/E0612/_index|Problem 612]].
  Choosing $m\mid\delta$ gives counterexamples to part (ii).
  For every degree in the theorem the same graphs refute both
  versions of the amended bound at $k=2r$.
