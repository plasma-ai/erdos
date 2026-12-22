---
name: distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/evidence/verify/statement_fidelity/grade
title: "Problem 1083 — statement fidelity grade"
desc: |
  Grade for Problem 1083. For each fixed dimension at least three, the target
  gives a two-sided order bound on the minimum number of distinct Euclidean
  distances among sets of each size at least two. Its constants may depend on
  dimension. The lower bound applies to every set. The upper bound asserts
  existence at each size. The review covers Theorem 1.1 and both bounds in
  JSP-000900 under the problem's explicit Formulation. The literal least
  nonnegative universal threshold would be zero. No optimal leading constant
  or limiting ratio follows.
created: 2026-12-22T04:19:04Z
updated: 2026-12-22T04:19:04Z
---

# Problem 1083 — statement fidelity grade

***

**PASS** on 2026-12-22 at 03:21 UTC for the accompanying `report.md`
(2026-12-22 at 03:19 UTC), under the focused contract in `verification.md`.

## Independence and subject

I am the independent grader (GPT-6), in a fresh context, distinct from
the author and statement reviewer. I did not construct the subject or
review. For this grade I used only the supplied report, contract, excerpts
frozen on 2026-12-22 at 03:12:55 UTC, and `Challenge.lean` and
`Challenge.json` from `erdos_1083_formalization.tar.gz`. The independent
reviewer (GPT-6) records a fresh context with no prior involvement, lists
the permitted and actual reading, identifies the exact excerpts and target,
and reports an unchanged extraction and no excluded exposure. I found no
evidence of contamination.

## Grounds

The report checks both clauses of the sole selected target
`DistinctDistances.jsp_000900`. The supplied definitions of `distanceSet`
and `distinctDistances` suffice under the stated Mathlib conventions.
The origin and two unit vectors give six off-diagonal pairs but only two
Euclidean distances. This tests the metric, removal of the diagonal and
deduplication before counting. The report also checks the real quotient
in the exponent and the size and dimension endpoints.

At two points the literal least nonnegative universal threshold is zero,
while every configuration gives exactly one distance. The report resolves
this discrepancy by the explicit Formulation. For fixed size the range
of counts is nonempty and finite, so its least member is attained. This
justifies both directions of the translation between bounds on the minimum
and universal lower and existential upper bounds. The constants may
depend only on dimension. Selecting exactly $n$ points in a grid of side
$\lceil n^{1/d}\rceil$ tests sizes between powers and gives the stated order
without imposing a construction on the witnesses.

## Limits and permitted use

No unresolved gap under the specified conventions. Use this as statement
fidelity evidence for the lower bound of Theorem 1.1, both JSP bounds
and the full intended Problem 1083. The logarithm of the bounded positive
ratio divided by $\log n$ tends to zero for fixed $d$. The report correctly
allows this error either sign. The statement gives no upper constant of
one, optimal leading constant or limiting ratio. The verdict excludes
the literal least-threshold reading. This grade covers neither proof nor
replay and confers no acceptance or tier.
