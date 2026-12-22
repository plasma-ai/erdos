---
name: irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/corollary_1_2
title: "Corollary 1.2 (v3): irrationality for sparse sequences"
desc: |
  Han Wang deduces that the sum of a_n over two to the power a_n is
  irrational for strictly increasing positive integers with a_n/n
  tending to infinity.
created: 2026-12-22T05:02:36Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** Han Wang, *Positive dyadic density for rational weighted
binary expansions*, [arXiv:2606.24972v3](https://arxiv.org/pdf/2606.24972v3),
17 July 2026, §1 on p. 2 and Corollary 1.2 with proof on p. 3.
The [[irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/_index|source card]]
identifies the editions.

## Statement

If $a_1<a_2<\cdots$ are positive integers and $a_n/n\to\infty$, then

$$
\sum_{n\ge1}\frac{a_n}{2^{a_n}}\notin\mathbb Q.
$$

## Proof

Let $S=\{a_1,a_2,\ldots\}$ and $A_S(x)=\#(S\cap[1,x])$. Strict increase
gives each element multiplicity one. The sum is bounded by
$\sum_{a\ge1}a2^{-a}=2$. For $x\ge a_1$ let $n=A_S(x)$. Then
$a_n\le x<a_{n+1}$ and $n\to\infty$ with $x$. Hence

$$
0\le\frac{A_S(x)}x\le\frac{n}{a_n}\longrightarrow0,\qquad
0\le\frac{A_S(2X)-A_S(X)}{X}\le2\frac{A_S(2X)}{2X}\longrightarrow0.
$$

A rational value with reduced denominator $Q$ would give a fixed
positive lower bound $c_Q$ for the second ratio on every sufficiently
large dyadic scale $X=2^L$ by
[[irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/theorem_1_1|Theorem 1.1]].
This is impossible.

**Read status.** Proof verified for Corollary 1.2 in v3. The
[[../wiki/problems/irrationality/E0260/claims/evidence/verify/whole_claim/report|review]]
and
[[../wiki/problems/irrationality/E0260/claims/evidence/verify/whole_claim/grade|grade]]
cover the theorem, its application to the sequence and the separate
block count. The conclusion assumes no growth condition on the
individual gaps.

## Bears on

- This answers [[../wiki/problems/irrationality/E0260/_index|Problem 260]]
  for the positive integer sequences specified in §1.
