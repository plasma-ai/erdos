---
name: analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target
title: Jordan's target for Erdős Problem 517
desc: |
  Jordan claims that an entire series with Fabry gaps takes every complex
  value infinitely often, with no restriction on the order of the function.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** Jordan, *Fabry gaps and finite fibres of entire functions*,
[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/_index|Conjectures.io]],
[record for Problem 517](https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c),
certified 16 December 2026.
[Solution.lean](https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c/solution/download),
lines 9040–9043, `target`. The site gives the full name `Bounty.target`.

**Statement.** Let $n:\mathbb N\to\mathbb N$ be strictly increasing with
$n_k/k\to\infty$, and let $a_k\in\mathbb C\setminus\{0\}$ for every
$k\ge0$. Suppose that for every $z\in\mathbb C$ the series
$\sum_{k\ge0}a_k z^{n_k}$ sums to $f(z)$. For every $w\in\mathbb C$, the
set $\{z:f(z)=w\}$ is infinite.

**Proof pointer.** In `Fabry517`, `reduce_finite_fibre` (line 516) factors
$f-w$ as $P\exp(g)$ under the contrary assumption, with $P$ a nonzero
polynomial and $g$ entire with infinitely many nonzero Taylor coefficients.
The Fabry condition bounds the count of significant coefficients of the
product. The descent in `infinite_fibres_of_descent` (lines 1110–1138)
retains a fixed nonzero coefficient of $g$ while reducing the growth of
successive subseries, contradicting the lower bound from that coefficient.
The input `descent_principle` is supplied at lines 9033–9034 by
`descent_of_windows` and `window_principle`.

**Read status.** Claims checked on 2026-12-20 against the displayed target,
the file's final theorem and the hypotheses of `infinite_fibres_of_descent`.
The definition `HasFabryGaps` was read in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjecturesForMathlib/Analysis/HasGaps.lean).
Selected proof steps were read. The task bundle was not inspected and the
proof was not checked or replayed here.

## Bears on

- [[../wiki/problems/analysis/E0517/_index|Problem 517]] asks exactly this
  after shifting the index to start at one.
