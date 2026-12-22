---
name: distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_6
title: Lemma 6 on distance multiplicity in a Minkowski grid
desc: |
  In degree $d$, each chosen completely split prime $p\equiv1\pmod4$
  contributes a factor $(2p/(p+1))^d$ in the distance multiplicity bound.
created: 2026-12-22T04:30:25Z
updated: 2026-12-22T04:30:25Z
---

***

**Source.** Lee, Pohoata and Zhu,
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/_index|The Minkowski grid has robustly many repeated distances]],
arXiv v1, Lemma 6, pp. 5–6.

**Statement.** Choose a degree $d$ field $K$ and distinct primes
$p_1,\ldots,p_k$ from
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/proposition_4|Proposition 4]].
Set $Q=\prod_i p_i$. For $X\ge Q$ and $A\subseteq B_K(X)^2$ of
size $m\ge2Q^d$, the largest ordered multiplicity $\mu(A)$ of a
positive distance after any one real embedding satisfies

$$
\mu(A)\ge m^2
\left(\frac{1}{34X^2}\prod_{i=1}^k\frac{2p_i}{p_i+1}\right)^d.
$$

**Proof.** For each of the $kd$ prime ideals dividing $(Q)$ choose
one of the two square roots of $-1$ in the residue field. For each
choice of signs, the simultaneous linear congruences on a difference
$(x,y)$ have $Q^d$ cosets. Cauchy–Schwarz gives at least
$m^2/(2Q^d)$ ordered pairs after removing the diagonal.

If both signs hold at a prime ideal, that ideal divides both
coordinates. Its square then divides $r=x^2+y^2$. Since $(Q)$ is
squarefree, the number of sign choices for a pair is at most the
number of ideal divisors $\mathfrak a\mid(Q)$ with
$r\in Q\mathfrak a$. Summing the upper bound from
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_5|Lemma 5]]
over these ideals in the box of radius $8X^2$ gives at most
$((17X^2/Q)\prod_i(1+1/p_i))^d$ weighted values of $r$.
A real embedding preserves equality of squared distances, so each
value contributes at most $\mu(A)$ pairs before weighting. Comparing
the two counts gives the displayed estimate.

**Bears on.** This gives the large-subset bound in
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/theorem_2|Theorem 2]]
for [[../wiki/problems/distance_problems/E1207/_index|Problem 1207]].

**Read status.** Proof verified in the
[[../wiki/problems/distance_problems/E1207/claims/evidence/verify/whole_claim/_index|graded review]],
including the case of complete overlap of the sign classes.
