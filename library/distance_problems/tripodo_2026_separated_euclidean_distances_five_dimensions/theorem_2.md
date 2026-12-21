---
name: distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/theorem_2
title: "Theorem 2: separated distances on two fixed grids"
desc: |
  Tripodo claims diameter at most $0.85369n^2$ on a grid of mesh $10^{-6}$
  and at most $0.996n^2$ at mesh $1/27$ in five dimensions.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** John Tripodo,
[[distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/_index|Separated Euclidean distances in five dimensions]],
Hexagon 2612.00034v1, Theorem 2, p. 1. See also `lean/R5PublicStatement.lean`,
`Erdos670.R5Clipped.r5_public_grid_million` and `r5_public_grid_27`.

**Statement.** For every sufficiently large integer $n$, the paper claims
sets $A,B$ of $n$ points each with

$$
A\subset(10^{-6}\mathbb Z)^5,\qquad \operatorname{diam} A\le0.85369n^2,
$$

$$
B\subset((1/27)\mathbb Z)^5,\qquad \operatorname{diam} B\le0.996n^2.
$$

In each set all distances between distinct points exceed $1$ and those of
different unordered pairs differ by more than $1$. Either set would
refute the fixed-dimension lower bound of
[[../wiki/problems/distance_problems/E0670/_index|Problem 670]].

**Proof pointer.** Sections 4–5 use the parameters in column B of Table 1.
After translation and rescaling, rounding to mesh $1/Q$ moves a point by
at most $\sqrt5/(2Q)$. A difference of lengths changes by at most four
times this error. The scaling factors leave room for the error in both
the gaps and the diameter.

**Read status.** Claims checked on 20 December 2026. Read Theorem 2 on
the print, the rounding argument, the Lean conclusions and the steps
extracting the point sets from the two eventual grid results. No replay
or independent verification was made.
