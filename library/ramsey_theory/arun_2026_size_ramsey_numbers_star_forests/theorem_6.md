---
name: ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/theorem_6
title: "Theorem 6. Large minimum star sizes"
desc: |
  Arun claims the size Ramsey formula in the following case.
  The smallest star sizes satisfy $n_s+m_t\ge2(s+t)$.
  No parity restriction is imposed.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/arun_2026_size_ramsey_numbers_star_forests/_index|Arun, v3.0.0]],
Theorem 6, p. 3.

**Statement.** Take two nonempty star forests with positive leaf counts
$n_1\ge\cdots\ge n_s$ and $m_1\ge\cdots\ge m_t$.
The smallest star sizes satisfy $n_s+m_t\ge2(s+t)$.
No parity restriction is imposed. This is the large-star consequence
at the end of Theorem 6.
Arun claims that the minimum number of edges forcing the first forest
in red or the second in blue is

$$
\sum_{k=2}^{s+t}\max_{i+j=k}(n_i+m_j-1).
$$

**Proof pointer.** Section 5 bounds the number of vertices where a degree
constraint can fail using the Lovász factor deficiency formula. The
resulting estimate is applied at each diagonal.

**Read status.** Claims checked. The statement was read against the PDF.
The proof was sampled for structure only.

**Bears on.** This is a special case of the modified Statement of
[[../wiki/problems/ramsey_theory/E0561/_index|Problem 561]].
