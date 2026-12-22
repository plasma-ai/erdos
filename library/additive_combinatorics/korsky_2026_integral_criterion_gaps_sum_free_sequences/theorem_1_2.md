---
name: additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_2
title: Theorem 1.2 on recurring bounded gaps
desc: |
  Korsky proves that the smallest power allowing infinitely many bounded
  gaps in an infinite sum-free sequence is $(1+\sqrt{13})/2$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:43:51Z
---

***

**Statement.** Let $a_1<a_2<\cdots$ be positive integers, no term a sum
of two or more distinct earlier ones. Put $\Delta_n=a_{n+1}-a_n$ and
$\gamma=(1+\sqrt{13})/2$. Theorem 1.2 of
[[additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/_index|Korsky's preprint]],
p. 2, gives

$$
\liminf_{n\to\infty}\Delta_n<\infty
\quad\Longrightarrow\quad
\limsup_{n\to\infty}\frac{\Delta_n}{n^\gamma}>0.
$$

It also gives a sequence with $\Delta_n=O(n^\gamma)$ and infinitely many
gaps of one. More generally, for each nonempty finite $P\subset\mathbb Z$
one can achieve that upper bound with infinitely many translates of $P$
occurring as consecutive terms.

**Proof pointer.** Section 4.1 uses a repeated difference to make an
arithmetic progression of subset sums. If $\Delta_n=o(n^\gamma)$,
other disjoint blocks would fill the required residue class beyond a
threshold. Section 4.2 inserts translates of $P$ above the sum of all
previous terms and fills the intervening blocks in one residue class.
The relation $\gamma=2+1/(\gamma+1)$ controls the total after each block.

**Read status.** Proof verified for Theorem 1.2 in
Hexagon 2612.00286v1, pp. 1–7. The independent
[[../wiki/problems/additive_combinatorics/E0876/claims/evidence/verify/whole_claim/_index|review and grade]]
cover both the lower bound and attainment with prescribed finite
patterns.

**Bears on.** This refines
[[../wiki/problems/additive_combinatorics/E0876/_index|Problem 876]]
when a bounded gap must recur.
