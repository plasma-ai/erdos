---
name: factorials_binomials/elias_2026_erdos_problem_396/bounty_target
title: Elias's Bounty.target
desc: |
  The reported Lean target affirms divisibility of the central binomial
  coefficient by a descending factorial of arbitrary prescribed length.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.** [[factorials_binomials/elias_2026_erdos_problem_396/_index|Elias]],
[Conjectures.io result](https://conjectures.io/results/ffdec10d-9647-4cb7-a69b-ace4ac5032b5),
Formal statement and Verification report, `Bounty.target`.

**Statement.** For every nonnegative integer $k$ there exists a nonnegative
integer $n$ such that

$$
\prod_{i=0}^k(n-i)\mid\binom{2n}{n}.
$$

The task fixes the affirmative answer by putting `True` on the left of an
equivalence. Its descending factorial has length $k+1$. For $n\le k$ that
factorial is zero, so any witness has $n>k$.

**Proof pointer.** The review describes a choice of consecutive integers
with individual divisibilities and a small-prime congruence. The opening of
`Main.lean` names `exists_rowGood_block` as the common existence theorem
and `carry396_of_input` as the reduction to an input supplied by
`e396_carry_all`.

**Read status.** Claims checked against the displayed target, task statement,
review and source header on 2026-12-20. The preview does not show the final
declaration, and the full proof was not read or replayed here.

**Bears on.**
[[../wiki/problems/factorials_binomials/E0396/_index|Problem 396]],
the full existence statement.
