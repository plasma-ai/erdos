---
name: arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/corollary_1
title: "Corollary 1: iterated-logarithm exponent 1/4 for extended Rademacher sums"
desc: |
  Atherfold's corollary that, with Gou and Xu's lower bound, the largest
  values of the completely multiplicative Rademacher partial sums have
  iterated-logarithm exponent exactly 1/4 almost surely.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

Let $g$ be an extended Rademacher random multiplicative function, as in
[[arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/theorem_1|Theorem 1]].
**Corollary 1** (p. 3). Almost surely

$$
\limsup_{x\to\infty}
\frac{\log\left(1+\left|\sum_{n\le x}g(n)\right|/\sqrt x\right)}{\log\log\log x}
=\frac14 .
$$

The corollary states the same for the weighted squarefree sums
$\sum_{n\le x}f(n)/\sqrt n$, with $|\sum_{n\le x}f(n)/\sqrt n|$ in place of
$|\sum_{n\le x}g(n)|/\sqrt x$.

**Source.** C. Atherfold, *Two almost sure upper bounds for sums of random
multiplicative functions*, arXiv:2611.24847v1 (18 November 2026), Corollary 1
and its proof on p. 3; unrefereed.

**Read status.** Claims checked: the statement and its short proof were read on
the page image of p. 3. The two inputs are themselves unrefereed and only their
statements were read. Nothing here is independently reviewed.

## Proof pointer

The upper half is Theorem 1. For the lower half the paper applies Gou and Xu's
Theorem 1.1 (arXiv:2609.12940) with $V(x)=(\log\log x)^\delta$, $0<\delta<1/4$,
which gives arbitrarily large $x$ with
$|\sum_{n\le x}g(n)|/\sqrt x\ge(\log\log x)^{1/4-\delta}$ almost surely, and
lets $\delta$ run through the sequence $2^{-n-2}$.

## Dependencies

- [[arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/theorem_1|Theorem 1]]
  of this paper, for the upper half.
- [[arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative/theorem_1_1|Gou and Xu, Theorem 1.1]],
  for the lower half.

## Bears on

- [[../wiki/problems/arithmetic_functions/E1144/_index|Problem 1144]]: places
  the largest values of $|S(x)|$ at $\sqrt x(\log\log x)^{1/4+o(1)}$,
  conditional on the two unrefereed inputs; the question itself is answered by
  the lower half alone.
