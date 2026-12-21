---
name: distance_problems/desai_2026_rational_distance_sets_euclidean_space/theorem_1_2
title: "Theorem 1.2 on distance sets in Euclidean space"
desc: |
  Desai claims that for $d\ge2$ a set in $\mathbb R^d$ whose pairwise
  distances lie in a fixed finitely generated subfield of $\mathbb R$
  is contained in the zero set of a nonzero real polynomial.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Source.** Aryan Desai,
[[distance_problems/desai_2026_rational_distance_sets_euclidean_space/_index|arXiv:2612.20755v1]],
definition on p. 1, Theorem 1.2 on p. 2.

## Statement

Let $d\ge2$ and let $K\subseteq\mathbb R$ be a finitely generated field.
If $S\subseteq\mathbb R^d$ satisfies $\lVert P-Q\rVert\in K$ for every
$P,Q\in S$, Desai claims there exists a nonzero
$f\in\mathbb R[x_1,\ldots,x_d]$ vanishing on $S$. In particular $S$ is
nowhere dense.

## Proof pointer

Section 6 (p. 8) supposes $S$ is Zariski dense. In affine coordinates
over $K$, Desai chooses $2d$ points of $S$ satisfying the general position
condition of §4. Adjoining the distances to these points lifts $S$ to
$K$-points of a projective cover of a smooth quadric. Desai uses
Proposition 5.5 for general type and
[[distance_problems/desai_2026_rational_distance_sets_euclidean_space/corollary_2_2|Corollary 2.2]]
for nondensity. The finite projection then puts $S$ in a proper
algebraic subset, a contradiction.

**Read status.** Claims checked on 2026-12-20 against pp. 1–2. Section 6
was read for the argument. The proof and its inputs were not verified here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0212/_index|Problem 212]] takes
  $d=2$ and $K=\mathbb Q$ in
  [[distance_problems/desai_2026_rational_distance_sets_euclidean_space/corollary_1_3|Corollary 1.3]].
