---
name: additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/theorem_1_1
title: "Theorem 1.1 on the maximum for all orders"
desc: |
  States that the maximum for $n$ consecutive integers is
  $1+\binom n2+\lfloor(n-1)/4\rfloor$ for every $n\ge1$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T15:17:49Z
---

***

**Source.** Devin O’Keefe,
[[additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/_index|Zenodo 25211062, version 1]],
Theorem 1.1, p. 2.

**Statement.** For an integer $n\ge1$ consider families of subsets of
$\{0,\ldots,n-1\}$ in which distinct members meet in a progression
$\{x+id:0\le i<k\}$ for integers $x,d,k$ with $d,k\ge1$. The maximum
number of members is

$$
1+\binom n2+\left\lfloor\frac{n-1}4\right\rfloor .
$$

Translation by one preserves the intersection condition.

**Proof pointer.** Section 2 gives Szabó’s construction. For the upper
bound take a subfamily larger by one than the proposed maximum. If a
triple belongs to two members, both contain the smallest progression
containing it. Hence if a member contains the triple but misses part of
that progression, the triple occurs only once. The proof combines
counts of these triples with bounds on the progressions that can
occur together.

Section 3, Table 1 gives the cases. Section 13 treats $1\le n\le12$.
A common point suffices by Lemma 2.3, and §14 deals with a pair of
points meeting every member. This leaves minimum size $m\ge3$.
Sections 15 and 18 exclude orders 13–19 and 20–27 respectively.
For $n\ge28$, §19 handles $m=3$. The remaining cases are as follows.

| Orders | Minimum size | Section |
|---|---|---|
| 28–79 | 4 | 21 |
| 28–36 | at least 5 | 17 |
| 37–79 | 5 | 17 |
| 37–79 | at least 6 | 20 |
| 80–999 | at least 4 | 22 |
| 1000 and above | at least 4 | 10 |

The last range includes checks on intervals through 14399 and
uniform estimates from 14400 on. Section 12 explains the certificate
arithmetic. The proof supplies the arguments it uses from Yang, Li
and Wu.

**Read status.** Proof partially verified for Theorem 1.1. The
[[../wiki/problems/additive_combinatorics/E0272/claims/evidence/_index|mathematical and execution reviews]]
check the deduction from the finite bounds and the observed comparisons,
including the individual gains on p. 81 and seven degree bounds on p. 85.
The
[[additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/verify/computation_receipt|execution record]]
confirms that all 13 stages passed with the author’s unchanged
implementation. The transcript does not show every exchange between
programs. As the [[../wiki/problems/additive_combinatorics/E0272/claims/evidence/verify/driver_grade|driver grade]]
explains, completeness remains to be checked for the exceptional
shapes used in the debit bounds and the intermediate ranks in
`pairs` and `three`. The independent work includes hand reasoning and
source review. There was no second implementation. The review excludes §23.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0272/_index|Problem 272]] at every
  positive order, by translation of the ground set.
