---
name: distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances
title: The Minkowski grid has robustly many repeated distances
desc: |
  Lee, Pohoata and Zhu construct planar sets on which every subset
  of at least two points has a positive distance of large multiplicity.
  This gives a power saving on the size of isosceles-free subsets.
license: reserved
created: 2026-12-22T04:30:25Z
updated: 2026-12-22T04:48:32Z
---

# The Minkowski grid has robustly many repeated distances

[[distance_problems/_index|..]]

[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/corollary_3|corollary_3]]: For all large $n$ there is a planar set of $n$ points in which
every subset of size at least $n^{1-\delta}$ contains an isosceles
triangle, allowing collinear midpoint triples.

[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_5|lemma_5]]: The discriminant bounds the number of algebraic integers in a
symmetric box from below, and the ideal norm bounds the number in
an integral ideal from above.

[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_6|lemma_6]]: In degree $d$, each chosen completely split prime $p\equiv1\pmod4$
contributes a factor $(2p/(p+1))^d$ in the distance multiplicity bound.

[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/proposition_4|proposition_4]]: Nested totally real fields of degrees $2^i$ have uniformly bounded
root discriminants and infinitely many common completely split
rational primes congruent to one modulo four.

[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/theorem_2|theorem_2]]: One $n$-point planar set has a distance of ordered multiplicity
at least $b m^2/n^{1-\delta}$ in every subset of size $m\ge2$,
for absolute $b,\delta>0$.

***

Sungchul Lee, Cosmin Pohoata and Daniel G. Zhu,
*The Minkowski grid has robustly many repeated distances*,
[arXiv:2607.05374v1](https://arxiv.org/abs/2607.05374v1), 6 July 2026,
eight pages. Page numbers refer to the
[version 1 PDF](https://arxiv.org/pdf/2607.05374v1).

**Terms.** The PDF rights metadata read on 22 December 2026 gives
[arXiv's non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/).
No file is held here.

**Digest.** The authors select $n$ points from a grid obtained by
embedding a box of algebraic integers into the reals and taking its
Cartesian square. The field degree grows with $n$. Rational primes
that split completely supply congruence conditions in every degree.
Counting the overlaps between those conditions gives a lower bound
on the multiplicity of some positive distance in every subset.

**Results.** The construction uses the field tower of
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/proposition_4|Proposition 4]]
and the lattice bounds of
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_5|Lemma 5]].
The resulting estimate in
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_6|Lemma 6]]
gives the uniform bound in
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/theorem_2|Theorem 2]].
For [[../wiki/problems/distance_problems/E1207/_index|Problem 1207]],
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/corollary_3|Corollary 3(2)]]
applies this bound to isosceles-free subsets, counting equally
spaced collinear triples as isosceles.

**Attribution.** On p. 4 the authors credit ChatGPT with helping
Lee find an earlier construction for subsets with a repeated
distance. They also identify the earlier announcement by Croot,
Mao, Pohoata, Sheffer and Yip of the two subset bounds. The joint
paper gives one construction for its three applications.

**Read status.** Proof verified for Proposition 4, Lemmas 5–6,
Theorem 2 and Corollary 3(2) in the
[[../wiki/problems/distance_problems/E1207/claims/evidence/verify/whole_claim/_index|graded review for Problem 1207]].
The review supplies the real splitting condition needed in Proposition
4 and the small-radius extension in Lemma 5. It checks the external
relation bound, filtration openness and positivity theorem at statement
level. The other applications and formal proofs are outside its scope.
