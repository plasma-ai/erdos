---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2
desc: Independent statement-fidelity review and grading for the Problem 1132 second-question theorem.
created: 2026-12-07T21:24:25Z
updated: 2026-12-07T22:41:48Z
---

# polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/_index|..]]

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2/grade|grade]]: Pass for the statement-fidelity report on the Problem 1132 second-question
theorem, with the verdict refutation-failed accepted and no change to a page
required; two points about the assignment are resolved.

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2/review|review]]: The reviewer's report of 2026-12-07 on whether the corpus's statement of
the second-question theorem says what Problem 1132's second question and
part (ii) of Gu's claim say: verdict refutation-failed, with a finding on
each row and each Covers sentence and an optional rewording of one Claim
sentence.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity_2/` are
`SecondQuestionChallenge.lean`, `mathematical_subject.md` and the reviewer's
`assignment.md`. The statement file is the corpus's own: it contains the
definition and the target statement, written from Mathlib alone, because the
tree's `Challenge.lean` does not state this theorem.
`evidence/assets/comparator/` holds the same file, byte for byte, with the
`comparator.json` that selects the target against it, for the replay.
`mathematical_subject.md` holds the Statement and Formulation of the problem
page and the Claim and Covers paragraphs of Gu's claim page, cut without change
from those pages as they stood at 2026-12-06T06:59:01Z. The grader compared the cut with the pages at
that time and found it the pages' text.

The assignment and both records give that time as the freeze of the whole
subject. It is the freeze of the pages only: the statement file and the
assignment were written on 2026-12-07. They took their final form before the
reviewer started and did not change afterwards. They were committed after the
grade was returned, in a commit before the one that holds the two records as
returned.

The reviewer and the grader also read two files in an extracted copy of the
held [source archive](../../assets/erdos_1132_formalization.tar.gz), the
tree of the `plasma-ai/erdos-1132` repository at revision
`62bb47d2a37462e6416a67465f900bfda8cbbb60`:

- [Erdos1132/SecondQuestion.lean](https://github.com/plasma-ai/erdos-1132/blob/62bb47d2a37462e6416a67465f900bfda8cbbb60/Erdos1132/SecondQuestion.lean)
- [Erdos1132/Statement.lean](https://github.com/plasma-ai/erdos-1132/blob/62bb47d2a37462e6416a67465f900bfda8cbbb60/Erdos1132/Statement.lean)

and the copy of the statement file that the
[replay receipt](../replay_receipt_2.md) placed in that tree as
`Erdos1132/SecondQuestionChallenge.lean`, byte for byte the held file. The
receipt records that the extracted archive matched the source repository at
that revision. The copy the reviewer and the grader read was the built tree of
the receipt's run. Both also read Mathlib's sources, at the revision the
receipt names, for the declarations the target reaches; neither read Lean
core's sources.

Both records are filed as returned, except for the page metadata and the
separator after the first heading that `scripts/review/file_record.py` adds; no
statement, argument, scope or verdict changed. The Lean files under `util/` are
the reviewer's and the grader's own, kept as they wrote them; the grader's
begin `grader_`.

The assignment and both records name the folders in which they were written:
`evidence/assets/second_question/` for the inputs and
`evidence/verify/second_question/statement_fidelity/` for the records. The
filing moved the records, unchanged, to this folder and the review inputs to
`evidence/assets/statement_fidelity_2/`, following the ordinals that
`docs/anatomy.md` "Naming" gives a second record of one owner, and placed the
replay's statement file and `comparator.json` in `evidence/assets/comparator/`.

## Exposures and rulings

The reviewer disclosed three exposures: listings of the names of the files in
the external tree's top folder and its `Erdos1132/` folder, none of which it
opened; the tree's one-line toolchain file; and two rule pages saved whole to a
scratch file, of which it read only the heading lists and the sections the
assignment names. The grader ruled each immaterial by the content test of
`docs/verification.md` "Independence and the assignment". The grade also
records the grader's own exposures: a listing of the external tree's top folder
and of the assets folder, the two full pages read for its check of the subject,
incidental lines of unrelated Mathlib files, general writing and workflow
instructions in its context that say nothing about this subject, and one
interruption of the grading by a restart of the host process, after which the
grader resumed the same task with no new mathematical content.

The grader found no defect of the assignment that leaves the verdict
unsupported, and ruled on two points. The subject's omission of the problem
page's section "Category, measure, and nested nodes" is immaterial to the
verdict, since that section does not change what the second question asks.
Comparing the target with the problem's Statement and Gu's claim, rather than
with the card's result pages as `docs/verification.md` "A separate Lean
formalization" item 5 describes, is not a defect: it answers the question that
"Review and acceptance" asks of a claim resting on an external Lean proof. The
grade does not cover the card's result page for the theorem, which was outside
the subject.

The accepted verdict, refutation-failed, covers part (ii) of Gu's claim read
for the rows of one sequence, and not part (i), arrays whose rows are not
nested, or the companion note. The grade requires no change to Gu's claim page.
It allows, as optional, the reviewer's replacement for the Claim paragraph's
sentence "Part (ii) is the second question of the problem as asked." The claim
page keeps that sentence as reviewed.

Since the freeze, the Statement and Formulation of the problem page and the
Claim and Covers paragraphs of Gu's claim page have not changed. The acceptance
of the claim edited other paragraphs of both pages.
