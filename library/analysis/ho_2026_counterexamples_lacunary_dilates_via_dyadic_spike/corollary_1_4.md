---
name: analysis/ho_2026_counterexamples_lacunary_dilates_via_dyadic_spike/corollary_1_4
title: Ho's counterexample for every triple-logarithmic exponent
desc: |
  Ho gives a mean-zero function with a small Fourier tail whose averages
  along a lacunary sequence have infinite limit superior almost everywhere.
created: 2026-12-20T02:36:57Z
updated: 2026-12-20T02:36:57Z
---

***

**Source.** Boon Suan Ho,
[[analysis/ho_2026_counterexamples_lacunary_dilates_via_dyadic_spike/_index|Counterexamples for lacunary dilates via dyadic spike blocks]],
[arXiv:2604.18535v2](https://arxiv.org/abs/2604.18535v2), 21 April 2026,
Corollary 1.4 (p. 4).

**Statement.** For each $C>0$ there are a real mean-zero function $f$ on
$\mathbb T$ belonging to $L^p$ for every $1\le p<\infty$ and an integer
sequence with $n_{j+1}/n_j\ge 2$ such that the Fourier partial sums satisfy
$\|f-S_N f\|_2\ll(\log\log\log N)^{-C}$ for all sufficiently large $N$,
yet for almost every $x$,

$$
\limsup_{N\to\infty}\frac1N\sum_{j\le N}f(n_jx)=+\infty.
$$

**Proof pointer.** In Section 6 (p. 20) Ho compares the tail bound
$(\log\log N)^{-1/2}$ from Theorem 1.1 with $(\log\log\log N)^{-C}$.
Their ratio tends to zero for every fixed $C>0$.

**Read status.** The statement and its deduction from Theorem 1.1 were
checked in the second version on 2026-12-20. The source card describes
the separate inspection of the construction.

## Bears on

- [[../wiki/problems/analysis/E0996/_index|Problem 996]] asks whether
  some absolute $C$ forces convergence almost everywhere.
