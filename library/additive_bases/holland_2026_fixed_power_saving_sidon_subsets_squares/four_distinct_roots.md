---
name: additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/four_distinct_roots
title: Holland's stronger intermediate assertion
desc: |
  Holland claims two equal sums of squares on four distinct roots in any
  set of at least $N^{1-10^{-120}}$ roots in $[1,N]$ for all large $N$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/_index|Holland]],
`Manuscript.md`, Section 1, Stronger intermediate assertion, 12 December
2026. The corresponding theorem in `Solution.lean` is
`IndependentPowerAudit.four_distinct_roots`.

**Statement.** For all sufficiently large positive integers $N$ and every
$A\subseteq\{1,\ldots,N\}$ of size at least $N^{1-10^{-120}}$, Holland
claims the existence of four pairwise distinct elements $x,y,u,v\in A$
such that $x^2+y^2=u^2+v^2$.

**Proof pointer.** Section 1 uses products of a Gaussian integer with a
primitive Gaussian integer and its conjugate. These have equal norm.
Section 3 uses a quadratic inverse estimate and a positive semidefinite
approximation to bound the share of configurations with all coordinates
in $A$ from below by more than the share with repeated coordinates.

**Bears on.** The
[[additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/theorem|resulting power saving]]
for [[../wiki/problems/additive_bases/E0773/_index|Problem 773]]
would hold even if only sums of distinct elements counted.

**Read status.** Claims checked on 2026-12-20 against Section 1 and the
statements in `Challenge.lean` and `Solution.lean`. The deduction in
Section 3 was read without verifying its inputs or replaying Lean.
