---
name: analysis/price_2026_everywhere_unbounded_lagrange_arrays/erdos_671
title: Erdos671.erdos_671
desc: |
  Price's file claims an array of interpolation points with Lebesgue
  functions unbounded at each point, yet for each continuous function
  all its interpolants converge to it at some point.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[analysis/price_2026_everywhere_unbounded_lagrange_arrays/_index|Price's Lean file]],
`Erdos671.public.lean`, lines 371–378 and 438–458 for the definitions,
[lines 2813–2824](https://github.com/umaia1234/agentic-conjectures/blob/1e29723fee8bad1066f276c37ca022c4454937df/problems/erdos-671/upstream/Erdos671.public.lean#L2813-L2824)
for `Erdos671.erdos_671`.

**Statement.** There is a triangular array with $n$ distinct points of
$[-1,1]$ in row $n$ for each $n\ge1$. Let $p_i^n$ be the fundamental
Lagrange polynomials in row $n$, $L_n f$ its interpolation polynomial and
$\lambda_n=\sum_i|p_i^n|$. For every $x\in[-1,1]$, every real $A$ and
every $N$, some $n\ge N$ has $\lambda_n(x)\ge A$. For every continuous
$f:[-1,1]\to\mathbb R$ there is an $x$ in that interval with both this
unboundedness and $L_n f(x)\to f(x)$ along the whole sequence.

**Proof pointer.** At stage $k$ a pair among $k^3+1$ samples has close
$f$-values (`exists_pair_abs_sub_le`). These choices select nested
intervals and a common point. In `arrayRow_converges_at_selectedPoint`
the selected rows have error tending to zero. For the other late rows the
Lebesgue function at this point is at most two, allowing uniform polynomial
approximation. The separate `array_lebesgue_unbounded_oneBased` gives the
unboundedness for every point.

**Read status.** Claims checked on 2026-12-20. The definitions,
construction summary, sample bound and final convergence argument were
read. The proof was not independently verified or built here.

## Bears on

- [[../wiki/problems/analysis/E0671/_index|Problem 671]] asks first for
  unboundedness at the chosen convergence point and then everywhere.
  The same array is claimed for both.
