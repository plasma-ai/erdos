---
name: polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_6_2
title: Theorem 6.2 on exponential limits and strict sublevel disks
desc: |
  Under a strip bound, uniform exponential decay on the left and
  a modulus reflection identity, the strict sublevel set of an
  entire function contains closed disks of every radius below $\pi/2$.
created: 2026-12-22T04:58:33Z
updated: 2026-12-22T04:58:33Z
---

***

**Source.** YuJian Geng and Dong Qiu,
[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/_index|From log 2 to π/2: the sharp asymptotic inradius of polynomial lemniscates]],
v1, §6, Theorem 6.2, pp. 13–14, using Lemma 6.1 on pp. 12–13.

**Statement.** Suppose $F$ is entire, $F\not\equiv1$ and $F$ is
bounded on each full strip $|\Re w|\le R$. For some $K_0,\delta>0$
suppose $|F(x+iy)-1|\le K_0 e^{\delta x}$ for all sufficiently
negative $x$, uniformly in $y$. Assume also that for all real $x,y$,

$$
|F(x+iy)|=e^x|F(-x+iy)|.
$$

Then for each $0\le r<\pi/2$ some closed disk of radius $r$ lies
in $\{|F|<1\}$.

**Proof.** Put $h=F-1$ and $M(x)=\sup_y|h(x+iy)|$. This is positive
by the identity theorem and finite by the strip bounds. Three-lines
gives convexity of $\phi=\log M$. The left estimate gives
$\phi(x)\le\delta x+O(1)$ at $-\infty$. Reflection gives
$\phi(x)\le x+O(1)$ at $+\infty$. Comparing secants bounds every
slope between $\delta$ and $1$. At the left end, for fixed $t$,
$\phi(x+t)-\phi(x)\to\lambda t$ with $\delta\le\lambda\le1$.

Choose $x_j\to-\infty$ and heights $y_j$ with
$|h(x_j+iy_j)|/M(x_j)\to1$. The functions

$$
H_j(w)=\frac{h(x_j+iy_j+w)}{M(x_j)}
$$

are locally bounded by the secant estimates. A locally uniform
subsequential limit satisfies $|H(0)|=1$ and
$|H(w)|\le e^{\lambda\Re w}$. Thus $e^{-\lambda w}H(w)$ is a
constant of modulus one. An imaginary translation makes the
translated limit $-e^{\lambda w}$. On $|w|\le r$ its real part is
at most $-e^{-\lambda r}\cos(\lambda r)<0$. For large $j$ this
strict sign persists, and the linear term in $|1+M(x_j)H_j|^2$
dominates the quadratic term on the translated disk.

**Bears on.** [[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_1_1|Theorem 1.1]]
uses one such disk at each fixed radius for
[[../wiki/problems/polynomials/E1039/_index|Problem 1039]].
The endpoint is excluded. For $F(w)=1-e^w$ the condition is
$e^x<2\cos y$, which precludes a closed disk of radius $\pi/2$.

**Read status.** Proof verified in the
[[../wiki/problems/polynomials/E1039/claims/evidence/verify/whole_claim/report|written review]]
with a passing [[../wiki/problems/polynomials/E1039/claims/evidence/verify/whole_claim/grade|independent grade]].
The report gives a function satisfying all the hypotheses for which
the line suprema of $|F-1|$ are never attained. The relative
approximation above avoids that assumption.
