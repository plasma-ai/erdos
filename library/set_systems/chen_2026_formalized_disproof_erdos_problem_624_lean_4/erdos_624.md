---
name: set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/erdos_624
title: Chen's formalization of the unrestricted disproof
desc: |
  The theorem states that $H(n)-\log_2 n$ does not tend to infinity,
  using $H(2^{8k})\le8k+31$ for $k\ge30$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/_index|Chen]],
`Solution.lean`, `Erdos624Challenge.erdos_624`, and
`Erdos624/RepairAndMain.lean`, `H_pow_two_le`.

**Statement.** For $n>0$, let $H(n)$ be the least $m$ for which some
map from all subsets of an $n$-set to its points takes every value on the
subsets of each set of size at least $m$. Chen claims that for every
integer $k\ge30$, $H(2^{8k})\le8k+31$, so that $H(n)-\log_2 n$ does
not tend to infinity.

**Proof pointer.** The README describes a coloring on the square of the
field of order $2^{4k}$, then an assignment on sets of size $8k+26$
to supply missing colors. `existsEventuallySurjective_pow_two` transports
the coloring to the finite ordinal. `not_erdos_624` uses the bound to
contradict an eventual gap of at least $32$.

**Read status.** Claims checked in the named declarations. Only the
final proof steps and the README outline were read. No replay here.

## Bears on

- [[../wiki/problems/set_systems/E0624/_index|Problem 624]].
  This treats unrestricted maps on all
  subsets, as in the Statement.
