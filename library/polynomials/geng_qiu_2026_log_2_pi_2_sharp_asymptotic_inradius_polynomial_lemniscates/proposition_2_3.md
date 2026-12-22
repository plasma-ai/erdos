---
name: polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/proposition_2_3
title: Proposition 2.3 on the matched-product inequality
desc: |
  For points $w_i$ within $t$ of the corresponding zeros $z_i$,
  the product of the absolute polynomial values at the $w_i$ is
  at most $((1+t)^n-1)^n$.
created: 2026-12-22T04:58:33Z
updated: 2026-12-22T04:58:33Z
---

***

**Source.** YuJian Geng and Dong Qiu,
[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/_index|From log 2 to π/2: the sharp asymptotic inradius of polynomial lemniscates]],
v1, §2, Proposition 2.3 and (2.6) on p. 4, Lemmas 2.1–2.2 on pp. 2–4.

**Statement.** Let $p(z)=\prod_{i=1}^n(z-z_i)$ with $n\ge1$ and
$|z_i|\le1$. Repetitions are allowed. For $t\ge0$ and any points
satisfying $|w_i-z_i|\le t$ for $1\le i\le n$,

$$
\prod_{i=1}^n |p(w_i)|\le\big((1+t)^n-1\big)^n.
$$

Equality holds for $p(z)=z^n-1$ and $w_i=(1+t)z_i$.

**Proof.** For $|u_i|=1$ and $0\le a<1$, Lemma 2.1 bounds
$\prod_{i,j}|1-a\bar u_i u_j|$ by $(1-a^n)^n$. A finite Blaschke
product with zeros $\sqrt a\,u_i$ has Taylor coefficients of squared
norm one. Cauchy–Schwarz in (2.2) then bounds the logarithmic
derivative of the product, and integration from $a=0$ gives (2.1).
For points in the closed disk the off-diagonal product in (2.4)
can only increase if each variable in turn is replaced by a
maximizing boundary point. An arbitrary radial move can decrease it.

For $t>0$ put $A=1+t$. Pair the two factors for each $i<j$. Writing
$X=|z_i-z_j|$ and $Y=|w_i-w_j|$, one gets

$$
|(w_i-z_j)(w_j-z_i)|^2
\le(XY+t^2)^2\le(X^2+t^2/A)(Y^2+t^2A).
$$

The first inequality follows by subtracting the diagonal product
$(w_i-z_i)(w_j-z_j)$. The slack in the second is
$t^2(\sqrt A X-Y/\sqrt A)^2$. Lemma 2.2 bounds the two products
of regularized distances at scales $1$ and $A$ with the same
$a=1/A$. Including the diagonal terms and taking square roots gives

$$
\prod_i |p(w_i)|
\le \left(tA^{n-1}\frac{1-A^{-n}}{1-A^{-1}}\right)^n
=(A^n-1)^n.
$$

For $t=0$ the product vanishes.

**Bears on.** This gives the product bound used in
[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/corollary_2_4|Corollary 2.4]]
for [[../wiki/problems/polynomials/E1039/_index|Problem 1039]].

**Read status.** Proof verified in the
[[../wiki/problems/polynomials/E1039/claims/evidence/verify/whole_claim/report|written review]]
with a passing [[../wiki/problems/polynomials/E1039/claims/evidence/verify/whole_claim/grade|independent grade]].
The review checks the coefficient identity and the boundary
maximization. Section 2 supplies a proof of the inequality that
the authors attribute to Bloom.
