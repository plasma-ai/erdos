---
name: distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence/verify/statement_fidelity/grade
title: "Problem 132 · Grade of the rare-distance statement review"
desc: |
  Grade for Problem 132. These targets cover both questions for the modified
  range of at least five points.
created: 2026-12-22T02:35:23Z
updated: 2026-12-22T02:35:23Z
---

# Problem 132 · Grade of the rare-distance statement review

***

**PASS** for the [statement-fidelity report](report.md) and its
**refutation-failed** verdict on all three targets. Together they cover
both parts of the modified problem and the original growth question.
The first target starts at five. The report correctly gives a separate
negative answer to the unrestricted first question.

## Subject and independence

I graded the report on 2026-12-22 at 02:29 UTC as an independent
mathematical grader (GPT-6), distinct from the author and the independent
reviewer (GPT-6). I had a fresh, isolated context and no part in producing
the statements or report. The reviewer records separate fresh-context
work on the frozen extracts without outside material. I find no evidence
of excluded input or a conflict of roles.

The allowed and actual reading was the supplied `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for each of Problems 132,
509 and 510. This grade concerns only the Problem 132 report and the
02:23 UTC freeze of 2026-12-22, registry PALOMAR-2026-12-16-000044-v1,
archive member `Challenge.lean` lines 20–73, both Statements, Claim,
`main`, `theorem_1_1` and `theorem_1_2`. No other review, proof, build
or external source entered the judgment.

## Checks on the report

- **Pair counts.** The points form a finite subset of the real Euclidean
  plane. Reversing an off-diagonal pair gives a different pair in the
  same distance class, so each unordered pair contributes exactly two.
  The natural quotient loses nothing. The image counts distinct positive
  distances and the filter keeps both endpoints of the interval from one
  to the set size. In a regular pentagon all ten pairs split into two
  classes of five. Counting ordered pairs against the bound would discard
  both classes.
- **`Erdos132.First.erdos132_first`.** Of two retained distances, the
  smaller is below the diameter. To pass back from `theorem_1_1` and
  justify the Claim, the diameter itself must qualify. I checked the
  report's projection count. In the direction from one diameter endpoint
  to the other, the projection gap already equals the largest possible
  distance. Any competing endpoint with the same projection would make
  a strictly longer segment to the opposite endpoint. Both extremes are
  therefore unique. For a hull with $h$ vertices, the edge normals and
  their negatives cut the circle into at most $2h$ arcs. Each ordered
  diameter direction lies inside an arc, and a change of either extreme
  within an arc would require a supporting edge there. Thus there are
  at most $2h$ ordered diameter pairs, or at most $h\le |A|$ unordered
  ones. Parallel edges can only reduce the arc count. On a line only
  the two outer points realize the diameter. This closes the converse.
- **Threshold.** Two equilateral triangles of side one on opposite sides
  of a common edge give five pairs at one and the remaining pair at
  $\sqrt3$. Only the latter qualifies at size four. This validates the
  report's counterexample without extending the registered assertion
  below its threshold.
- **`OMA.S_erdos_132.tendsto_minRareCount_atTop`.** The first $n$
  nonnegative integer points on an axis realize each size, including
  zero. Hence the infimum of attainable natural counts is a minimum.
  A bound on it is exactly a bound for every set of that size. Taking
  real thresholds equal to positive integers gives `theorem_1_2`.
  Choosing a larger positive integer for any real threshold proves the
  reverse implication with a single cutoff for all subsequent sizes.
- **`OMA.S_erdos_132.main`.** Both conjuncts repeat the preceding
  propositions with the same definitions and quantifiers. This is the
  supplied result `main`.

The report tests the main possible losses of meaning and supplies the
geometric implication needed for its verdict. Its examples test scope.
No external theorem or computation is needed as a premise. This grade
covers statement fidelity only. It certifies no proof, replay or tier.
