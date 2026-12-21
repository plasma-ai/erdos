---
name: analysis/koch_2026_sharp_growth_lacunary_dilate_sums_erdos_problem_995/theorem_1
title: "Theorem 1: sharp growth with prescribed ratio bounds"
desc: |
  Koch claims that every smaller normalization gives two-sided divergence
  for some centered $L^p$ function and some sequence with prescribed upper
  and lower bounds on consecutive ratios.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** Fix $1<p<\infty$ and give $\mathbb T=\mathbb R/\mathbb Z$
normalized Lebesgue measure. Koch claims the following.

1. For any $f\in L^p(\mathbb T)$ and any sequence of positive integers
   $(n_j)$, $\sum_{j=1}^N |f(n_jx)|=o(N(\log N)^{1/p})$ almost everywhere.
2. Given $1<\lambda<\Lambda<\infty$ and a positive function
   $r(N)=o((\log N)^{1/p})$, there are a real mean-zero
   $f\in L^p(\mathbb T)$ and positive integers $(n_j)$ satisfying
   $\lambda\le n_{j+1}/n_j\le\Lambda$ at every step for which
   $\sum_{j=1}^N f(n_jx)/(Nr(N))$ has limsup $+\infty$ and liminf
   $-\infty$ almost everywhere.

**Source.**
[[analysis/koch_2026_sharp_growth_lacunary_dilate_sums_erdos_problem_995/_index|Koch]],
Zenodo version 2.0, Theorem 1, p. 1.

**Proof.** Section 2 truncates at dyadic lengths, then applies Markov's
inequality and Borel--Cantelli. Sections 3--4 construct blocks within the
ratio bounds and use the zero-one law for binary tail events to obtain
infinitely many successful stages of each parity.

**Read status.** Claims checked. Both parts were read on the print on
2026-12-20, with the upper argument and the beginning and end of the
lower construction. The proof was not verified.

**Bears on.** At $p=2$ the second part would give examples for
[[../wiki/problems/discrepancy/E0995/_index|Problem 995]] with bounded
successive ratios, even when the allowed interval is arbitrarily short.
