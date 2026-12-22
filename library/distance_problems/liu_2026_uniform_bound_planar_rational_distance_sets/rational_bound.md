---
name: distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound
title: "Erdos213.rational_bound"
desc: |
  Liu proves in Lean that a single natural number strictly bounds the
  sizes of all finite planar rational-distance sets with no three points
  on a line and no four on a circle.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T03:53:47Z
---

***

**Source.** Peilin Liu,
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/_index|JSP-000197]],
[`JSP197/Plane.lean`, lines 61–90](https://github.com/peilinliu66-dev/jsp-000197-lean/blob/648c2def6664861711fe209fd20dc7be0a4e8ea0/JSP197/Plane.lean#L61-L90),
`Erdos213.rational_bound`.

## Statement

Liu states that some $N\in\mathbb N$ satisfies $|S|<N$ for every finite
$S\subseteq\mathbb R^2$ with rational distances between distinct points,
no collinear triple of distinct points and no four-element subset on a
circle.

## Proof pointer

Liu identifies the plane with $\mathbb C$ and applies `JSP197.bounded`
to complex conjugation. Normalize six distinct points by sending the
first three to $0,1,\infty$ by a Möbius transformation. The mutual
distances of the five finite images are still rational, by the
cross-ratio identities in `JSP197/Distances.lean`.

Consider the three remaining coordinates and their conjugates. When
these six values are distinct and avoid $0,1$, they lie in a common
number field of degree at most two. In `JSP197/Bound.lean`, `descend`
therefore applies the polynomial constraint of `Config.obstruction`
to them. The constraint comes from a height estimate using OpenAI's
`relativeJacobianBound` and a finiteness argument for rational traces.
Multiplying the nonzero constraint polynomial by `distinctPoly` covers
collisions and the values $0,1$ as well. But `finite_avoidance` gives
six points avoiding the zero set of this product in every sufficiently
large set in general position.

**Read status.** Proof verified for `Erdos213.rational_bound`. The
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 includes the arithmetic and geometric inputs.
The
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day confirms the strict uniform bound for finite sets and
the two incidence restrictions.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] uses
  the integral case in
  [[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213|Liu's final theorem]].
