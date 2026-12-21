---
name: ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_8
title: "Theorem 8. One-edge and two-edge stars"
desc: |
  Arun claims the size Ramsey formula in the following case.
  Each of $n_i,m_j$ belongs to $\{1,2\}$.
  The multiplicities of the two sizes are arbitrary on each side.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/_index|Arun, v3.0.0]],
Theorem 8, p. 3.

**Statement.** Take two nonempty star forests with positive leaf counts
$n_1\ge\cdots\ge n_s$ and $m_1\ge\cdots\ge m_t$.
Each of $n_i,m_j$ belongs to $\{1,2\}$.
The multiplicities of the two sizes are arbitrary on each side.
Arun claims that the minimum number of edges forcing the first forest
in red or the second in blue is

$$
\sum_{k=2}^{s+t}\max_{i+j=k}(n_i+m_j-1).
$$

**Proof pointer.** Section 7 orders the two one-edge multiplicities
and splits into cases according to which sizes occur, using matchings
to construct avoiding colorings.

**Read status.** Claims checked. The statement was read against the PDF.
The proof was sampled for structure only.

**Bears on.** This is a special case of the modified Statement of
[[../wiki/problems/ramsey_theory/E0561/_index|Problem 561]].
