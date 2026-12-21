---
name: extremal_graph_theory/nagy_2026_dense_graphs_girth_five/theorem_1_4
title: "Theorem 1.4: a family of graphs from affine planes"
desc: |
  For integers $t\ge2$ and prime powers $q\equiv1\pmod{5t}$, Nagy claims
  explicit vertex and edge counts for a graph of girth at least five.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/nagy_2026_dense_graphs_girth_five/_index|Nagy, Dense graphs of girth five]],
[arXiv v1, Section 1, Theorem 1.4](https://arxiv.org/html/2612.27630v1#S1.Thmtheorem4).

**Statement.** For every integer $t\ge2$ and every prime power $q$ with
$5t\mid q-1$, the preprint claims a graph $G$ containing neither triangles
nor four-cycles such that

$$
|V(G)|=\left(2-\frac{3}{5t}\right)q(q-1),\qquad
e(G)=\left(1-\frac{11}{25t}\right)q(q-1)^2.
$$

**Proof pointer.** Section 2 groups points by their nonzero first coordinate
and lines by their nonzero slope using a character of order $5t$. It removes
three classes of lines, restricts the incidences of two others and joins
points along removed lines. Lemma 2.4 gives the counts. Section 3,
Propositions 3.2 and 3.3, treats the two forbidden cycle lengths.

**Read status.** Claims checked on 20 December 2026. The statement,
description of the construction and parts of Sections 2 and 3 were read in
the HTML edition. The proof was not verified.

## Bears on

- For [[../wiki/problems/extremal_graph_theory/E0573/_index|Problem 573]],
  the choice $t=7$ underlies
  [[extremal_graph_theory/nagy_2026_dense_graphs_girth_five/theorem_1_3|the claimed lower bound at every large order]].
