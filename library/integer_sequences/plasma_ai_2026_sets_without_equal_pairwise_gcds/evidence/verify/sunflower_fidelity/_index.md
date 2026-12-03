---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity
desc: Independent statement-fidelity review and grading for the fixed-base sunflower theorem, the claim on Problem 20.
created: 2026-12-03T09:02:00Z
updated: 2026-12-03T09:01:24Z
---

# integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/_index|..]]

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/grade|grade]]: Pass for the statement-fidelity report on the fixed-base sunflower theorem,
with the verdict refutation-failed accepted, the Statement of Problem 20
found answered in full and no change to a page required.

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/review|review]]: The reviewer's report of 2026-12-03 on whether the Lean theorem
erdosRadoSunflower of the OpenAI release says what the Problem 20 claim page
says: verdict refutation-failed, the ported statement found to be the
release's, and the Statement found answered in full.

***

## What this record is

The review and grade of one Lean theorem,
`OAI.Combinatorics.Sunflower.erdosRadoSunflower`, against the
[[../wiki/problems/set_systems/E0020/claims/2026_11_25_openai|claim page of the OpenAI release on Problem 20]]
and the Statement of
[[../wiki/problems/set_systems/E0020/_index|Problem 20]]. It is filed with
this card because the copy of the theorem that is built and checked is the
ported copy in this card's held archive. The verdict is refutation-failed, the
grade is a pass, and both found that the theorem answers the Statement in
full.

## Subject custody

The retained review inputs under `evidence/assets/sunflower_fidelity/` are
`Challenge.lean`, `mathematical_subject.md` and the reviewer's `assignment.md`.
`Challenge.lean` is the release's own challenge file for the theorem,
[lean/ComparatorChallenges/Sunflower.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/Sunflower.lean)
of `openai/math` at `3344da59991ed94f9ba711217b29c1d760badfa6`, copied under
the Apache License 2.0 of the release's `lean/LICENSE`; it states the theorem
over Mathlib alone. `mathematical_subject.md` holds the Statement of the
problem page and the Claim, Covers and Formalization paragraphs of the claim
page, cut without change from those pages as they stood at the freeze time the
two records name.

The reviewer and the grader also read one file in an extracted copy of the
held [source archive](../../assets/erdos_535_formalization.tar.gz), the tree
of the `plasma-ai/erdos-535` repository at revision
`f71f5b894d008b4ddafe13754b350b7fb3417692`:

- [vendor/OAI/OAI/Combinatorics/Sunflower/FixedBase.lean](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/vendor/OAI/OAI/Combinatorics/Sunflower/FixedBase.lean)

The
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_target|target record]]
compares that file with the release's and the built theorem with the
challenge file. The reviewer and the grader were not given the release's own
theorem file; each compared the ported statement with the challenge file's
and found them the same statement.

Both records are filed as returned, except for added page metadata, the
separator after the first heading and, in the report, one blank line before
each of two items of the list in its Premises part, which the wiki's lint
asks for. No statement, argument, scope or verdict changed. The Lean files
under `util/` are the reviewer's and the grader's own, kept as they wrote
them.

## Scope

The assignment placed the scope under review. The reviewer and the grader
each judged whether the theorem answers the question as the Statement poses
it, and both found that it does, in full: the Statement is read for $n\ge1$,
the only range in which it can hold, and a sunflower means the same thing in
the Statement and in the theorem. The claim page quotes the grade's finding.

## Exposures and rulings

The reviewer disclosed three exposures: general instruction files for coding
agents that were in its context; a listing of this card's `evidence/verify/`
folder, which showed four names and no text; and one failed attempt to open a
file under a wrong name. The grader ruled each immaterial by the content test
of `docs/verification.md` "Independence and the assignment". The grade also
records the grader's own exposures, among them the two full pages, read for
its check of the subject.

The report named no defect of the assignment, and the grader found none that
bears on the verdict. It ruled on three gaps the report raised: the subject
was not compared with the pages by the reviewer, which the grader did; the
release's own files were not supplied, so what the Formalization paragraph
says of the release beyond the theorem's statement is outside the verdict; and
the challenge statement was elaborated against the Mathlib that the built tree
pins.

## The claim page since the freeze

The grade called for no change. It allowed one replacement that the review
offered for precision, and the claim page carries it word for word. The
sentence read: "The base is chosen before $k$ and the ground type, so the
theorem gives $f(n,k)\le C^n+1$ for every $n$ and answers the Statement for
$k\ge3$"; it now says, after "so", "with the theorem's $(r,k)$ read as the
problem's $(k,n)$". The grade says that its verdict holds for the changed
page.

One more sentence of the Formalization paragraph differs from the reviewed
text, in the part the assignment put outside the verdict. It said that the
theorem's file differs from the release's "only in the lines that the Lean
module system needs"; it now adds the comment line that marks the file as
modified, as the target record gives it.

The rest of the reviewed paragraphs stands as reviewed.
