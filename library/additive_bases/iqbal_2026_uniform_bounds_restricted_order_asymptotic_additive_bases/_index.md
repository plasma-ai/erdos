---
name: additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases
title: Uniform Bounds on the Restricted Order of Asymptotic Additive Bases
desc: |
  Rahim Iqbal claims a bound on finite restricted order depending only on
  ordinary order, an exact number of distinct summands giving bounded gaps
  and examples forcing lower bounds at orders three and four.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# Uniform Bounds on the Restricted Order of Asymptotic Additive Bases

[[additive_bases/_index|..]]

[[additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_1|theorem_1]]: Iqbal claims a single function of the ordinary order bounding the
restricted order of every basis for which it is finite.

[[additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_2|theorem_2]]: Iqbal claims that for each ordinary order bound there is a fixed number
of distinct summands whose sums have bounded gaps for every such basis.

[[additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_3|theorem_3]]: Iqbal claims eventually periodic bases with ordinary and restricted
orders respectively three and seven, and four and sixteen.

***

Rahim Iqbal, *Uniform Bounds on the Restricted Order of Asymptotic Additive
Bases*, December 2026,
[manuscript](https://github.com/abdulrahimiqbal/verified-world-records/tree/dff144873dda1618c5ab75ef59016c7622393479/examples/erdos_338_solved)
(`paper.tex`) and
[Lean development](https://github.com/abdulrahimiqbal/erdos338-bounded-by-order/tree/352b50d93607c6b39961820718e6f588265e7bec).
The
[formal-conjectures submission](https://github.com/google-deepmind/formal-conjectures/pull/10456)
of 13 December 2026 reports AI assistance in proof exploration and Lean
formalization.

**Provenance.** The Lean repository's `LICENSE` gives Apache 2.0. Its
`formalization.yaml` lists Apache 2.0 for the work and also for the
manuscript in its source list. Read 20 December 2026. No file is held.

**Digest.** Iqbal adapts the method of
[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_2|Chen, Yang and Zhao]]
by making both the restricted-sum density estimate and the bound on
residue representatives independent of the basis. For
[[../wiki/problems/additive_bases/E0338/_index|Problem 338]] this gives
a claimed
[[additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_1|uniform upper bound]]
and
[[additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_3|two lower bounds]].
The same construction of a progression also yields the claimed
[[additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_2|bounded gaps result]].

**Read status.** Claims checked. The three theorems in Section 1, their
proofs in Section 4, selected intermediate arguments and the corresponding
Lean declarations were read. No independent proof check or Lean replay here.
