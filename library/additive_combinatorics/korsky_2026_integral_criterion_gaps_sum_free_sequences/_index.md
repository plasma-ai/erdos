---
name: additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences
title: An Integral Criterion for Gaps in Sum-Free Sequences
desc: |
  Samuel Korsky proves a test for eventual gap bounds of the form $O(nF(n))$
  and a sharp exponent for the case of infinitely many bounded gaps.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:43:51Z
---

# An Integral Criterion for Gaps in Sum-Free Sequences

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_1|theorem_1_1]]: Korsky proves an integral criterion for the existence of infinite
sum-free sequences whose gaps are eventually bounded by a constant
times $nF(n)$.

[[additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_2|theorem_1_2]]: Korsky proves that the smallest power allowing infinitely many bounded
gaps in an infinite sum-free sequence is $(1+\sqrt{13})/2$.

***

**Source.** Samuel Korsky, *An Integral Criterion for Gaps in Sum-Free
Sequences*, dated 22 September 2026,
[Hexagon 2612.00286v1](https://hexagonmath.org/2612.00286v1),
3 December 2026, [seven pages](https://hexagonmath.org/pdf/2612.00286v1).
The record lists OpenAI ChatGPT. The
[erdosproblems.com submission](https://www.erdosproblems.com/forum/thread/876/proof-claims#proof-claim-343)
of 22 September credits GPT Astra.

**Digest.** For $F\ge1$ nondecreasing and slowly varying,
[[additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_1|Theorem 1.1]]
compares the possible gaps with $nF(n)$ by integrating its reciprocal.
The divergent case uses the completeness theorem of Bergelson and Simmons.
In the convergent case the construction uses an irrational rotation.
Under the extra requirement of recurring bounded gaps,
[[additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_2|Theorem 1.2]]
gives the sharp power $(1+\sqrt{13})/2$.

**License.** The Hexagon record gives CC BY 4.0 for v1, read 20 December
2026. No file is held.

**Read status.** Proof verified for Theorems 1.1 and 1.2 in
Hexagon 2612.00286v1, pp. 1–7. The independent
[[../wiki/problems/additive_combinatorics/E0876/claims/evidence/verify/whole_claim/_index|review and grade]]
cover both integral cases with slow variation. They check the
statement and application of Bergelson and Simmons, Main Theorem 2.1
in [arXiv:1507.02208v2](https://arxiv.org/abs/1507.02208v2), and
derive the required continued-fraction estimates. The September
manuscript was not compared with v1.

**Bears on.** The criterion answers the eventual gap question of
[[../wiki/problems/additive_combinatorics/E0876/_index|Problem 876]]
in the negative by taking $F=1$.
