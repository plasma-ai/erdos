---
name: divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/growing_rank_lower
title: OrderAudit.growing_rank_lower and short_growing_rank_lower
desc: |
  Buddhdev claims lower bounds for either starting player that exceed
  every fixed multiple of $n(\log\log n)^k/\log n$ for every fixed
  natural number $k$, eventually.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/_index|Buddhdev]],
`Challenge.lean`, `OrderAudit.growing_rank_lower` and
`OrderAudit.short_growing_rank_lower`. See the corresponding pair in
`erdos-872/order-run/audit-63/Lower.lean`, lines 454–464 of the archive.

**Statement.** Put $H=\log\log n$ and let $L_i(n)$ denote the minimax
length with player $i$ starting. The source claims that for all
sufficiently large $n$,

$$
L_i(n)\ge\frac{n}{\log n}
\exp\left(\log H\left(\frac{\log\log H}{\log 2}-D_i\right)\right),
$$

where $D_i=10$ for Prolonger and $D_i=12$ for Shortener. In particular
the factor multiplying $n/\log n$ would eventually exceed $A H^k$ for
every fixed $k\in\mathbb N$ and $A>0$.

**Proof pointer.** The file estimates weighted sums over the upper half
of the board. Its last two proofs specialize `growing_rank` to the
respective uniform lower bounds, with the choice of rank depending
on $n$.

**Read status.** Claims checked on 2026-12-20 in the registered templates
and the archived declarations. The final specializations were read.
No proof was built or independently verified here.
