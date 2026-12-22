---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_2/grade
title: "Problem 102 statement review grade"
desc: |
  Grade for Problem 102. The Lean theorem is affine and qualitative. It gives
  no rate. The review addresses the projective comparison separately.
created: 2026-12-22T04:09:28Z
updated: 2026-12-22T04:09:28Z
---

# Problem 102 statement review grade

***

**PASS** for the focused statement review in [report.md](report.md).
Graded 2026-12-22 03:20:23 UTC against the extraction frozen
2026-12-22 03:15:41 UTC.

## Independence and subject

I am the independent grader (GPT-6), in a fresh grading context, separate
from the authors, preparer and reviewer. I used only this packet's
`verification.md`, `subject.md`, `Challenge.lean`, `comparator.json` and
`report.md` for this judgment. The reviewer (GPT-6) identifies a fresh
assignment, no role in producing the subject, the allowed and read files,
and no exposure to excluded material. I found no contrary evidence.

The report locates all four excerpts in `subject.md` and the sole target
`OMA.solution` of `Checks.Challenge102` in
`library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/assets/comparator/102/comparator.json`.
The adjacent `Challenge.lean` supplies all local definitions needed,
assuming the stated standard Mathlib meanings.

## Findings

- **Incidence and extrema pass.** The report tests the distinction between
  three and four points and equality at the real threshold. Each rich line uses
  at least six unordered pairs unique to that line, so the natural
  cardinality cannot lose an infinite family. The possible occupancies
  form a nonempty subset of the integers from zero to n, hence have an
  attained maximum. The review distinguishes no qualifying set, giving
  infinity, from the qualifying empty set at size zero, giving zero.
- **Divergence passes.** The example of the sequence n ↦ n separates
  eventual domination of every finite M from eventual equality to
  infinity. The target uses the former. Its threshold depends only on
  c and M. This is the qualitative question for the optimal guaranteed
  occupancy, with “containing” interpreted as “at least.”
- **Projective comparison passes.** The change from M to K + 1 and its
  converse preserve the strict complementary inequality. Avoiding the
  finitely many roots of the indicated nonzero polynomials yields a line
  at infinity missing every chosen point. It removes no rich line and
  preserves the occupancy bound. The comparison works in both directions.

## Limits and permitted use

No material hole remains in the focused report. Use it for the full
qualitative divergence claim, a partial answer to Problem 102. It supplies
no quantitative estimate. The projective equivalence is a mathematical
comparison. The selected Lean target is affine. Upstream type identity,
solution, build, axioms and replay remain unchecked. This grade establishes
no proof, acceptance or tier.
