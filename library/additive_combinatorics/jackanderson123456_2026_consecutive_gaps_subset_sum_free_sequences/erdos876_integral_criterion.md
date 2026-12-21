---
name: additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/erdos876_integral_criterion
title: JSP727.erdos876_integral_criterion
desc: |
  The Lean statement equates the existence of a sum-free sequence with
  eventual gaps $O(nF(n))$ and integrability of $1/(xF(x))$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In
[[additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/_index|the Lean development]],
`IntegralCriterion.lean`, take $F:\mathbb R\to\mathbb R$ nondecreasing
and at least one on $[1,\infty)$, with $F(cx)/F(x)\to1$ for every $c>0$.
The theorem states that $1/(xF(x))$ is integrable on $(1,\infty)$ if and
only if there are $C>0$ and a strictly increasing sequence of positive
integers $a_0,a_1,\ldots$, no term a sum of distinct earlier terms, with

$$
a_{i+1}-a_i\le C(i+1)F(i+1)
$$

for all sufficiently large $i$.

**Proof pointer.** The forward implication uses
[[additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/integral_gap_construction|the two-sided construction]].
The converse rounds $F$ up, invokes `discrete_gap_criterion` and passes
from summability back to the integral.

**Read status.** Claims checked on 20 December 2026 against
`HasRealGapBound` and the theorem in `IntegralCriterion.lean`, with
`SlowlyVarying` and `SubsetSumFree`. The final proof was read for its
dependencies. No Lean build or verification was made here.

**Bears on.** With $n=i+1$ this is the eventual upper bound of
[[../wiki/problems/additive_combinatorics/E0876/_index|Problem 876]]
in the class of functions covered by
[[additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_1|Korsky's Theorem 1.1]].
One may extend $F$ constantly to the left of $x_0$ without affecting
the tail test.
