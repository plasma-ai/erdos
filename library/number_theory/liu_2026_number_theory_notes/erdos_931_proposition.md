---
name: number_theory/liu_2026_number_theory_notes/erdos_931_proposition
title: Liu's proposition on equal-degree polynomials
desc: |
  Liu proves that two complex polynomials of equal degree and ordered
  leading coefficients must be affinely related if the preimages of two
  integer intervals differ by at most one point.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T06:06:37Z
---

***

**Proposition.** Peilin Liu,
[Power separation for disjoint blocks with equal prime divisors](https://github.com/peilinliu66-dev/number-theory-notes/blob/91db66fdde17e974c5cecf371941b7efee8b918a/Erdos-931-power-separation.md),
version 1, 13 December 2026, Section 2. The note and
[[number_theory/liu_2026_number_theory_notes/_index|collection]]
show no license for this work as read on 2026-12-20.

Take nonconstant $f,g\in\mathbb C[t]$ of equal degree with the leading
coefficient of $g$ divided by that of $f$ real and at least one. Let
$V,H$ be intervals of consecutive integers with respective sizes
$k\ge\ell\ge3$. If the sets $f^{-1}(V)$ and $g^{-1}(H)$ differ by at most
one point in total, ignoring multiplicity, Liu proves $g=af+b$ for
constants $a,b$. This addresses the one-pole case of
[[number_theory/liu_2026_number_theory_notes/erdos_931_power_separation|power separation]]
for [[../wiki/problems/diophantine_problems/E0931/_index|Problem 931]].

**Proof.** Write $d$ for the common degree and $a\ge1$ for the
leading ratio. Translate both grids to start at zero. Averaging
$g$ over a fibre of $f$ with multiplicities gives an affine function
of slope $a$. At least $k-1$ first-grid levels are fully matched.
In the nonaffine case $a(k-2)<\ell-1$, since equality would fix both
extreme fibres, with at least $d+1$ distinct points between them.
Hence $k=\ell$. One outer level must be incomplete, or the same
argument applies. Put it at zero by simultaneous reflection.

All reverse fibres are complete. The same endpoint test gives $a>1$.
Write $L=k-1$. In the monomial basis the reverse averaging operator
has trace $\sum_{j=0}^L a^{-j}$. Of at least $Ld+1$ distinct common
points, at most $d$ lie on the diagonal. The rest contribute at least
$1/d$ each off the diagonal, so the trace is at most $2-1/d$.
Since $1/a>(L-1)/L$, this forces $L=2$ and $8/5<a<2$.

The exceptional value is real by the affine first moment on the two
matched levels. Liu's quadratic weights are therefore nonnegative
where used. Summing them in both directions and allowing the diagonal
bonus gives

$$
54<4a^2-33a+113-18/a-18/a^2.
$$

The right side decreases on $[8/5,2]$ from $52.15875$, a contradiction.

**Read status.** Proof verified for §2 in the
[[../wiki/problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026. Liu credits Venkat, Lemma 5.4, for the first-moment
method. Liu gives the calculation in full and the review checks it.
The lemma itself was outside the reading.
