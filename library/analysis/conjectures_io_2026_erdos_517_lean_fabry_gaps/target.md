---
name: analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target
title: Jordan's target for Erdős Problem 517
desc: |
  Jordan proves that an entire series with Fabry gaps takes every complex
  value infinitely often, with no restriction on the order of the function.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T03:53:47Z
---

***

**Source.** Jordan, *Fabry gaps and finite fibres of entire functions*,
[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/_index|Conjectures.io]],
[record for Problem 517](https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c),
certified 16 December 2026.
[Main.lean](https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c/solution/download),
lines 9040–9043, `target`. The task wrapper gives the full name
`Bounty.target` in `Solution.lean`.

**Statement.** Let $n:\mathbb N\to\mathbb N$ be strictly increasing with
$n_k/k\to\infty$, and let $a_k\in\mathbb C\setminus\{0\}$ for every
$k\ge0$. Suppose that for every $z\in\mathbb C$ the series
$\sum_{k\ge0}a_k z^{n_k}$ sums to $f(z)$. For every $w\in\mathbb C$, the
set $\{z:f(z)=w\}$ is infinite.

**Proof pointer.** In `Fabry517`, `reduce_finite_fibre` (line 516) factors
$f-w$ as $P\exp(g)$ under the contrary assumption, with $P$ a nonzero
polynomial and $g$ entire with infinitely many nonzero Taylor coefficients.
The Fabry condition bounds the count of significant coefficients of the
product. In `infinite_fibres_of_descent` (lines 1110–1138) the argument
fixes a sufficiently large $k$ with nonzero coefficient in $g$. Each
step drops terms of degree divisible by a suitable $d>k$, retaining the
coefficient of degree $k$. At a controlled radius the integer part of
the logarithm of the maximum modulus of the subseries strictly decreases.
The retained coefficient keeps this integer nonnegative. The input
`descent_principle` is supplied at lines 9033–9034 by `descent_of_windows`
and `window_principle`.

**Read status.** Proof verified for `Bounty.target`. On 2026-12-22
Plasma AI rebuilt the submission on Lean `v4.35.0-rc2`. Comparator accepted
the target against the
[independent challenge](evidence/assets/comparator/Challenge.lean)
and the
[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/replay_receipt|kernel replay]]
checked its full dependency closure. The
[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers the Statement above, including strict increase,
the shift of indices and the equivalence of ordinary convergence
everywhere with the `HasSum` hypothesis. The check did not include
the separate Fejér declaration in formal-conjectures.

## Bears on

- [[../wiki/problems/analysis/E0517/_index|Problem 517]] asks exactly this
  for the nonzero terms of the Taylor series after shifting the index
  to start at one. Repeated powers that cancel are outside the theorem.
