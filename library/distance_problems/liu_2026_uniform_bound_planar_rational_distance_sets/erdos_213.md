---
name: distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213
title: "Erdos213.erdos_213"
desc: |
  Liu's Lean theorem negates the existence for every $n\ge4$ of $n$
  planar points with integral pairwise distances, no three on a line
  and no four on a circle.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T03:53:47Z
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

By
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/eventually_impossible|Erdos213.eventually_impossible]],
some $N$ satisfies $\neg P(n)$ for every $n\ge N$. Taking $n=\max(N,4)$
contradicts existence for every $n\ge4$.

**Read status.** Proof verified for `Erdos213.erdos_213`. The
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers the full deduction. The
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day confirms the scope of the negation and its agreement
with the universal question.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] uses
  precisely this universal reading. The statement gives no threshold.
