---
name: divisors/pommeret_pauzner_2026_erdos_problem_872_part_ii/l_upper_bound
title: Erdos872.L_upper_bound
desc: |
  The formalization claims a saving of at least the integer part of n/48
  over the static upper bound for the primitive set game, for every
  integer $n\ge48$ with Prolonger first.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/pommeret_pauzner_2026_erdos_problem_872_part_ii/_index|Pommeret and Pauzner]],
`FormalConjectures/ErdosProblems/872.lean`, lines 1123–1138.

**Statement.** With Prolonger first, let $L(n)$ be the minimax number
of moves in [[../wiki/problems/divisors/E0872/_index|Problem 872]].
The file claims that for every integer $n\ge48$,

$$
L(n)+\lfloor n/48\rfloor\le n-\lfloor n/2\rfloor.
$$

**Proof pointer.** Shortener takes an odd number in $(n/4,n/3]$ when
one is legal. The proof uses `exists_crespecting_ge_gameValueAux` to
find a terminal play respecting this rule with length at least the
minimax value. It applies `main_theorem_asymptotic` to that play.
Specializing to multiples of 48 would contradict the proposed second
threshold with $\epsilon=1/48$.

**Read status.** Claims checked on 2026-12-20. The strategy definition,
comparison statement and final deduction were read. No build or proof
verification was made here.
