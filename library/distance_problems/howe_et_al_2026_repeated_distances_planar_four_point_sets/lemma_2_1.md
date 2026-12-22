---
name: distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/lemma_2_1
title: "Lemma 2.1: comparing triples and four-point subsets"
desc: |
  The paper bounds the maximum repeated-distance count from both sides
  using the maximum number of isosceles triples and gives a grid lower
  bound for the latter.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T04:15:29Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/_index|Repeated distances in planar four-point sets]],
Lemma 2.1, display (1) on p. 2 and proof on pp. 2–3.

**Statement.** For $n$ planar points let $M(n)$ maximize the number of
triples $(x,\{y,z\})$ of distinct points with $|x-y|=|x-z|$, and let
$f(n)$ maximize the number of four-element subsets with a repeated
distance, as in
[[../wiki/problems/distance_problems/E1087/_index|Problem 1087]].
For $n\ge4$ the paper proves

$$
\frac{n-3}{12}M(n)\le f(n)\le (n-3)M(n)+n\big(2M(n)+n(n-1)\big).
$$

It also proves $M(n)\gg n^2\log n$ as $n\to\infty$.

**Proof pointer.** Add a fourth point to each triple. Each four-set
contains at most twelve marked triples. For disjoint equal segments,
apply Cauchy–Schwarz to the counts at each distance, summing over the
possible first endpoints. For the lower bound the authors use grid
displacements $tw\pm sJw$, with $w$ a primitive integer vector, $J$ a
quarter-turn and $s,t$ positive integers. Dyadic ranges for the size of
$w$ give the logarithm.

**Read status.** Proof verified for both inequalities and the grid
estimate in the
[[../wiki/problems/distance_problems/E1087/claims/evidence/verify/whole_claim/_index|graded review for Problem 1087]].
The sum of the two displacements recovers $w,t$ by primitivity.
The length of their difference recovers $s$ even when the endpoints
are exchanged. The review also checks that rounding the grid size
down and adding points gives the bound for every sufficiently large $n$.
