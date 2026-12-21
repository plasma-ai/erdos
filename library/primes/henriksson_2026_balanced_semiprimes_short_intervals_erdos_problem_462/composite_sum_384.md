---
name: primes/henriksson_2026_balanced_semiprimes_short_intervals_erdos_problem_462/composite_sum_384
title: "composite_sum_384 in Henriksson's Lean formalization"
desc: |
  States a lower bound of 14/9 for the sum over composites in the closed
  interval, with the Riemann hypothesis supplied in Lean.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

In
[[primes/henriksson_2026_balanced_semiprimes_short_intervals_erdos_problem_462/_index|Henriksson's development]],
`Erdos462Solution.lean`, `Erdos462Palomar.composite_sum_384`, the
only hypothesis is $x\ge96\cdot10^{36}$ for real $x$. The claimed
conclusion, with $p(n)$ the least prime factor, is

$$
\sum_{\substack{\lceil x\rceil\le n\le\lfloor x+384\sqrt x(\log x)^2\rfloor\\
n\ge2,\ n\ \mathrm{not\ prime}}}\frac{p(n)}{n}\ge\frac{14}{9}.
$$

## Proof pointer

`WithAlpoge.lean` applies
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the Riemann hypothesis]]
to obtain the local mean-square inequality of Chirre and Hagen at the
parameters used by the proof. The paired count of prime factors yields
the weight in the open interval. Including its endpoints preserves the
bound.

**Read status.** Claims checked on 20 December 2026. The registered
theorem and the application of `riemannHypothesis` were read. There was
no audit of the estimates or replay of the proof.

## Bears on

- [[../wiki/problems/primes/E0462/_index|Problem 462]] for real starting points.
