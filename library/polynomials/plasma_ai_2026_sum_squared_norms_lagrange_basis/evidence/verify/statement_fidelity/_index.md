---
name: polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity
desc: Independent statement-fidelity review and grading for the five Problem 1131 targets.
created: 2026-12-02T23:36:00Z
updated: 2026-12-02T23:36:59Z
---

# polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity

[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/_index|..]]

[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/grade|grade]]: Pass for the statement-fidelity report on the five Problem 1131 targets,
with the verdict refutation-failed accepted and no change to a page
required; four points about the assignment are resolved.

[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-12-02 on whether the five Lean targets of the
Problem 1131 formalization say what the claim page says: verdict
refutation-failed, with a finding on each target and each Covers sentence.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity/` are
`Challenge.lean`, `mathematical_subject.md` and the reviewer's `assignment.md`.
The Challenge contains the three definitions and all five target statements.
`mathematical_subject.md` holds the Statement of the problem page and the Claim
and Covers paragraphs of the claim page, cut without change from those pages
as they stood at the freeze time the two records name.

The reviewer and the grader also read three files in an extracted copy of the
held [source archive](../../assets/erdos_1131_formalization.tar.gz), the tree
of the `plasma-ai/erdos-1131` repository at revision
`45f16ed254bd0fc300f94413458a817bf5aa706c`:

- [Solution.lean](https://github.com/plasma-ai/erdos-1131/blob/45f16ed254bd0fc300f94413458a817bf5aa706c/Solution.lean)
- [Erdos1131/Statement.lean](https://github.com/plasma-ai/erdos-1131/blob/45f16ed254bd0fc300f94413458a817bf5aa706c/Erdos1131/Statement.lean)
- [Erdos1131/FinalAssembly.lean](https://github.com/plasma-ai/erdos-1131/blob/45f16ed254bd0fc300f94413458a817bf5aa706c/Erdos1131/FinalAssembly.lean)

The [replay receipt](../replay_receipt.md) records that the extracted archive
matched the source repository at that revision, and the retained
`Challenge.lean` is byte for byte the archive's. The copy the reviewer and the
grader read was the built tree of the receipt's run.

Both records are filed as returned, except for added page metadata, the
separator after the first heading, and one blank line put before a nested list
in the report; no statement, argument, scope or verdict changed. The Lean and Python files under `util/` are the reviewer's and the
grader's own, kept as they wrote them.

## Exposures and rulings

The reviewer disclosed four exposures: the general instruction files for
coding agents that were in its context; a listing of the names of the files in
the card's `evidence/` and `evidence/verify/` folders, none of which it
opened; the module documentation of two Lean files it was allowed to read; and
two files of Lean's core library, read to write a small metaprogram. The
grader ruled each immaterial by the content test of `docs/verification.md`
"Independence and the assignment". The grade also records the grader's own
exposures: the two full pages, read for its check of the subject, and listings
of names in the external tree.

The grader found one defect in the cut of the subject: it left out the claim
page's paragraph on the argument, whose one mathematical sentence, on the nodes
of the upper bound, no target states. The grader ruled that the verdict stands
and that its acceptance does not cover that sentence.

The reviewed Claim and Covers paragraphs stand on the claim page as they were
reviewed.
