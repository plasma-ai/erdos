---
name: additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/integral_gap_construction
title: JSP727.integral_gap_construction
desc: |
  Under the convergent integral hypothesis the Lean statement supplies a
  single sequence with gaps between $nF(n)/32$ and $CnF(n)$ eventually.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In
[[additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/_index|the Lean development]],
`IntegralCriterion.lean`, let $F:\mathbb R\to\mathbb R$ be nondecreasing
and at least one on $[1,\infty)$, with $F(cx)/F(x)\to1$ for all $c>0$.
Suppose $1/(xF(x))$ is integrable on $(1,\infty)$. The theorem states
that there are $C>0$ and positive integers $a_0<a_1<\cdots$, none a
sum of distinct earlier terms, such that eventually

$$
\frac{(i+1)F(i+1)}{32}\le a_{i+1}-a_i\le C(i+1)F(i+1).
$$

**Proof pointer.** The proof passes to a summable reciprocal sequence.
The README describes the construction using shrinking intervals for
the rotation by $\sqrt2$.

**Read status.** Claims checked on 20 December 2026 against the theorem
and its hypotheses. The construction was not verified or built here.

**Bears on.** This is the existence direction with a two-sided estimate
for [[../wiki/problems/additive_combinatorics/E0876/_index|Problem 876]].
