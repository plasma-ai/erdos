---
name: number_theory/liu_2026_number_theory_notes/erdos_213
title: Liu's Corollary 2 on integer distances in general position
desc: |
  Liu states that planar sets with integer distances, no three points
  on a line and no four on a circle have uniformly bounded size.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Source.** Peilin Liu,
[*Local square classes of squared distances in planar point sets*](https://github.com/peilinliu66-dev/number-theory-notes/blob/3f1444376828dc6dea089a94b5c1e260891f6c37/JSP-000197.md),
Corollary 2 (Erdős 213), version 1, dated 13 December 2026 and
[posted](https://github.com/TheJustinSunPrize/awards/pull/5772)
on 12 December UTC. The note states no license and the
[[number_theory/liu_2026_number_theory_notes/_index|collection]]
has no root license file in the version read on 2026-12-20.

## Statement

Liu claims an absolute upper bound on the size of any planar point set
with integral distances between all pairs, no three points collinear and
no four concyclic. The note gives no numerical value.

## Proof pointer

The paragraph before §1 applies
[[number_theory/liu_2026_number_theory_notes/erdos_213_theorem_1|Theorem 1]]
with $K=\mathbb Q$ and $r=1$. Every nonzero squared distance is a
rational square. For $n\ge7$ each line misses at least $n-2\ge5$ points
and each circle at least $n-3\ge4$. Thus $\max(6,C_{\mathbb Q})$ suffices.

**Read status.** Claims checked against the whole note on 2026-12-20.
The proof and the unrefereed Bombieri–Lang input to Theorem 1 have not
been verified here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] asks
  for every $n\ge4$. A uniform bound rules out all sufficiently large $n$.
  Liu's separate
  [[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213|Lean theorem]]
  takes a different route to this conclusion.
