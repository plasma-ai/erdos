---
name: additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/theorem
title: Holland's fixed power saving for Sidon subsets of squares
desc: |
  Holland claims that for all large N a Sidon subset of the first N squares
  has fewer than $N^{1-10^{-120}}$ elements.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/_index|Holland]],
`Manuscript.md`, Section 1, Theorem, 12 December 2026.

**Statement.** Put $\delta=10^{-120}$. Holland claims an absolute $N_0$
such that for all $N\ge N_0$ the largest Sidon subset of
$\{1^2,\ldots,N^2\}$ has size strictly less than $N^{1-\delta}$. The Sidon
condition requires each sum to determine the unordered pair of summands,
including equal pairs.

**Proof pointer.** The positive roots of the elements of a Sidon set cannot
give two equal sums of squares on four distinct roots. The
[[additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/four_distinct_roots|stronger intermediate assertion]]
therefore gives the claimed bound. In `Unconditional773/Main.lean` the
namespace `IndependentPowerAudit` contains `unconditional`,
`explicit_bound` and `no_almost_full`.

**Bears on.** Taking $\varepsilon=\delta$ would disprove the proposed
near-linear growth in
[[../wiki/problems/additive_bases/E0773/_index|Problem 773]].

**Read status.** Claims checked on 2026-12-20 against Section 1,
`Challenge.lean` and the conclusions of the Lean files above. The proof was
not verified or replayed here.
