---
name: divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/erdos18_alpha5
title: Erdos18.erdos18_alpha5
desc: |
  For every $n\ge2$, vinnor proves that $O((\log n)^5)$ distinct
  divisors of $n!$ suffice to represent any integer from $1$ to $n!$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T04:33:25Z
---

***

**Source.**
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/_index|vinnor]],
[`MainTheorem.lean` of 26 November 2026](https://github.com/vinnor/erdos-18/blob/71899487b58ae7dd3d17b23a9a11945b5c2761f5/erdos18_lean/Erdos18/MainTheorem.lean),
`Erdos18.erdos18_alpha5`. Release 1.0.0 contains the same file at
`erdos18_lean/Erdos18/MainTheorem.lean`, with the statement at
lines 1259–1262.

**Statement.** There is a real constant $C$ such that for every
integer $n\ge2$ and every integer $1\le t\le n!$ there is a finite
set $S$ of positive divisors of $n!$ with

$$
\sum_{d\in S}d=t,\qquad |S|\le C(\log n)^5.
$$

The logarithm is natural. Taking $n=2$ and $t=1$ forces $C>0$.

**Proof pointer.** The singleton $\{n!\}$ handles $t=n!$.
For $t<n!$ and $n<64$ the proof uses `practical_factorial`.
For $n\ge64$ the decomposition `mixed_radix_stage1` uses $O(\log n)$
digits. The proof applies `lemma4_carry_recursion` to represent each
digit with $O((\log n)^4)$ summands and `stage2_tail_recursion`
to represent the final quotient.

**Read status.** Proof verified for `Erdos18.erdos18_alpha5`. The
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 used release 1.0.0. The
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day confirms that one constant works for all $n$ and $t$
and that $S$ may depend on both.

**Bears on.** This proves $h(n!)\ll(\log n)^5$, answering all three
questions of [[../wiki/problems/divisors/E0018/_index|Problem 18]].
For all sufficiently large $n$ it gives $h(n!)<(\log n)^6$ and
$h(n!)<(\log\log(n!))^6$, since $\log\log(n!)\sim\log n$.
Every fixed power of $\log n$ is $o(n^\varepsilon)$ for every
$\varepsilon>0$.
