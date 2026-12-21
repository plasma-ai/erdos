---
name: divisors/buddhdev_2026_divisor_antichain_game_guaranteed_length/theorem
title: Theorem
desc: |
  The manuscript claims that the game with Prolonger first has minimax
  length $o(n)$ by bounding it through games with extra opening moves.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/buddhdev_2026_divisor_antichain_game_guaranteed_length/_index|Buddhdev]],
`erdos-872/researcher-R179-lean-verified-manuscript.md`, opening
theorem in Zenodo 25266061.

**Statement.** For $n\ge2$, players alternately choose integers from
$\{2,\ldots,n\}$, keeping all choices incomparable by divisibility.
Prolonger starts and maximizes the number of moves before no legal
integer remains. Shortener minimizes that number. The manuscript claims
that the value $L(n)$ of this game satisfies $L(n)/n\to0$.

**Proof pointer.** Section 1 gives Prolonger up to $b$ opening moves and
an ally who can erase sets closed upwards under divisibility. The proof
outline groups integers into sets of multiples of suitable divisors.
It compares play in such a set with play on a smaller board with one
extra opening move. The proposed upper limits $c_b$ of the normalized
values satisfy $c_b\le c_{b+1}/2$, which would force $c_1=0$.

**Read status.** Claims checked against the opening theorem on 2026-12-20.
The overview and start of Section 1 were read. The argument was not
verified here.
