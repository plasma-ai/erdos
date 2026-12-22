---
name: arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_3
title: "Theorem 1.3 (p. 2): the two-height core theorem, giving many coprime pairs (u,v) with sigma(3600u)+sigma(3600v)=sigma(3600(u+v)) but sigma(u)+sigma(v) != sigma(u+v)"
desc: |
  Li's preprint theorem that for an absolute c_0 in (0,1) and each kappa > 0
  there are at least c_kappa Y Q^2 Z (log Y)^(-6) coprime ordered pairs (u,v)
  with c_0 Y <= u+v <= Y that satisfy the divisor-sum identity after
  multiplication by 3600 but not before, uniformly in polylogarithmic Q and Z.
created: 2026-10-08T17:41:31Z
updated: 2026-12-22T04:48:32Z
---

***

## Statement

A *reduced core* is an ordered coprime pair $(u,v)$ (p. 2).

**Theorem 1.3** (Two-height core theorem, p. 2). There is an
absolute constant $c_0$ with $0<c_0<1$ and the following property. For every
$\kappa>0$, there exist constants

$$
c_\kappa>0,\qquad Y_\kappa\ge3,\qquad Q_\kappa\ge1,\qquad Z_\kappa\ge100
$$

such that, whenever

$$
Y\ge Y_\kappa,\qquad Q_\kappa\le Q\le(\log Y)^\kappa,\qquad
Z_\kappa\le Z\le(\log Y)^\kappa,
$$

there are at least

$$
c_\kappa\frac{YQ^2Z}{(\log Y)^6}
$$

distinct ordered pairs $(u,v)\in\mathbb N^2$ satisfying

$$
(u,v)=1,\qquad c_0Y\le u+v\le Y,\qquad
\sigma(3600u)+\sigma(3600v)=\sigma(3600(u+v)),
$$

but

$$
\sigma(u)+\sigma(v)\neq\sigma(u+v).
$$

The pairs produced have the shape (pp. 20-21) $u=15p_1p_2$, $v=31p_3p_4$,
$u+v=508p_5p_6$, with $p_1,\ldots,p_6$ pairwise distinct primes exceeding
$127$.

**The coefficient triple** (Section 2, p. 3). With
$(K,M,N)=(54000,111600,1828800)=3600(15,31,508)$ the paper records
$\sigma(K)/K=\sigma(M)/M=\sigma(N)/N=806/225$ (2.1). If six pairwise distinct
primes $p_1,\ldots,p_6>127$ satisfy

$$
15p_1p_2+31p_3p_4=508p_5p_6 \quad(2.2),\qquad
15(p_1+p_2)+31(p_3+p_4)-508(p_5+p_6)=462 \quad(2.3),
$$

then $a=Kp_1p_2$ and $b=Mp_3p_4$ have $a+b=Np_5p_6$ and
$\sigma(a)+\sigma(b)=\sigma(a+b)$.

**The discrepancy before scaling** (p. 21). For such a core, with
$h=u+v$, the paper computes the discrepancy (8.13)

$$
\sigma(u)+\sigma(v)-\sigma(h)=-\tfrac{88}{5}p_3p_4-\tfrac{416}{5}p_5p_6
+24(p_1+p_2+1)+32(p_3+p_4+1)-896(p_5+p_6+1),
$$

which is negative on the region used, while Section 2 gives
$\sigma(3600u)+\sigma(3600v)=\sigma(3600h)$. The paper says this clause is not
needed for the lower bound on $S(x)$. The two quadratic terms have combined
magnitude $\gg Z^3T^2$, whereas the other terms are $O(Z^2T)$. Take
$ZT$ strictly above the fixed threshold in (8.14), possible uniformly
by Lemma 8.1. No minimality of the multiplier 3600 is asserted.

## Proof pointer

Sections 3 to 8 (pp. 3-21). A linear change of variables turns (2.2)-(2.3)
into the split quadric $15y_1y_2+31y_3y_4+462y_5\zeta=0$ (3.1, p. 3), whose
planes, rational in three parameters $(\alpha,\beta,\gamma)$, carry six affine
linear forms in two variables (3.2)-(3.7, p. 4). The paper computes the exact
index of the integral points on each plane (Lemma 4.2, p. 6), sieves the
parameters (Lemma 5.1 and Proposition 5.3), checks local admissibility
(Section 6), and applies its specialization of Bienvenu's theorem
(Propositions 7.1 and 7.2). For each fixed $\tau>0$ and all sufficiently
large $T$, each retained plane with $q,Z\le(\log T)^\tau$ contributes
$\gg_\tau T^2/(q^2(\log T)^6)$ points with distinct prime coordinates.
Proposition 7.2 removes the fifteen collision lines on p. 18 at a cost
of $O(T)$ points per plane.

Section 8 takes $T^2=Y/(C_hZ^3)$ and $\tau=\kappa+1$. The resulting
prime count is uniform since $\log T\sim\frac12\log Y$ throughout the
range. Two distinct planes meet in at most one point. In (7.9) and (8.8)
the excess $m-1$ is summed over points of positive multiplicity $m$.
Removing overlaps costs a proportion
$O_\kappa((\log Y)^{13\kappa+6}/Y)$. The three products
$u/15,v/31,(u+v)/508$ determine the three unordered prime pairs,
so division by $8$ suffices to reach (8.11), p. 21.

## Read depth

Proof verified with a separate reconstruction of the six-form estimate.
The
[[../wiki/problems/arithmetic_functions/E1061/claims/evidence/verify/whole_claim/report|whole-proof review]]
and its
[[../wiki/problems/arithmetic_functions/E1061/claims/evidence/verify/whole_claim/grade|grade]]
cover the statement in the supplied p. 2 source excerpts, §§2–8
and Appendix A, including the lattice, sieve, local tests, uniform
prime estimate, removal of overlaps and discrepancy before scaling.
The absolute shell constant is independent of $\kappa$. The heights
$Q$ and $Z$ vary independently within their ranges.

## Dependencies

Li uses [Bienvenu, Proposition 2.1](https://doi.org/10.4064/aa8600-10-2016),
p. 84, with $(d,t)=(2,6)$. The printed statement gives precisely the
uniform relative error needed in (7.8). The proof's (5.9), p. 94, only
treats reduced offsets on initial intervals. The
[[../wiki/problems/arithmetic_functions/E1061/claims/evidence/verify/whole_claim/_index|translation examples]]
explain why restricting a longer prefix to the translated interval
requires another estimate. The review gives no verdict on the full
theorem or on the case of dimension or form count one included in
Li's general wording of Proposition 7.1.

Plasma AI's
[[../wiki/problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms/_index|separate reconstruction]]
proves the six-form case using the actual integral offsets, including
the constants in the divisor estimates. Its
[[../wiki/problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms/report|focused review]]
and
[[../wiki/problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms/grade|grade]]
check the deduction and its application to one retained plane.
The two external inputs are Green, Tao and Ziegler's inverse theorem
for the interval $U^5$ norm and Green and Tao's Möbius orthogonality
theorem for linear nilsequences. The
[[../wiki/problems/arithmetic_functions/E1061/claims/evidence/verify/_index|source record]]
identifies the checked statements, companion definitions and corrections.
The reviews do not supply complete proofs of those two inputs.

**Source.** Eric Li, A resolution of Erdős Problem 1061 on the
sum-of-divisors function, arXiv preprint (2026), arXiv:2606.25849; the
edition read is named on the
[[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/_index|source card]].

## Bears on

- [[../wiki/problems/arithmetic_functions/E1061/_index|Problem 1061]]: the
  theorem is the quantitative input to
  [[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_1|Theorem 1.1]];
  each pair it counts gives the solution $(3600u,3600v)$ of
  $\sigma(a)+\sigma(b)=\sigma(a+b)$ with $a+b\le3600Y$. With $Q$ and $Z$ of
  order $(\log Y)^\kappa$ it gives $\gg_\kappa Y(\log Y)^{3\kappa-6}$ such
  solutions with $a+b\le3600Y$,
  and Theorem 1.1 uses multiples of them to get its bound.
