---
name: polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_1_1
title: Theorem 1.1 on the sharp asymptotic inradius
desc: |
  The infimum $R_n$ of the inradius of $\{|p|<1\}$ for monic
  degree $n$ polynomials with zeros in the closed unit disk
  satisfies $nR_n\to\pi/2$, with $z^n-1$ asymptotically extremal.
created: 2026-12-22T04:58:33Z
updated: 2026-12-22T04:58:33Z
---

***

**Source.** YuJian Geng and Dong Qiu,
[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/_index|From log 2 to π/2: the sharp asymptotic inradius of polynomial lemniscates]],
v1, Theorem 1.1 on p. 2, §§3–7 on pp. 5–15, conclusion on p. 16.

**Statement.** Let $p$ be monic of degree $n\ge1$ with complex
zeros in the closed unit disk, counted with multiplicity. Write
$\rho(p)$ for the supremum of radii of open Euclidean disks in
$\{|p|<1\}$, with arbitrary centers, and $R_n$ for the infimum of
$\rho(p)$ over these polynomials. Then

$$
\lim_{n\to\infty}nR_n
=\lim_{n\to\infty}n\rho(z^n-1)=\frac{\pi}{2}.
$$

For every $\varepsilon>0$ there is $N_\varepsilon$ such that
$n\rho(p)\ge\pi/2-\varepsilon$ for all $n\ge N_\varepsilon$ and
all such $p$. This leaves open exact minimization in finite degree.
The bound without the loss fails at $n=1$, where $R_1=1$.

**Lower bound.** Suppose a sequence of degrees tends to infinity
with $n\rho(p_n)\to L<\pi/2$. Fix $C$ bounding these scaled radii
and put $q=C/n$. The variance disk of Lemma 3.1 gives
$\sum_j(1-|z_j|^2)\le C^2/n$ for the roots of $p_n$. For the
Harnack contraction of Lemma 3.2 take a point with $|p_n|\ge1$
at distance less than $q+\eta$, then let $\eta$ decrease to zero.
Every disk of radius greater than $q$ has such a point.

Iteration and Cauchy's estimate give exponential radial concentration
and small low reciprocal moments in Propositions 3.3–3.4. Removing the
first $\lfloor n/(24C)\rfloor$ terms of the normalized logarithmic
derivative leaves a high-order zero. Schwarz's estimate and radial
integration give the uniform logarithmic bound (4.3).

Choose $\xi_n$ in the direction of the first zero and a unit scalar
$\omega_n$ making $\omega_n p_n(0)>0$, possible for large $n$.
In the coordinate

$$
Q_n(w)=\omega_n p_n(\xi_n e^{w/n})
$$

the shifted comparisons (5.3)–(5.4) accommodate zeros strictly
inside the unit circle. Propositions 5.2–5.3 yield an entire
subsequential limit $F$ with $F(0)=0$, full strip bounds (5.6),
uniform exponential approach to $1$ on the left (5.7) and the
modulus reflection identity (5.11). The application on p. 15
uses (5.6) from Proposition 5.2 along with the listed equations.

Fix $L<r<\pi/2$.
[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/theorem_6_2|Theorem 6.2]]
gives a closed disk of radius $r$ in $\{|F|<1\}$. On this fixed
disk $\psi_n(w)=n\log(1+w/n)$ converges uniformly to $w$. Thus
$Q_n\circ\psi_n\to F$ uniformly along the subsequence, preserving
the strict margin for large $n$. Since
$Q_n(\psi_n(w))=\omega_n p_n(\xi_n(1+w/n))$, Lemma 5.4 gives a
disk of radius exactly $r/n$ for $p_n$, contradicting the limit $L$.

**Sharpness.** Every disk in $\{|z^n-1|<1\}$ lies in one lobe.
After a rotation by an $n$th root of unity its points
$z=s e^{i\theta}$ satisfy $s>0$, $|\theta|<\pi/(2n)$ and
$s^n<2\cos(n\theta)$. The boundary height to the power $n$ on
the upper half is $2\cos(n\theta)\sin^n\theta$, maximized at
$\alpha_n=\pi/(2(n+1))$. Vertical projection gives

$$
R_n\le\rho(z^n-1)\le H_n=(2\sin\alpha_n)^{1/n}\sin\alpha_n.
$$

Since $nH_n\to\pi/2$, both limits follow.

**Bears on.** This answers the asymptotic question in
[[../wiki/problems/polynomials/E1039/_index|Problem 1039]].
[[polynomials/geng_qiu_2026_log_2_pi_2_sharp_asymptotic_inradius_polynomial_lemniscates/corollary_2_4|Corollary 2.4]]
gives a separate explicit bound in every degree.

**Read status.** Proof verified in the
[[../wiki/problems/polynomials/E1039/claims/evidence/verify/whole_claim/report|written review]]
with a passing [[../wiki/problems/polynomials/E1039/claims/evidence/verify/whole_claim/grade|independent grade]].
The review checks uniformity in the zeros, the order of the two
limits and the model obstruction. It assumes no minimizing polynomial
and gives no formalized evidence.
