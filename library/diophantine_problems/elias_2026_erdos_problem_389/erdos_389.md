---
name: diophantine_problems/elias_2026_erdos_problem_389/erdos_389
title: "Conjectures.io formal target for Problem 389"
desc: |
  The Lean submission credited to Elias claims that from every positive
  starting point some block of consecutive integers has product dividing
  that of the next block of the same positive length.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Formal statement.** In the
[[diophantine_problems/elias_2026_erdos_problem_389/_index|record]],
the target corresponding to `Erdos389.erdos_389` states that for each
integer $n\ge1$ there is an integer $k\ge1$ such that

$$
\prod_{i=0}^{k-1}(n+i)\ \mid\ \prod_{i=0}^{k-1}(n+k+i).
$$

The lower bound on $k$ excludes empty products.

**Proof pointer.** The review describes a reduction to blocks of consecutive
integers $m$ for which $m$ divides the central binomial coefficient
$\binom{2m}{m}$. The opening of `Main.lean` identifies
`exists_rowGood_block` as the common existence theorem for Problems 389
and 396. It names `carry389_of_input` as the reduction and
`e396_carry_all` as the proof of the carry condition.

**Read status.** Claims checked. The result page's formal statement was
compared with the problem on 2026-12-20. The preview stops at line 500,
before the final theorem. No proof was rebuilt or replayed here.
