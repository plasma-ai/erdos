---
name: integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets
desc: |
  Claims a Lean proof that a positive-density subset of an initial interval
  of integers contains three distinct elements with equal pairwise least
  common multiples.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets

[[integer_sequences/_index|..]]

[[integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets/main_result|main_result]]: For every fixed positive density, the claimed result forces an lcm
triangle in every sufficiently long initial interval at that density.

[[integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets/r1_main|r1_main]]: Reduces the density statement to covering a divisor distribution by
balanced cubes and a finite-group progression bound.

***

Raditya Muhyidin Wijaya, *Pairwise Equal Least Common Multiples in Dense
Sets (Erdős Problem #536): A Formally Verified Proof in Lean 4*,
[Zenodo 25177753](https://doi.org/10.5281/zenodo.25177753), 14 December
2026, with [Lean source](https://github.com/deetilya/erdos-536-equal-lcm).
The
[original submission](https://github.com/lefttosolve2/open-math-agents/pull/284371)
dates to 13 December.

The
[[integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets/main_result|main result]]
addresses the density question of
[[../wiki/problems/integer_sequences/E0536/_index|Problem 536]]. The proof
uses Wang's construction of balanced cubes and the
[[integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets/r1_main|discrete reduction]]
reproduced in the Lean file. Wijaya supplies a second-moment bound and
a covering argument for the remaining hypothesis.

**License.** Zenodo and the repository README, read on 2026-12-20, state
Apache 2.0. The Lean header also credits the copied reduction under that
license. No file of this source is held.

**Read status.** Claims checked against the TeX source, the deposited Lean
file, the original reduction and the formal-conjectures target. Proof
structure only. No build or replay.
