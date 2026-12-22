---
name: distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/proposition_4
title: Proposition 4 on a totally real tower with common split primes
desc: |
  Nested totally real fields of degrees $2^i$ have uniformly bounded
  root discriminants and infinitely many common completely split
  rational primes congruent to one modulo four.
created: 2026-12-22T04:30:25Z
updated: 2026-12-22T04:30:25Z
---

***

**Source.** Lee, Pohoata and Zhu,
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/_index|The Minkowski grid has robustly many repeated distances]],
arXiv v1, Proposition 4, p. 4.

**Statement.** There are nested totally real fields $K_i$ for $i\ge0$
with $K_0=\mathbb Q$ and $[K_i:\mathbb Q]=2^i$, a finite constant $D$
bounding all their root discriminants, and one infinite set of rational
primes $q\equiv1\pmod4$ that split completely in every $K_i$.

**Proof and qualification.** The list of places on p. 4 and in
[[discrete_geometry/alon_2026_remarks_disproof_unit_distance_conjecture/proposition_2_3_split_primes|Alon et al., Proposition 2.3]]
includes infinity. Hajir, Maire and Ramakrishna use a finite-place
ramification set in [arXiv:1901.04354v1](https://arxiv.org/abs/1901.04354v1),
pp. 1 and 3. To force total reality the review uses the group on
p. 5 of Alon et al. The real place splits and the only allowed
ramification is at $T=\{3,5,7,11,13,17\}$. Tameness bounds all root
discriminants by $\prod_{\ell\in T}\ell$.

The maximal such pro-$2$ group has generator rank five and relation
rank at most five. In the proof of Theorem 2.8 of Hajir, Maire and
Ramakrishna, pp. 8–9, choose distinct primes whose Frobenius elements
lift to depth at least $5+j$ for $j\ge0$. Require splitting in each
corresponding finite Galois field after adjoining $i=\sqrt{-1}$.
This makes the primes $1\bmod4$ while keeping the tower real.
Killing all these Frobenius elements at once still leaves an infinite
group. Even allowing six initial relations, at $t=2/5$ the series is
at most

$$
1-5t+6t^2+\frac{t^5}{1-t}=-\frac{43}{1875}<0.
$$

Successive open subgroups of index two give the required fields.
Every chosen prime splits at every level.

**Bears on.** The construction in
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/theorem_2|Theorem 2]]
for [[../wiki/problems/distance_problems/E1207/_index|Problem 1207]]
needs $D$ fixed before the number of split primes is chosen.

**Read status.** Proof verified with the splitting condition above in
the [[../wiki/problems/distance_problems/E1207/claims/evidence/verify/whole_claim/_index|graded review]].
The review checks the relation bound of Alon et al. and the openness
and positivity statements on p. 4 of Hajir, Maire and Ramakrishna at
statement level. It verifies the application of Proposition 1.10(ii)
and supplies a direct proof of the finite splitting fact used here.
