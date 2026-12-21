---
name: ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_5
title: "Theorem 5. Odd against even with at most three blue stars"
desc: |
  Arun claims the size Ramsey formula in the following case.
  All $n_i$ are odd, all $m_j$ even and $t\le3$.
  This is the last conclusion of Theorem 5.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/_index|Arun, v3.0.0]],
Theorem 5, p. 2.

**Statement.** Take two nonempty star forests with positive leaf counts
$n_1\ge\cdots\ge n_s$ and $m_1\ge\cdots\ge m_t$.
All $n_i$ are odd, all $m_j$ even and $t\le3$.
This is the last conclusion of Theorem 5.
Arun claims that the minimum number of edges forcing the first forest
in red or the second in blue is

$$
\sum_{k=2}^{s+t}\max_{i+j=k}(n_i+m_j-1).
$$

**Proof pointer.** Section 4 uses a set witnessing the Tutte–Berge
formula to split the available matching sizes between the colors. It
applies the resulting reduction when $n_s=1$.

**Read status.** Claims checked. The statement was read against the PDF.
The proof was sampled for structure only.

**Bears on.** This is a special case of the modified Statement of
[[../wiki/problems/ramsey_theory/E0561/_index|Problem 561]].
