---
name: integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/statement_fidelity/grade
title: "Problem 774 statement fidelity grade"
desc: |
  Grade for Problem 774. The review covers the finite union for infinite sets
  and a common bound on the number of colors for all sets at each fixed
  positive proportion.
created: 2026-12-22T03:40:24Z
updated: 2026-12-22T03:40:24Z
---

# Problem 774 statement fidelity grade

***

**PASS** for both selected declarations. `Bounty.target` gives the full
finite-union answer. `Bounty.Erdos774.erdos774_uniform` also supplies
the claimed common bound on colors at each positive proportion.

## Record and independence

Graded 2026-12-22 03:34:15 UTC. The report is
`library/integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/statement_fidelity/report.md`,
examined by the independent statement reviewer (GPT-6) at 03:31:30 UTC
on the subject frozen at 03:30:49 UTC that day.

I am the independent grader (GPT-6), in a fresh context, distinct from
the authors of the subject and challenge and from the reviewer. I had
no part in their work. I read the report, the supplied review rules,
the frozen problem, claim, result and metadata excerpts, and the
challenge and selector. The license was allowed and unused. The reviewer
records the same subject boundaries, fresh context and exclusions.
Both assignments allowed two problems. No mathematical premise or
verdict from the other problem enters this grade. I find no evidence
of an independence breach.

## Reasons and scope

The report checks both definitions of dissociation against the sum
map on all finite subsets. Its inclusive reading agrees with the
result's wording. The empty subset is essential to the collision with
the singleton zero. The singleton test then excludes zero from every
eligible set. The comparison of proportional dissociation with
`Extracts` preserves containment, the real cardinality inequality,
and one positive constant for every finite subset of a given set.
The fractional threshold example detects rounding down.

For `Bounty.Erdos774.erdos774_uniform`, the bound precedes the choice
of set and the coloring follows it. The report checks the total domain
of the map, restriction of fibers, and inclusion of finite sets. Empty
input still forces a map into the label set even for proportions above
one, ruling out zero colors. The finite image of the labels under the
restricted fiber map gives precisely the required union.

For `Bounty.target`, the report correctly reads the affirmative
biconditional, the infinite input restriction, the finite family of
dissociated sets and exact equality of its union with the input.
There is no common size bound in that statement. The separate uniform
declaration is essential to the stronger claim as presented.

No gap remains in this focused comparison under ordinary Mathlib
meanings. The metadata supplies predicate names only. The review
correctly relies on their challenge bodies. This grade satisfies the
statement review requirement for both declarations. Formalized
acceptance also requires separate rebuild and replay evidence covering
the corresponding targets and definitions. I did not inspect a proof,
check a replay or assign a tier.
