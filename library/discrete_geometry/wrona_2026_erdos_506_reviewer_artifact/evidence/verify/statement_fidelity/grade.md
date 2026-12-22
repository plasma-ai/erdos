---
name: discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/evidence/verify/statement_fidelity/grade
title: "Problem 506 — statement fidelity grade"
desc: |
  Grade of statement fidelity for Problem 506.
created: 2026-12-22T05:11:03Z
updated: 2026-12-22T05:11:03Z
---

# Problem 506 — statement fidelity grade

***

**PASS** — 2026-12-22 04:31:41 UTC. Independent grader, GPT-6.

## Subject and independence

This grade covers the independent GPT-6 review dated 2026-12-22 04:29 UTC
in `evidence/verify/statement_fidelity/report.md` under
`library/discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/`.
I checked the supplied copy against the packet frozen 2026-12-22 04:24:08 UTC,
under items 5 and 7 of “A separate Lean formalization” in
`docs/verification.md`. The comparisons are with the proposed statement of
`erdos_506.md` on that card and, under
`wiki/problems/discrete_geometry/E0506/`, the Statements and Notes in
`_index.md` lines 25–37 and `claims/2026_08_20_wrona.md` lines 41–51.

I worked in a fresh context, separate from the authors of the challenge,
formalization and result, the preparer and the reviewer. My only readings
were the supplied guide, subject, challenge, selection, notice and report.
The reviewer records a separate fresh assignment to find discrepancies,
unchanged inputs, the permitted and actual reading and no outside exposure.
The packet and report show no conflicting evidence. The report provides a
two-way restatement, tests the counting and extremum conventions, exhibits
witnesses separating the formulations and states its assumptions and limits.
This meets the focused review contract.

## Independent checks

- The card’s `evidence/assets/comparator/comparator.json` selects only
  `Erdos506.erdos_506` in `Challenge` against `Erdos506.Canonical`.
  It lists no separate definition targets, permits only `propext`,
  `Quot.sound` and `Classical.choice`, and disables Nanoda. The card’s
  `evidence/assets/comparator/Challenge.lean` imports only Mathlib.
  I checked all four local definitions and the type at lines 51–56.
- `V4.Point2` is the two-dimensional real Euclidean plane. The finset
  and its coercion give exactly the same distinct points. Natural
  $n\ge4$ covers every integer in the proposed range. The two negations
  exclude containment of the whole set in one affine line or one circle.
  A common distance from a center must be positive for distinct points.
  Proper collinear and concyclic subsets remain admissible.
- In `numCircles`, the inner cardinal counts a finite intersection.
  Three distinct incident points force positive radius and cannot lie on
  a line, since restricting the circle equation to a line gives a genuine
  quadratic. Their perpendicular bisectors determine one center and hence
  one radius. Every qualifying sphere arises from such a triple, and two
  sphere records with the same qualifying locus therefore agree. The outer
  set has at most $\binom n3$ members. Neither `Set.ncard` can give a
  spurious zero for an infinite set. Multiple triples on one circle count
  once.
- `IsLeast` requires both an eligible set realizing the stated count and
  a lower bound on every eligible count. These two conditions suffice in
  return. For $m=n-1\ge3$, $\binom m2\ge m$ rules out truncation in
  `v1UniformTarget`, and natural division gives the floor. At $n=4$
  through $9$ the uniform values are $3,5,9,13,19,25$.
  `v1Target` changes only the values at $6,7,8$ to $8,11,17$.
  All $n\ge9$ retain the formula.
- The report’s count for the origin and $m$ outer points on the unit circle
  checks out. It uses $\lfloor m/2\rfloor$ antipodal pairs
  with one extra point for odd $m$. Only those pairs fail to form a circle
  with the origin. Two different successful pairs on one such circle would
  put three outer points on it, forcing the unit circle
  through the origin. Adding the outer circle gives the uniform value.
  This illustrates attainment of that count and supplies no lower bound.

## Coverage and limits

The type matches the proposed result exactly and gives the full numerical
answer to the modified Statement. Its domain is precisely the nonempty
range. Up to three points lie on a line or a circle. For every $n\ge4$,
$n-1$ points on a line and one off it are eligible. The numerical claim
and existence of minimizers are covered. The claim’s additional assertion
of explicit configurations for every value is outside the type.

The original Statement admits $n$ distinct collinear points for every
$n\ge3$, giving minimum zero. Fewer points always lie on a circle.
The target therefore answers only a restricted problem relative to that
wording. At four points the modified problem allows three on a line and
one off, giving three circles. Forbidding all collinear triples instead
forces four distinct circles when the points are nonconcyclic. The report
correctly distinguishes all three readings.

I used the report’s stated standard Lean and Mathlib conventions. The packet
identifies Lean v4.30.0 and the source target at
`formalization/Erdos506/Canonical.lean` lines 233–238. I did not inspect
the external tree, imported library or any proof, or run a build, comparison
or replay. The challenge contains a placeholder. This grade concerns the
statement review alone and establishes neither proof acceptance nor a tier.
