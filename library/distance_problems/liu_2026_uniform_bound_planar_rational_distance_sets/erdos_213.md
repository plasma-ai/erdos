---
name: distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213
title: "Erdos213.erdos_213"
desc: |
  Liu's Lean theorem negates the existence for every $n\ge4$ of $n$
  planar points with integral pairwise distances, no three on a line
  and no four on a circle.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Source.** Peilin Liu,
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/_index|JSP-000197]],
[`JSP197/Plane.lean`, lines 32–39 and 92–113](https://github.com/peilinliu66-dev/jsp-000197-lean/blob/648c2def6664861711fe209fd20dc7be0a4e8ea0/JSP197/Plane.lean),
`Erdos213.erdos_213`.

## Statement

Let $P(n)$ say there is a finite subset of the real Euclidean plane
of cardinality $n$ with no three distinct points collinear, no four
concyclic and integral distances between every pair of distinct points.
The theorem states $\neg(\forall n\in\mathbb N,\ n\ge4\Rightarrow P(n))$
without any hypothesis.

## Proof pointer

In `Plane.lean` the proof specializes
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound|the rational-distance bound]]
by casting integers to rationals. This gives `integral_bound`, hence
`eventually_impossible` with a threshold $N$. Taking $n=\max(N,4)$
contradicts existence for every $n\ge4$.

**Read status.** Claims checked against `Plane.lean` and the expanded
statement in `Verify213.lean` on 2026-12-20. The deduction from the
rational case was read. No proof was verified or replayed here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] uses
  precisely this universal reading. The statement gives no threshold.
