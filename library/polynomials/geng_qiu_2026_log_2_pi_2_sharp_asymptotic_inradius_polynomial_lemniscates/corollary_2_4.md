---
name: polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/corollary_2_4
title: Corollary 2.4 on the exact radius at a zero
desc: |
  Every admissible polynomial of degree $n$ has a zero centering
  an open disk of radius $2^{1/n}-1$ inside its strict sublevel
  set, and the roots of unity show sharpness.
created: 2026-12-22T04:58:33Z
updated: 2026-12-22T04:58:33Z
---

***

**Source.** YuJian Geng and Dong Qiu,
[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/_index|From log 2 to π/2: the sharp asymptotic inradius of polynomial lemniscates]],
v1, §2, Corollary 2.4, pp. 4–5.

**Statement.** For every monic polynomial $p$ of degree $n\ge1$
with zeros in the closed unit disk, at least one zero centers an
open disk of radius $T_n=2^{1/n}-1$ contained in $\{|p|<1\}$.
No larger radius works for all such polynomials with the center
restricted to a zero.

**Proof.** If no zero works, for each $z_i$, counted with
multiplicity, choose $w_i$ with $|w_i-z_i|<T_n$ and $|p(w_i)|\ge1$.
Finiteness gives a common $t=\max_i|w_i-z_i|<T_n$. Then
[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/proposition_2_3|Proposition 2.3]]
gives the contradiction

$$
1\le\prod_i |p(w_i)|\le ((1+t)^n-1)^n<1.
$$

For $p(z)=z^n-1$ and each zero $\zeta$, the point $2^{1/n}\zeta$
has $|p|=1$ and lies exactly $T_n$ from $\zeta$.

**Bears on.** Since $T_n=e^{(\log 2)/n}-1$, one has
$T_n>(\log 2)/n$ and $nT_n\to\log 2$. This gives an affirmative
answer to the all-degree question in
[[../wiki/problems/polynomials/E1039/_index|Problem 1039]].
For unrestricted centers the sharp asymptotic coefficient is
$\pi/2$ by [[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_1_1|Theorem 1.1]].

**Read status.** Proof verified in the
[[../wiki/problems/polynomials/E1039/claims/evidence/verify/whole_claim/report|written review]]
with a passing [[../wiki/problems/polynomials/E1039/claims/evidence/verify/whole_claim/grade|independent grade]].
The assessment includes the open-disk convention and sharpness
under the restriction on the center.
