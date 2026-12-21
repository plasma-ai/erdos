---
name: ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/theorem_1
title: Theorem 1 on minimum Ramsey numbers
desc: |
  Gu claims that the least Ramsey number against a triangle among graphs
  with $m$ edges has order $m^{2/3}(\log m)^{-1/3}$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/_index|Gu]],
Hexagon v1, Theorem 1, p. 2.

**Statement.** For some absolute $c>0$, for every sufficiently large $m$
and every finite simple graph $G$ with $m$ edges, Gu claims

$$
R(K_3,G)\ge c\,m^{2/3}(\log m)^{-1/3}.
$$

The minimum over those graphs is claimed to have the order of the
right-hand side.

**Proof pointer.** Section 2 reduces to the bounded maximum degree case
of Proposition 2. Sections 3–4 use the estimates of Bennett and Bohman
and a martingale bound to control copies missed by the triangle-free
process. Gu cites Sudakov for the matching upper bound on the minimum.

**Read status.** Claims checked against p. 2. The outline was read and
the proof was not verified.

**Bears on.** The application to
[[../wiki/problems/ramsey_theory/E1182/_index|Problem 1182]] is
[[ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/corollary_6|Corollary 6]].
