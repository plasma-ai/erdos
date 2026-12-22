---
name: distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/eventually_impossible
title: "Erdos213.eventually_impossible"
desc: |
  Liu proves that for every sufficiently large $n$ there is no set
  of $n$ planar points with integral pairwise distances, no three on
  a line and no four on a circle.
created: 2026-12-22T03:53:47Z
updated: 2026-12-22T03:53:47Z
---

***

**Source.** Peilin Liu,
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/_index|JSP-000197]],
[`JSP197/Plane.lean`, lines 32–39 and 92–108](https://github.com/peilinliu66-dev/jsp-000197-lean/blob/648c2def6664861711fe209fd20dc7be0a4e8ea0/JSP197/Plane.lean#L92-L108),
`Erdos213.eventually_impossible`.

## Statement

There is an $N\in\mathbb N$ such that for every $n\in\mathbb N$
with $n\ge N$, no set of exactly $n$ points in the real Euclidean
plane has integral distances between distinct points, no three
points collinear and no four concyclic.

## Proof pointer

Every integer is rational, so `Erdos213.integral_bound` specializes
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound|the rational-distance bound]]
with the same $N$. A set of the prescribed size would have both
$n<N$ and $n\ge N$.

**Read status.** Proof verified for `Erdos213.eventually_impossible`.
The
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 includes `Erdos213.integral_bound` as a dependency.
The
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day compared eventual impossibility with the claim excerpt.
It had no separate result page for this theorem and did not compare
`Erdos213.integral_bound` separately.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]].
  Eventual impossibility gives the
  [[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213|negative answer]]
  without identifying the first missing size.
