---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope
desc: Second-cycle review and grading of the Problem 122 claim as an answer to the whole question.
created: 2026-12-03T01:42:00Z
updated: 2026-12-03T01:42:37Z
---

# arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/_index|..]]

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/grade|grade]]: Pass for the second-cycle report on the Problem 122 claim taken as a full
answer: the finding that the targets answer the question in part is upheld,
two changes to the Covers paragraph are given, and two minor defects of the
assignment are resolved.

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/review|review]]: The second-cycle reviewer's report of 2026-12-03 on the Problem 122 claim
taken as a full answer: verdict refuted-as-stated in its assignment's sense,
the Lean target found to be the Statement's property for nonnegative f, and
the question found answered in part.

***

## What this record is

A second cycle, after the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/_index|statement-fidelity review]]
of the same eight Lean targets. It was commissioned while the claim page
recorded the claim as a full answer to Problem 122, and it asked two things
the first review did not: whether the Lean target is the property of the
problem's modified Statement, and whether the targets answer the question as
the Statement poses it.

The review's verdict is refuted-as-stated, in the sense its assignment fixes:
no Lean statement is shown false, and the claim, taken as a full answer, says
more than its targets give. The grade is a pass and upholds the finding that
the targets answer the question in part. After the grade the claim was
recorded as partial, and it stays accepted on the first review, which a
partial claim needs.

## Subject custody

The retained review inputs under `evidence/assets/full_scope/` are
`Challenge.lean`, `mathematical_subject.md` and the reviewer's `assignment.md`.
`mathematical_subject.md` holds the Statement, the modified Statement and the
Notes of the problem page and the Claim and Covers paragraphs of the claim
page, cut without change from those pages as they stood at the freeze time the
two records name, when the claim was recorded as full.

The reviewer and the grader also read two files in an extracted copy of the
held [source archive](../../assets/erdos_122_formalization.tar.gz), the tree
of the `plasma-ai/erdos-122` repository at revision
`42262e6487c1194663435bba37e844311d397395`:

- [Solution.lean](https://github.com/plasma-ai/erdos-122/blob/42262e6487c1194663435bba37e844311d397395/Solution.lean)
- [Erdos122/Statement.lean](https://github.com/plasma-ai/erdos-122/blob/42262e6487c1194663435bba37e844311d397395/Erdos122/Statement.lean)

The [replay receipt](../replay_receipt.md) records that the extracted archive
matched the source repository at that revision, and the retained
`Challenge.lean` is byte for byte the archive's.

Both records are filed as returned, except for added page metadata, the
separator after the first heading, and the target of one link in the report:
its three quotations of the Covers paragraph carry the paragraph's link to the
problem page, one of them with the target abbreviated, and each now gives the
target in the form that resolves from the library. No statement, argument,
scope or verdict changed. The Lean file under `util/` is the grader's own,
kept as written.

## Exposures, defects and rulings

The reviewer disclosed two exposures: general instruction files for coding
agents that were in its context, and a test of whether its own report folder
existed. The grader ruled each immaterial by the content test of
`docs/verification.md` "Independence and the assignment". The grade also
records the grader's own exposures, among them the two full pages, read for
its check of the subject, and most of the first review's report, read for its
check of the assignment.

The grader found two defects of the assignment and ruled both minor and
immaterial. Its list of the first cycle's attacks left out that cycle's check
of the sentence on the reading, which led to one repeated check. And it told
the reviewer that the claim had earlier been recorded as partial and that one
sentence had since been reworded, which is history of the page's standing
that the reviewer did not need.

## The claim page since the freeze

The grade ordered two changes to the Covers paragraph. The first is made word
for word: the reading now reads "$f$ is real-valued and nonnegative, the
locations $x$ are real". The second replaced the sentence on scope, which
read: "The question asks which functions have the property; the criterion of
item 1 is the answer in this reading, and this page records the claim as
full, so the problem's standing is solved in this reading and no other." The
grade's replacement kept the claim recorded as full, stated as the corpus's
decision, which the grade "neither confirms nor reverses". The claim was then
recorded as partial. The claim page keeps the first two sentences of the
grade's replacement word for word, and then gives the grade's finding as the
reason for the partial scope; those closing sentences are the page's own and
are not reviewed text. The list of what the claim does not address now also
names functions that take negative values, after the same finding.

The rest of the reviewed Claim and Covers paragraphs stands as reviewed.
