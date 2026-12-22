---
name: distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/theorem_1_2
title: "Theorem 1.2 on divergence of the minimum rare distance count"
desc: |
  Shi proves that any prescribed number of rare distances must occur in
  every sufficiently large planar point set.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T02:47:05Z
---

***

**Source.**
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/_index|Jiacheng Shi]],
[version 1.0.0](https://github.com/shijc25/erdos-132/blob/v1.0.0/paper/main.pdf),
p. 2, Theorem 1.2.

**Statement.** For every positive integer $k$ there is an
$N(k)$ such that every set $X$ of $n\ge N(k)$ points in the Euclidean
plane determines at least $k$ different positive distances each attained
by at most $n$ unordered pairs. Equivalently, the minimum number of such
distances over all $n$-point sets tends to infinity.

**Proof.** Sections 10–13 reduce bounded rarity along arbitrarily large
sets to an incidence problem on a convex chain. The proof treats circles
and other conics separately and uses ordered blocks of points and rotations
about a common center. Section 14 identifies the estimate for noncircular
conics proved within the Lean development.

**Read status.** Claims checked on p. 2. The outline and the description
of the reduction were read without verifying the paper's incidence
estimates. The
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/main|replayed Lean theorem]]
gives the limit. The
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence/verify/statement_fidelity/grade|graded statement review]]
checks its equivalence to the uniform bound for each $k$.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  asks this in its second question.
  The case $k=2$ alone gives no explicit threshold for the first.
