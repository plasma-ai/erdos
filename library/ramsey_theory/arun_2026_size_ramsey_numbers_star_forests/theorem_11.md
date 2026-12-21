---
name: ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_11
title: "Theorem 11. Four stars on each side"
desc: |
  Arun claims the size Ramsey formula in the following case.
  Both lists have length four.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/_index|Arun, v3.0.0]],
Theorem 11, p. 4.

**Statement.** Take two nonempty star forests with positive leaf counts
$n_1\ge\cdots\ge n_s$ and $m_1\ge\cdots\ge m_t$.
Both lists have length four. The sizes can be
arbitrary positive integers.
Arun claims that the minimum number of edges forcing the first forest
in red or the second in blue is

$$
\sum_{k=2}^{s+t}\max_{i+j=k}(n_i+m_j-1).
$$

**Proof pointer.** Section 10 uses reductions on shorter lists from
Theorem 10. These invoke the cases with at most two stars on one side,
Theorem 9 and auxiliary cases of lengths three and four.

**Read status.** Claims checked. The statement was read against the PDF.
The proof was sampled for structure only.

**Bears on.** This is a special case of the modified Statement of
[[../wiki/problems/ramsey_theory/E0561/_index|Problem 561]].
