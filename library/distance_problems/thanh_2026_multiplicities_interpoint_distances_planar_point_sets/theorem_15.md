---
name: distance_problems/thanh_2026_multiplicities_interpoint_distances_planar_point_sets/theorem_15
title: "Theorem 15 on distances between the hull and the interior"
desc: |
  Thanh claims a subcubic bound on the sum of squared distance
  multiplicities between the convex hull and the interior. Davis and Shi
  give concentric polygons as an objection.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[distance_problems/thanh_2026_multiplicities_interpoint_distances_planar_point_sets/_index|Nguyễn Nhật Thanh]],
[September 2026 manuscript](https://github.com/DeckardShaw31/erdos-132-proof/blob/bbe8e6ed0a0d5b468de19a6b17bf96a84bf1c50c/main.pdf),
p. 7, Theorem 15.

**Statement.** In a planar set $X$ of $n$ points let $L_1$ consist of the
points on the boundary of its convex hull and let $I=X\setminus L_1$.
For each positive distance $d$ in $X$ let $m_{12}(d)$ count the pairs at
distance $d$ joining $L_1$ to $I$. Thanh claims

$$
\sum_d m_{12}(d)^2=O(n^{5/2}).
$$

**Proof and objection.** The proof bounds common neighbors at a fixed
distance and invokes incidence estimates for the sum. Davis's
[source notes](https://github.com/1337isnot1337/solved-conjectures/blob/ad7901b92474927a7414a019e41f5ddc5289f1ce/results/erdos-132-rare-distances/rate-sources.md)
and
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/_index|Shi]]
(Section 1.1, p. 2)
object using two concentric regular $m$-gons. Shi takes radii $1$ and $1/3$
with $m\ge4$. By rotational symmetry the $m^2$ pairs joining the polygons
have at most $m$ distinct lengths, giving a sum of squares at least
$m^3=n^3/8$ by Cauchy–Schwarz. This objection concerns the estimate alone.

**Read status.** Claims checked for the printed bound and its use on p. 7.
The two objections were read. No independent proof review was made.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  is the application through
  [[distance_problems/thanh_2026_multiplicities_interpoint_distances_planar_point_sets/theorem_17|Theorem 17]].
