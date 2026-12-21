---
name: ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_2
title: "Theorem 2. Odd against even under a size condition"
desc: |
  Arun claims the size Ramsey formula in the following case.
  All $n_i$ are odd, all $m_j$ even, and either
  $n_s\ge3$ or $s\le(m_t-1)t+1$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/_index|Arun, v3.0.0]],
Theorem 2, p. 2.

**Statement.** Take two nonempty star forests with positive leaf counts
$n_1\ge\cdots\ge n_s$ and $m_1\ge\cdots\ge m_t$.
All $n_i$ are odd, all $m_j$ even, and either
$n_s\ge3$ or $s\le(m_t-1)t+1$.
Arun claims that the minimum number of edges forcing the first forest
in red or the second in blue is

$$
\sum_{k=2}^{s+t}\max_{i+j=k}(n_i+m_j-1).
$$

**Proof pointer.** Section 4 reduces all $m_j$ by one to reach the
all-odd case, using Lemma 3 or Lemma 4 according to $n_s$.

**Read status.** Claims checked. The statement was read against the PDF.
The proof was sampled for structure only.

**Bears on.** This is a special case of the modified Statement of
[[../wiki/problems/ramsey_theory/E0561/_index|Problem 561]].
