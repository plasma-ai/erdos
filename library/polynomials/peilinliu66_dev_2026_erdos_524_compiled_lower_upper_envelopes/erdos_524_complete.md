---
name: polynomials/peilinliu66_dev_2026_erdos_524_compiled_lower_upper_envelopes/erdos_524_complete
title: Erdos524.erdos_524_complete
desc: |
  The Lean theorem states the upper and logarithmic lower envelopes and a
  lower limit of one in an inverse Gaussian probability normalization.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[polynomials/peilinliu66_dev_2026_erdos_524_compiled_lower_upper_envelopes/_index|peilinliu66-dev]],
[Erdos524/Main.lean](https://github.com/peilinliu66-dev/jsp-000420-lean/blob/caa199faed2183ab434e352661f527e6ba984bca/Erdos524/Main.lean),
`erdos_524_complete`. The sign space is defined in
`RandomPolynomialModel.lean` and `SignGaussianMoments.lean`.

## Statement

Let $\omega_j$ be independent uniform signs and set
$U_n=\max_{|x|\le1}|\sum_{j=0}^n\omega_jx^j|$ for real $x$. For $\delta>0$
let $F(\delta)$ be the infimum over all nonempty finite lists $u_i\ge0$
of the probability that $|Z_i|\le\delta$ for every $i$, where $Z$ is a
centered Gaussian vector with covariance

$$
\mathbb E Z_iZ_j=\int_0^1e^{-(u_i+u_j)s}\,ds.
$$

The theorem states that almost surely

$$
\liminf_n\frac{U_n}{\sqrt n\,F^{-1}(1/\sqrt{\log n})}=1,\qquad
\liminf_n\frac{\log(U_n/\sqrt n)}{(\log\log n)^{1/3}}
=-\left(\frac{3\pi^2}{4}\right)^{1/3},\qquad
\limsup_n\frac{U_n}{\sqrt{n\log\log n}}=\sqrt2.
$$

**Proof pointer.** The final step combines the inverse normalization in
`erdos_524_inverse_refinement` with the two limits in `erdos_524`. The latter
combines `LogarithmicLiminf.ae_constant_logarithmic_liminf` with
`ConstantTermUpperEnvelope.ae_constant_explicit_upper_limsup_sqrt_two`.
The inverse is defined through `FiniteSmallBallEnvelope.lean` and
`FiniteSmallBallInverse.lean`.

**Read status.** Claims checked. The model, main statements and selected
proof steps were read. No proof was verified here.

## Bears on

- [[../wiki/problems/polynomials/E0524/_index|Problem 524]] uses the
  binary digits of a uniformly distributed point and starts the sum at
  index one. Those digits give independent uniform signs, and adding the
  constant term changes the maximum by at most one. The Lean theorem
  states the limits on the product space directly.
