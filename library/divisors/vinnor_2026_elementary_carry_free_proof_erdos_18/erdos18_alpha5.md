---
name: divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/erdos18_alpha5
title: Erdos18.erdos18_alpha5
desc: |
  The first version of vinnor's Lean development claims a fifth-power
  logarithmic bound for every factorial of index at least two.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/_index|vinnor]],
[`MainTheorem.lean` of 26 November 2026](https://github.com/vinnor/erdos-18/blob/71899487b58ae7dd3d17b23a9a11945b5c2761f5/erdos18_lean/Erdos18/MainTheorem.lean),
`Erdos18.erdos18_alpha5`.

**Statement.** The theorem claims a real constant $C$ such that for every
integer $n\ge2$ and every $1\le t\le n!$ there is a set $S$ of positive
divisors of $n!$ with $\sum_{d\in S}d=t$ and $|S|\le C(\log n)^5$.

**Proof pointer.** The final proof invokes `lemma4_carry_recursion` and
`stage2_tail_recursion`. The mixed-radix step uses $O(\log n)$ digits
with a fourth-power logarithmic cost per digit.

**Read status.** Claims checked on 2026-12-20 in the declaration and the
release's `check_alpha5`. Only the final assembly was inspected. No proof
was verified or built here.
