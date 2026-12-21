---
name: additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences
title: Consecutive gaps in subset-sum-free sequences
desc: |
  A Lean formalization of the integral test claimed by Korsky for
  Problem 876 and the unbounded gap ratio claimed by Price.
license: unstated
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# Consecutive gaps in subset-sum-free sequences

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/erdos876_integral_criterion|erdos876_integral_criterion]]: The Lean statement equates the existence of a sum-free sequence with
eventual gaps $O(nF(n))$ and integrability of $1/(xF(x))$.

[[additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/erdos876_linear|erdos876_linear]]: A Lean statement of Price's claim that the ratios of consecutive gaps
to their indices have infinite limsup.

[[additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/integral_gap_construction|integral_gap_construction]]: Under the convergent integral hypothesis the Lean statement supplies a
single sequence with gaps between $nF(n)/32$ and $CnF(n)$ eventually.

***

**Source.** GitHub account `jackanderson123456`,
[Consecutive gaps in subset-sum-free sequences](https://github.com/jackanderson123456/jsp000727-lean/tree/erdos876-integral-v1),
tag `erdos876-integral-v1`. The
[Justin Sun Prize submission](https://github.com/TheJustinSunPrize/awards/pull/5629)
of 22 November 2026 credits Liam Price and Samuel Korsky with the
mathematical results and records the use of OpenAI Codex for the Lean
formalization and exposition.

**Digest.** The
[[additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/erdos876_integral_criterion|integral criterion]]
reduces the negative direction to a series test, using work on
completeness from Will Blair's formalization for Problem 254. In the
convergent case the
[[additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/integral_gap_construction|rotation construction]]
would give gaps within fixed positive multiples of the prescribed size.
The
[[additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/erdos876_linear|linear obstruction]]
is also stated for sets in the notation of formal-conjectures.

**License.** No license file for the development or general license grant
in the README was found on 20 December 2026. The README identifies the
imported work by Blair as MIT-licensed. No file is held.

**Read status.** Claims checked on 20 December 2026 in `IntegralCriterion.lean`
and `Prize.lean` with definitions in `SlowFactor.lean` and
`SubsetSumFree.lean`. The README and the closing arguments were read for
the method. The development was not built or replayed here.

**Bears on.** The statements concern the uniform gap question and the
eventual inequality in
[[../wiki/problems/additive_combinatorics/E0876/_index|Problem 876]].
They do not cover Korsky's refinement for recurring bounded gaps.
