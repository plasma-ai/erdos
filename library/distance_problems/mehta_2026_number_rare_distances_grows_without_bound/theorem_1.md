---
name: distance_problems/mehta_2026_number_rare_distances_grows_without_bound/theorem_1
title: "Theorem 1 on growth of the rare distance count"
desc: |
  Mehta claims that for each fixed $K$, all sufficiently large planar
  point sets have more than $K$ rare distances.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[distance_problems/mehta_2026_number_rare_distances_grows_without_bound/_index|Dwij Mehta]],
[Zenodo 24765427](https://doi.org/10.5281/zenodo.24765427), p. 1, Theorem 1.

**Statement.** For a finite set $A\subset\mathbb R^2$ let $R(A)$ count
the distances attained by at least one and at most $|A|$ unordered pairs
of distinct points of $A$. The paper claims that for every $K$ there
exists $n_0(K)$ such that $|A|\ge n_0(K)$ implies $R(A)>K$.

**Proof.** The proof assumes bounded $R(A)$ along sets of growing size.
For a fixed number $I$ of outer convex layers, Section 6 seeks to force a
linear number of pairs within those layers at each of at least $J-K$ of
the $J$ longest distances. The total upper estimate has order
$I^2 J^{2/3}|A|$ for fixed $I,J$ as $|A|$ grows. The proposed contradiction
comes from taking $J$ large after fixing $I$. The introduction identifies
estimates for rich rigid motions, flexible $K_{3,3}$ frameworks and long
distances in convex polygons as inputs.

**Read status.** Claims checked against p. 1. The outline and the final
comparison on pp. 8–9 were read. The intervening estimates were not verified.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  asks for precisely this growth in the second
  question. Taking $K=1$ also covers all sufficiently large sizes in the first.
