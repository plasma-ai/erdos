---
name: distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_5
title: Lemma 5 on lattice points in a Minkowski box
desc: |
  The discriminant bounds the number of algebraic integers in a
  symmetric box from below, and the ideal norm bounds the number in
  an integral ideal from above.
created: 2026-12-22T04:30:25Z
updated: 2026-12-22T04:30:25Z
---

***

**Source.** Lee, Pohoata and Zhu,
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/_index|The Minkowski grid has robustly many repeated distances]],
arXiv v1, Lemma 5, p. 5.

**Statement.** For a totally real field $K$ of degree $d$ and
discriminant $\Delta_K$, let $B_K(X)$ consist of algebraic integers
of $K$ whose absolute values under all real embeddings are at most
$X$. For $X\ge0$ and every nonzero integral ideal $I$ of norm $N(I)$,

$$
|B_K(X)|\ge\frac{X^d}{\sqrt{\Delta_K}},\qquad
|I\cap B_K(X)|\le\left(1+\frac{2X}{N(I)^{1/d}}\right)^d.
$$

**Proof.** The integer lattice has covolume $\sqrt{\Delta_K}$, and
the ideal lattice has index $N(I)$. A translate of a cube of side
$X$ contains at least the mean number of integer lattice points.
Subtract one of these points from all the points, including itself.
This gives the lower bound for $X>0$ and the bound at zero is trivial.
A nonzero element of $I$ has absolute norm at least $N(I)$. Hence
distinct ideal points have sup-norm distance at least $N(I)^{1/d}$.
Packing half-open cubes of this side proves the upper bound.

**Bears on.** For
[[../wiki/problems/distance_problems/E1207/_index|Problem 1207]]
the first inequality ensures that the grid has at least $n$ points.
The second bounds the possible squared distances in
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_6|Lemma 6]].

**Read status.** Proof verified in the
[[../wiki/problems/distance_problems/E1207/claims/evidence/verify/whole_claim/_index|graded review]].
The review checks Milne, *Algebraic Number Theory*, v3.08, Proposition
4.26, printed pp. 79–80, in the totally real case. It extends the
argument of Pohoata, [Lemma 3.2](https://arxiv.org/abs/2606.13619v1),
pp. 5–6, from $X\ge1$ to the full range.
