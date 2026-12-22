---
name: polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_1
title: Theorem 1.1 on the upper and lower envelopes
desc: |
  Høystad proves a deterministic positive lower limit on the explicit
  scale $\sqrt n\exp(-(3\pi^2/4)^{1/3}(\log\log n)^{1/3})$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T03:05:59Z
---

***

**Source.**
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/_index|Høystad]],
v1.1.0, `paper/erdos524_theta1.pdf`, pp. 1–3, (2) and Theorem 1.1.
In `Erdos/Problem524/Final.lean` see `erdos524_theta1_bounds`,
`erdos524_exactConstant` and `erdos524` in the namespace `Erdos.Problem524`.

## Statement

Write $b_k(t)$ for the $k$th binary digit of $t\in(0,1)$, taking the
terminating expansion for dyadic rationals, and set

$$
M_n(t)=\max_{x\in[-1,1]}\left|\sum_{k=1}^n(-1)^{b_k(t)}x^k\right|,
\qquad a_*=(3\pi^2/4)^{1/3},\qquad
\psi(n)=\sqrt n\exp(-a_*(\log\log n)^{1/3}).
$$

There are constants $0<c\le K_*\le C<\infty$
such that for Lebesgue-almost every $t$, simultaneously,

$$
\limsup_n\frac{M_n(t)}{\sqrt{2n\log\log n}}=1,\qquad
\liminf_n\frac{M_n(t)}{\psi(n)}=K_*,\qquad
\liminf_n\frac{\log(M_n(t)/\sqrt n)}{(\log\log n)^{1/3}}=-a_*.
$$

On that same set, $M_n(t)\ge c\psi(n)$ eventually and
$M_n(t)\le C\psi(n)$ infinitely often.

**Proof pointer.** Section 5 transfers the estimates of
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_2|Theorem 1.2]]
to signs by a fourth-order Lindeberg comparison. Borel–Cantelli arguments
give two bounds for the lower limit. Changing finitely many signs changes
$M_n$ by a bounded amount, so the proof applies Kolmogorov's zero–one law
to obtain a deterministic value. The upper envelope uses Abel summation
and the law of the iterated logarithm for the ordinary and alternating walks.

**Read status.** Proof verified for all the displayed conclusions.
Plasma AI rebuilt the Lean `v4.35.0` source on 2026-12-22. Comparator
accepted the solution and the
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence/verify/replay_receipt|kernel replay]]
checked all nine registered targets. The
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence/verify/statement_fidelity/grade|graded statement review]]
confirms that `erdos524_exactConstant` fixes $K_*$ before the choice of
$t$. Intersecting its full-measure set with those of
`erdos524_theta1_bounds` and `erdos524_lowerEnvelope` gives all three
limits and both frequency bounds together. The printed statement and
selected proof steps, including those in `ExactConstant.lean`, were read.

## Bears on

- [[../wiki/problems/polynomials/E0524/_index|Problem 524]] uses these
  same signs and starting index. The middle limit refines the
  logarithmic estimate by controlling the multiplicative factor.
