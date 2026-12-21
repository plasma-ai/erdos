---
name: analysis/rking00_2026_zeros_high_derivatives_quadratic_phase_entire_function/theorem
title: "Theorem: zeros of derivatives of an order-three series"
desc: |
  States that the nth derivative eventually has on the order of n^{2/3}
  distinct zeros in each fixed bounded open disk of positive radius.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

The
[[analysis/rking00_2026_zeros_high_derivatives_quadratic_phase_entire_function/_index|draft posted by Rking00]]
(p. 1, Theorem and (1)) sets

$$
f(z)=\sum_{k\ge0}\frac{\exp(2\pi i\sqrt2\,k^2)}{(k!)^{1/3}}z^k,\qquad
Z_n=\{z\in\mathbb C:f^{(n)}(z)=0\}.
$$

It claims that every nonempty open disk meets $Z_n$ for all sufficiently
large $n$. More precisely, for each $0<a<b<\infty$,

$$
\sup_{a\le |z|\le b}\operatorname{dist}(z,Z_n)=O_{a,b}(n^{-1/3}),
$$

and $|D\cap Z_n|\asymp_D n^{2/3}$ for each fixed bounded open disk $D$ of
positive radius, counting distinct points.

**Read status.** Claims checked against the statement on p. 1 of the
12 December 2026 draft. Selected proof steps were read. The proof was
not verified.

## Proof pointer

Sections 1–2 argue that a disk missing infinitely many $Z_n$ would give a
harmonic limit of normalized log moduli equal to $|z|$ on a smaller disk
away from zero. This contradicts $\Delta|z|=1/|z|$ there. Sections 3–5
treat the quantitative estimates separately by rescaling around a target.

**Bears on.** [[../wiki/problems/analysis/E0906/_index|Problem 906]].
The series has infinitely many nonzero coefficients.
