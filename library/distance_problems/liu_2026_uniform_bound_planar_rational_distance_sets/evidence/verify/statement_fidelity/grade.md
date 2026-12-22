---
name: distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/statement_fidelity/grade
title: "Problem 213 statement fidelity grade"
desc: |
  Grade for Problem 213. The selected statements give a uniform strict size
  bound for finite rational-distance sets in the plane with no three collinear
  or four concyclic. With the same exclusions, integer distances are
  impossible for all sufficiently large sizes. This answers the universal
  question for sizes from four onward in the negative. No numerical threshold
  is given. The review compares the eventual statement with the claim excerpt.
  There was no separate result excerpt for it. `Erdos213.integral_bound` was
  not a separate target.
created: 2026-12-22T03:45:04Z
updated: 2026-12-22T03:45:04Z
---

# Problem 213 statement fidelity grade

***

**PASS** for the focused review of all three selected statements.

An independent grader (GPT-6) examined the statement reviewer's (GPT-6)
`report.md` of 2026-12-22 03:14 UTC on 2026-12-22 at 03:16 UTC.
The report path relative to
`library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/`
is `evidence/verify/statement_fidelity/report.md`. The subject was frozen
2026-12-22 at 03:12:16 UTC. I checked the exact result, problem and claim
excerpts identified in the report, `evidence/assets/comparator/Challenge.lean`
(31–66) and `evidence/assets/comparator/comparator.json`. I applied the
focused contract in the repository's `docs/verification.md`.

I had a fresh grading context, separate from the authors and reviewer,
with no part in preparing the challenge, claim or review. This judgment
uses only the assigned material for this problem. The reviewer records
a fresh context, the allowed and actual reading, unchanged extracts and
no excluded exposure. The record supports independence. I found no sign
of outside argument or reliance on another verdict.

## Findings

- **`Erdos213.rational_bound` passes.** The report checks the metric on
  the real plane, all three distinctness tests, the four-element subset
  condition and rational lengths of distinct pairs. The rectangle tests
  the circle exclusion separately. The rational triangle separates the
  cast ranges. The empty set and the order of quantifiers test the strict,
  uniform bound. Scaling each finite set separately preserves both
  geometric exclusions. Taking finite subsets covers the claim's possible
  inclusion of infinite integral-distance sets. This matches
  `rational_bound.md` and suffices for the full negative conclusion.
- **`Erdos213.eventually_impossible` passes.** The witness predicate
  requires exactly the specified finite size and integer lengths. The
  report checks the inclusive threshold and shows why omitting the lower
  guard at four does not weaken the obstruction. This gives the claim's
  eventual conclusion and settles the universal question. The comparison
  here is with the claim excerpt. No separate result excerpt for this
  target was supplied.
- **`Erdos213.erdos_213` passes.** The negation scopes over all sizes
  from four onward. The missing-size argument uses heredity of every
  condition to justify eventual failure. This matches `erdos_213.md`
  and gives a full negative answer under the stated formulation. It
  leaves the first missing size unspecified.

## Limits and permitted use

I found no unresolved defect in the focused comparison. It assumes the
standard imported Mathlib meanings. The report may serve as statement
fidelity evidence for these challenge types alone. This grade does not
verify the solution, establish upstream agreement or replay, confer a
tier or independently authorize acceptance of a proof.
