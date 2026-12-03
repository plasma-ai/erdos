---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity
desc: Independent statement-fidelity review and grading for the five Problem 535 targets.
created: 2026-12-03T07:26:00Z
updated: 2026-12-03T07:25:49Z
---

# integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/_index|..]]

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/grade|grade]]: Pass for the statement-fidelity report on the five Problem 535 targets, with
the verdict refutation-failed accepted, the scope found full and no change
to a page required; four points about the assignment are resolved.

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-12-03 on whether the five Lean targets of the
Problem 535 formalization say what the claim page says: verdict
refutation-failed, each target found faithful, and the question found
answered in full in the sense the claim states.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity/` are
`Challenge.lean`, `mathematical_subject.md` and the reviewer's `assignment.md`.
The Challenge contains the definitions and all five target statements.
`mathematical_subject.md` holds the Statement and Formulation of the problem
page, two paragraphs of that page on what Erdős's papers say, and the Claim and
Covers paragraphs of the claim page, cut without change from those pages as
they stood at the freeze time the two records name.

The reviewer and the grader also read six files in an extracted copy of the
held [source archive](../../assets/erdos_535_formalization.tar.gz), the tree
of the `plasma-ai/erdos-535` repository at revision
`f71f5b894d008b4ddafe13754b350b7fb3417692`:

- [Solution.lean](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/Solution.lean)
- [Erdos535/Statement.lean](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/Erdos535/Statement.lean)
- [Erdos535/OptimalBase.lean](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/Erdos535/OptimalBase.lean)
- [Erdos535/SharpUpper.lean](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/Erdos535/SharpUpper.lean)
- [Erdos535/StrongSharp.lean](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/Erdos535/StrongSharp.lean)
- [Erdos535/FinalAssembly.lean](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/Erdos535/FinalAssembly.lean)

The [Comparator and build record](../comparator_record.md) records that the
extracted archive matched the source repository at that revision, and the
retained `Challenge.lean` is byte for byte the archive's. The copy the
reviewer and the grader read was the built tree of that record.

Both records are filed as returned, except for added page metadata and the
separator after the first heading; no statement, argument, scope or verdict
changed. The Lean files under `util/` are the reviewer's and the grader's own,
kept as they wrote them.

## Scope

The assignment placed the scope under review: the claim page records the claim
as full, and the reviewer and the grader each judged whether the targets
answer the question as the problem's Statement poses it. Both found that they
do, in full, in the sense the Covers paragraph states. The grade gives the
finding in words the claim page quotes: "The Statement asks for an estimate of
$f_r(N)$, and the targets give the estimate Erdős conjectured, the upper bound
of the order of his lower bound, together with the limit of
$\log f_r(N)\cdot\log\log N/\log N$ whose existence he expected, so the claim
answers the question in full. They do not give the value of $b_r$."

## Exposures and rulings

The reviewer disclosed three exposures: the first lines of other declarations
in three modules it was allowed to read, and one documentation string there;
the compiled modules that importing `Solution` loads; and general instruction
files for coding agents that were in its context. The grader ruled each
immaterial by the content test of `docs/verification.md` "Independence and the
assignment". The grade also records the grader's own exposures, among them the
two full pages, read for its check of the subject.

The grader resolved four points about the assignment and found that none
leaves the verdict unsupported. Four blocks of the subject come from the
problem page's Current assessment; they report what Erdős's papers say and
carry no standing text. The assignment says that all five items are stated in
terms of $b_r$, where items 1 and 3 do not name it. One section limits reading
to the repeated definitions in three modules that another section lists whole.
And the assignment's table maps the sentence that $b_r$ is finite to the
definitions, where it follows from the targets: the grader shows, with a
compiled file of its own under `util/`, that item 5 alone entails it.

The grade calls for no change to a page. The reviewed Claim and Covers
paragraphs stand on the claim page as they were reviewed.
