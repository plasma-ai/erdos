---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity
desc: Independent statement-fidelity review and grading for the eight Problem 122 targets.
created: 2026-12-03T00:08:00Z
updated: 2026-12-03T01:42:37Z
---

# arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/_index|..]]

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/grade|grade]]: Pass for the statement-fidelity report on the eight Problem 122 targets,
with the verdict refutation-failed accepted; one optional rewording of a
Covers sentence is given, and the verdict holds with or without it.

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-12-02 on whether the eight Lean targets of the
Problem 122 formalization say what the claim page says: verdict
refutation-failed, with a finding on each target and each Covers sentence,
one of which it calls imprecise.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity/` are
`Challenge.lean`, `mathematical_subject.md` and the reviewer's `assignment.md`.
The Challenge contains the six definitions and all eight target statements.
`mathematical_subject.md` holds the Statement, the modified Statement and the
Notes of the problem page and the Claim and Covers paragraphs of the claim
page, cut without change from those pages as they stood at the freeze time the
two records name.

The reviewer and the grader also read three files in an extracted copy of the
held [source archive](../../assets/erdos_122_formalization.tar.gz), the tree
of the `plasma-ai/erdos-122` repository at revision
`42262e6487c1194663435bba37e844311d397395`:

- [Solution.lean](https://github.com/plasma-ai/erdos-122/blob/42262e6487c1194663435bba37e844311d397395/Solution.lean)
- [Erdos122/Statement.lean](https://github.com/plasma-ai/erdos-122/blob/42262e6487c1194663435bba37e844311d397395/Erdos122/Statement.lean)
- [Erdos122/FinalAssembly.lean](https://github.com/plasma-ai/erdos-122/blob/42262e6487c1194663435bba37e844311d397395/Erdos122/FinalAssembly.lean)

The [replay receipt](../replay_receipt.md) records that the extracted archive
matched the source repository at that revision, and the retained
`Challenge.lean` is byte for byte the archive's. The copy the reviewer and the
grader read was the built tree of the receipt's run.

Both records are filed as returned, except for added page metadata and the
separator after the first heading; no statement, argument, scope or verdict
changed. The Lean files under `util/` are the reviewer's and the grader's own,
kept as they wrote them.

## Exposures and rulings

The reviewer disclosed two exposures: two general instruction files for coding
agents that were in its context, and the name of its build folder, which told
it that the development was one of several prepared that day. The grader ruled
each immaterial by the content test of `docs/verification.md` "Independence
and the assignment". The grade also records the grader's own exposures: the
same instruction files, the two full pages, read for its check of the subject,
and the external tree's one-line toolchain file.

## The claim page since the freeze

The review found one sentence of the reviewed Covers paragraph imprecise. It
read: "In that reading item 1 characterizes the nonnegative $f$ with the
property, item 2 says that the five named functions do not have it, and items
3 and 4 show that the property is not decided by the rate of growth of $f$
alone." The grade ruled it imprecise and not false, gave the review's
replacement as an optional change, and said that the verdict holds for the
page with the sentence as it stood and once the change is made word for word.
The claim page now carries that replacement, word for word.

Two more places of the Covers paragraph differ from the reviewed text, both
after the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/_index|second review]],
whose index page gives the detail. The sentence on the reading now names $f$
as real-valued and nonnegative, as that review's grade ordered. The sentence
on scope read: "The question asks which functions have the property, which is
a request for a description; the criterion is one, and this page records the
claim as partial, so the problem's standing stays open." The assignment of
this first review put the scope outside it, and its grade says that it does
not judge "whether a criterion of this kind answers the question" or "the
scope value the claim page records". The claim is recorded as partial now as
it was then, and the sentences that say so give the second review's reason.

The rest of the reviewed Claim and Covers paragraphs stands as reviewed.
