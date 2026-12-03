---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity
desc: Independent statement-fidelity review and grading for the Problem 1132 target.
created: 2026-12-02T23:39:00Z
updated: 2026-12-02T23:39:55Z
---

# polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/_index|..]]

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/grade|grade]]: Pass for the statement-fidelity report on the Problem 1132 target, with the
verdict refutation-failed accepted and no change to a page required; five
points about the assignment are resolved.

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-12-02 on whether the Lean target of the
Problem 1132 formalization says what the claim page says: verdict
refutation-failed, with a finding on the target, on the consequence for the
first question and on each Covers sentence.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity/` are
`Challenge.lean`, `mathematical_subject.md` and the reviewer's `assignment.md`.
The Challenge contains the definition and the target statement.
`mathematical_subject.md` holds the Statement and Formulation of the problem
page and the Claim and Covers paragraphs of the claim page, cut without change
from those pages as they stood at the freeze time the two records name.

The reviewer and the grader also read three files in an extracted copy of the
held [source archive](../../assets/erdos_1132_formalization.tar.gz), the tree
of the `plasma-ai/erdos-1132` repository at revision
`62bb47d2a37462e6416a67465f900bfda8cbbb60`:

- [Solution.lean](https://github.com/plasma-ai/erdos-1132/blob/62bb47d2a37462e6416a67465f900bfda8cbbb60/Solution.lean)
- [Erdos1132/Statement.lean](https://github.com/plasma-ai/erdos-1132/blob/62bb47d2a37462e6416a67465f900bfda8cbbb60/Erdos1132/Statement.lean)
- [Erdos1132/FinalAssembly.lean](https://github.com/plasma-ai/erdos-1132/blob/62bb47d2a37462e6416a67465f900bfda8cbbb60/Erdos1132/FinalAssembly.lean)

The [replay receipt](../replay_receipt.md) records that the extracted archive
matched the source repository at that revision, and the retained
`Challenge.lean` is byte for byte the archive's. The copy the reviewer and the
grader read was the built tree of the receipt's run.

Both records are filed as returned, except for added page metadata and the
separator after the first heading; no statement, argument, scope or verdict
changed. The Lean files under `util/` are the reviewer's and the grader's own,
kept as they wrote them.

## Exposures and rulings

The reviewer disclosed four exposures: the links and the named checkers in the
module documentation of `Challenge.lean`, none of which it followed or opened;
a listing of the names of the files in the card's `evidence/` and
`evidence/verify/` folders, none of which it opened; `Erdos1132/FinalAssembly.lean`,
which it was allowed to read and which also states the consequence for the
first question; and the compiled modules that importing `Solution` loads. The
grader ruled each immaterial by the content test of `docs/verification.md`
"Independence and the assignment". The grade also records the grader's own
exposures: the two full pages, read for its check of the subject, the heading
lists of two rule pages, and the external tree's one-line toolchain file.

The grader found no defect of the assignment that leaves the verdict
unsupported. It found one of the report's probes narrower than the report
says, and closed that with two probes of its own, kept under `util/`.

The reviewed Claim and Covers paragraphs stand on the claim page as they were
reviewed.
