---
name: discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/main_theorem
title: "Theorem on a cubic carrying selected collinear triples"
desc: |
  For fixed C and positive c, Thrubwell claims that among at least cn²
  collinear triples of n points with no C collinear, a positive proportion
  lie on one geometrically irreducible real cubic.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** Nempnett Thrubwell,
[[discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/_index|Collinear triples, cubic curves and visibility Ramsey]],
[version 1, p. 1](https://hexagonmath.org/pdf/2612.01655v1#page=1),
unnumbered Theorem.

**Statement.** For each integer $C\ge4$ and each $c>0$ there are
$c_1>0$ and $n_0$ depending only on $c,C$ with the following property.
Let $P$ be a set of $n\ge n_0$ points in $\mathbb P^2(\mathbb R)$ with
no $C$ collinear. Choose any family $\mathcal T$ of at least $cn^2$
distinct unordered collinear triples of points of $P$. The paper claims
there is a geometrically irreducible real cubic containing all three
points of each of at least $c_1n^2$ members of $\mathcal T$.

**Proof pointer.** Section 1 reduces to one triple per supporting line,
losing at most a factor $\binom{C-1}{3}$. Section 1.1 outlines the two
parts of the argument. In the dual arrangement each selected triple
gives a concurrence of three lines. Sections 2–6 reduce the problem to
finding many such concurrences with prescribed orders in large disks of
a stationary line process. A covering estimate and the cubic obtained for
ordered systems are used to pass back to finite configurations. Sections
7–13 seek the required orders by lifting the lines to projective points,
obtaining coordinates over one number field and deriving an addition law.

**Read status.** Claims checked. Theorem and outline read on 20 December
2026, with the quantifiers checked against the printed page. Sections
2–13 were not verified.

**Bears on.** The paper uses this twice in
[[discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/corollary_1_1|Corollary 1.1]],
the quadruple bound applied to
[[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]],
[[../wiki/problems/discrete_geometry/E0102/_index|Problem 102]] and
[[../wiki/problems/discrete_geometry/E0588/_index|Problem 588]].
