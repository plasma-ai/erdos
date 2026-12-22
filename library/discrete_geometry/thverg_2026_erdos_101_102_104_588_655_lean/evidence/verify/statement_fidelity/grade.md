---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity/grade
title: "Problem 98 statement review grade"
desc: |
  Grade for Problem 98. The limit uses the minimum number of distances. The
  separate existence theorem supplies configurations of every size.
created: 2026-12-22T04:09:28Z
updated: 2026-12-22T04:09:28Z
---

# Problem 98 statement review grade

***

**PASS** for the focused statement review in [report.md](report.md).
Graded 2026-12-22 03:20:08 UTC against the extraction frozen
2026-12-22 03:15:41 UTC.

## Independence and subject

I am the independent grader (GPT-6), in a fresh grading context, separate
from the authors, preparer and reviewer. I used only this packet's
`verification.md`, `subject.md`, `Challenge.lean`, `comparator.json` and
`report.md` for this judgment. The reviewer (GPT-6) records a fresh
assignment, no role in producing the subject, the exact allowed and read
material, and no excluded exposure. I found no reliance on excluded material.

The report identifies the problem, claim and result excerpts in `subject.md`
and the two targets in `Checks.Challenge98` selected by
`library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/assets/comparator/98/comparator.json`.
The adjacent `Challenge.lean` contains the definitions needed for this
comparison, given the stated standard Mathlib meanings.

## Findings

- **`NY.Lnd.G6` passes for all-size existence.** The reviewer tested
  repeated points, zero radius, a square and a collinear triple. The
  pairwise inequalities and the cardinality-four subset test exclude
  exactly the forbidden configurations. The witness has the required
  size even at zero. This target alone gives no growth estimate.
- **`OMA.solution` passes for the full limit under the minimum
  convention.** The triangle test distinguishes a count of lengths from
  a count of pairs. The two filters demand every sufficiently large size,
  so intermittent growth fails. The report checks the critical link to
  the other target. Its witness makes the set of natural counts nonempty
  for each size, so the infimum is realized. A constant zero lower bound
  exposes the ambiguity in the problem wording. The claim and result
  expressly select the minimum, which removes that ambiguity.

## Limits and permitted use

No material hole remains in this comparison. Use it for the whole stated
claim under that convention, including the separate existence clause.
The upstream type identity, solution, build, axioms and replay lie outside
the supplied statements. This grade establishes no proof, acceptance or tier.
