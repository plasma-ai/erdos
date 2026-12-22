---
name: distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/corollary_3
title: Corollary 3(2) on isosceles-free subsets
desc: |
  For all large $n$ there is a planar set of $n$ points in which
  every subset of size at least $n^{1-\delta}$ contains an isosceles
  triangle, allowing collinear midpoint triples.
created: 2026-12-22T04:30:25Z
updated: 2026-12-22T04:30:25Z
---

***

**Source.** Lee, Pohoata and Zhu,
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/_index|The Minkowski grid has robustly many repeated distances]],
arXiv v1, Applications on p. 2 and Corollary 3(2) on p. 3.

**Statement.** There is a constant $\delta>0$ such that for every
sufficiently large $n$ one can find $n$ points in the plane for which
every subset of size at least $n^{1-\delta}$ contains distinct points
$x,y,z$ with $|x-y|=|x-z|$. This includes $x=(y+z)/2$.

**Proof.** In the absence of such a triple, each fixed-distance
graph on a subset of $m$ points is a matching. At most
$2\lfloor m/2\rfloor\le m$ ordered pairs can realize that distance.
In the large-$n$ construction of
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/theorem_2|Theorem 2]],
the strict bound $\mu(A)>m^2/n^{1-\delta}$ gives more than $m$
ordered pairs as soon as $m\ge n^{1-\delta}$. The conclusion also
follows from the theorem's stated bound by reducing the exponent
saving to absorb its implied constant.

**Bears on.** The largest isosceles-free subset of the constructed
set has size below $n^{1-\delta}$. Taking the minimum of these maxima
over all planar sets of order $n$ gives the desired power saving in
[[../wiki/problems/distance_problems/E1207/_index|Problem 1207]].

**Read status.** Proof verified for part (2) under the stated
convention in the
[[../wiki/problems/distance_problems/E1207/claims/evidence/verify/whole_claim/_index|graded review]].
The review excludes parts (1) and (3) and the variant requiring
positive area.
