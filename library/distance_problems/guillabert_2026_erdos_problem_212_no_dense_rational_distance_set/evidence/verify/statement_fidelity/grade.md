---
name: distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/verify/statement_fidelity/grade
title: "Problem 212 — Grade of the statement review"
desc: |
  Grade for Problem 212. The result rules out a dense rational distance set in
  the plane.
created: 2026-12-22T01:02:49Z
updated: 2026-12-22T01:02:49Z
---

# Problem 212 — Grade of the statement review

***

**PASS** — The **refutation-failed** verdict in `report.md` is supported.
Under the Euclidean convention, `Erdos212.not_erdos_212` states the full
negative answer. It agrees with the claim and the result statement in
`subject.md`.

## Subject and independence

Graded 2026-12-22 00:52:10 UTC. The statement was frozen on 2026-12-22 at
00:48 UTC and the report dates its examination to 00:49 UTC. The independent
mathematical reviewer (GPT-6) records a fresh context, no part in authorship,
the unchanged inputs and no excluded exposure. The independent mathematical
grader (GPT-6) worked in a separate fresh context and had no part in the
subject or the report.

The allowed and actual reading for grading comprised `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for each of Problems 212, 324
and 885. The reviewer records only the first three for each. This judgment
uses the Problem 212 declaration in `Challenge.lean`, the problem, claim and
result extracts in `subject.md`, and their comparison in `report.md`. No
other report supplies a premise. No proof, replay result, prior grade,
outside search or author discussion entered the assessment.

## Independent checks

The negation has scope over one existential. A counterexample must be a
single subset of the entire complex plane meeting every open ball of
positive radius and passing the distance test on every distinct pair of
members. For instance, the real rationals in the complex plane pass the
distance test and are dense in the real axis. The ball of radius $1/2$
about $i$ misses them, so they fail `Dense` in the stated space.

The metric matters even when the topology agrees. For displacement $(1,1)$
the maximum coordinate distance is $1$ and the squared Euclidean distance is
$2$. Both are rational. The actual complex distance is $\sqrt{2}$. The map
$(x,y)\mapsto x+iy$ is bijective and takes the Euclidean length of each
displacement to the complex norm of the difference. It thus preserves each
ball in both directions as well as each distance value. The report supplies
the required transfer for the set and for its negation.

`Set.Pairwise` restricts both endpoints to the set. Restoring the diagonal
adds only zero. Since `dist` takes real values, range membership asks for
the image of some rational under the real cast, separately for each pair.
There is no fixed rational, bound, countability condition or exceptional set.
These checks support the report's exact scope.

## Limits

The report meets the statement-review requirements of `verification.md`.
Only standard mathematical conventions and the displayed type are needed.
The examples distinguish readings and carry no inference about existence.
No computation or external theorem requires verification. The grade covers
neither a proof nor correspondence with a separate solution or conjecture
file. It confers no tier.
