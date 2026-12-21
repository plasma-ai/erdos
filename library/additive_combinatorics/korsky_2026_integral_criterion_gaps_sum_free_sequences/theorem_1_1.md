---
name: additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_1
title: Theorem 1.1 on the integral criterion
desc: |
  Korsky claims an integral criterion for the existence of infinite
  sum-free sequences whose gaps are eventually bounded by a constant
  times $nF(n)$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In
[[additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/_index|Korsky's preprint]],
Theorem 1.1, p. 1, a sum-free sequence is a strictly increasing sequence
of positive integers in which no term equals a sum of two or more distinct
earlier terms. Write $\Delta_n=a_{n+1}-a_n$. Suppose $F\ge1$ is
nondecreasing on $[x_0,\infty)$, $x_0\ge1$, with
$F(cx)/F(x)\to1$ for each fixed $c>0$. Set $G(x)=xF(x)$.

- If $\int_{x_0}^{\infty}dx/G(x)$ diverges, the claim is that every
  infinite sum-free sequence has $\limsup_{n\to\infty}\Delta_n/G(n)=\infty$.
- If it converges, the claim is that some such sequence has
  $\Delta_n\asymp G(n)$.

**Proof pointer.** Section 2 chooses terms by restricting fractional parts
of multiples of $(\sqrt5-1)/2$ to shrinking intervals. The sum of their
lengths can be made small by starting far enough out. In Section 3.3
the proposed contradiction uses the even-indexed terms after a divisibility
reduction. Completeness would make every sufficiently large multiple of
the divisor a subset sum, including a difference of two odd-indexed terms.

**Read status.** Claims checked on 20 December 2026 against p. 1. The
construction and the final contradiction were read for structure. The
estimates supporting the argument were not verified.

**Bears on.** In
[[../wiki/problems/additive_combinatorics/E0876/_index|Problem 876]]
the divergence for $F=1$ gives Price's claimed unbounded ratio. Even
$O(n\log n)$ gaps would be impossible, while $n(\log n)^{1+\epsilon}$
would be attainable in order for every $\epsilon>0$.
