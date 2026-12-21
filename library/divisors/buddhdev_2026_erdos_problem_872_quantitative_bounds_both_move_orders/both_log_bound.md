---
name: divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/both_log_bound
title: Erdos872.both_log_bound
desc: |
  The Lean development claims that a common constant times
  $n/(1+\log n)^{1/5000}$ bounds both minimax lengths for every n.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/_index|Buddhdev]],
`Challenge.lean`, `Erdos872.both_log_bound`. The archive gives the proof
in `erdos-872/order-run/audit-63/lean/Power/Upper.lean`, lines 33–38.

**Statement.** In the primitive set game on $\{2,\ldots,n\}$, write
$L_P(n)$ for the minimax length with Prolonger first and $L_S(n)$
for that with Shortener first. The declaration claims a real $C$ such
that for every natural number $n$,

$$
\max\{L_P(n),L_S(n)\}\le\frac{Cn}{(1+\log n)^{1/5000}}.
$$

Here Lean sets $\log 0=0$. Thus each length would eventually be at most
$n/(\log n)^{1/10000}$, and neither could have a positive linear lower
bound.

**Proof pointer.** The archive applies `Elementary.game_rate` to
`Elementary.elementary_cover`, a covering estimate derived from bounds
on sums over primes. The two game definitions change only the initial
maximizing or minimizing turn. The registry's provenance credits Mira
Leung's formal-conjectures revision for parts of the game recursion
and arithmetic.

**Read status.** Claims checked on 2026-12-20 against the game definitions,
the registered theorem template and the final deduction in the archive.
The registered solution was not built or replayed here.
