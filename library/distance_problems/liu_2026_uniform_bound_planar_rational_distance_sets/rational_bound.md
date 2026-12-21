---
name: distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound
title: "Erdos213.rational_bound"
desc: |
  Liu states in Lean that a single natural number strictly bounds the
  sizes of all finite planar rational-distance sets with no three points
  on a line and no four on a circle.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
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
to complex conjugation. In `JSP197/Bound.lean` the argument uses
`Config.obstruction` and `finite_avoidance`. The README describes the
conflict between a polynomial constraint on normalized sextuples, using
OpenAI's `relativeJacobianBound`, and the existence in any sufficiently
large set of a sextuple avoiding the constraint.

**Read status.** Claims checked on 2026-12-20 against the definitions
and statement in `Plane.lean`. The proof of this step and the application
of the two inputs in `Bound.lean` were read for structure. No proof was
verified or replayed here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] uses
  the integral case in
  [[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213|Liu's final theorem]].
