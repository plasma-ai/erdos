---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2
desc: Independent statement-fidelity review and grading for ten Lean targets of Hartley's tree, for Problem 393.
created: 2026-12-20T04:46:00Z
updated: 2026-12-21T00:42:30Z
---

# factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/_index|..]]

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2/grade|grade]]: Pass for the statement-fidelity report on the Problem 393 targets, with the
verdict refuted-as-stated accepted for the correspondence as the assignment
put it, the scope found full on the reading the claim page gives, and five
corrections of wording required.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2/review|review]]: The reviewer's report of 2026-12-20 on whether ten Lean targets of
Hartley's tree say what the claim page, the problem page and four result
pages say for Problem 393: verdict refuted-as-stated, because the targets
for Theorem J(b) and Proposition 8.3 state weaker bounds than the sentences
they were put forward for; the other targets found faithful, and the
leading-asymptotic question found answered in full.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity_2/` are
`mathematical_subject.md` and the reviewer's `assignment.md`; the statement
file is the `Challenge.lean` kept under `evidence/assets/statement_fidelity/`.
The review is of ten of its 18 theorems: `spread_one`, `spread_two`,
`factorial_eq_two_consecutive`, `factorial_eq_three_consecutive`,
`spread_eventually_false`, `f393_div_tendsto_one`, `two_adic_window`,
`f393_le_of_dvd`, `f393_gap_unbounded` and `f393_gap_upper`.
`mathematical_subject.md` holds the Statement of the problem page for Problem
393, the Claim and Covers paragraphs of the claim page, and the Statement
sections of the card's result pages for Theorems D, F, I and J, cut without
change from those pages as they stood at the freeze time the two records name.
The records cite lines of that file as M, lines of `Challenge.lean` as C and
lines of the report as R; a line of the report as returned, from its second
on, is 16 lines further down the filed page.

The reviewer and the grader read no file of the external tree but that copy of
its `Challenge.lean`. Each read the source of Mathlib and of Lean's core
library, at the revisions the tree pins, to fix the meaning of the names the
statements reach, and compiled no Lean. Neither compared the copy with the tree.
Both records therefore rest on two assumptions that the assignment states: that
the copy is `palomar/Challenge.lean` of the repository
`jon-hartley/brocard-ramanujan-erdos393` at revision
`d2b5a0b45561d0caf55f986a0fe3ad4dd3765498`, and that the theorems the tree's
`Solution.lean` proves have the types `Challenge.lean` writes, with every
definition those statements reach the same in both. The retained
`Challenge.lean` is byte for byte `palomar/Challenge.lean` of the held archive.
The [replay receipt](../replay_receipt.md) records that the archive matched the
repository at that revision before the build, and that each target's type and
each constant its statement reaches were found the same in the challenge and the
solution. The second finding holds on the condition the receipt states: that no
code run during the build altered what the checkers read. Neither the reviewer
nor the grader read the receipt.

Both records are filed as returned, except for added page metadata and the
separator after the first heading; no statement, argument, scope or verdict
changed.

## The verdict

The accepted verdict is refuted-as-stated, for the correspondence as the
assignment put it. The assignment's table put `f393_gap_upper` forward for
Theorem J(b) and `two_adic_window` for Proposition 8.3 without saying that the
result pages give both as weaker forms; the paragraphs of the result pages that
say so are the pages' own account of the Lean statements, and they were left
out of the cut. The reviewer found both differences from the types:
`f393_gap_upper` gives $n-f(n)\le(2+\delta)\log_2n$ from a threshold that may
depend on $\delta$, which does not yield the paper's remainder
$\log_2\log_2n+1$ or the location of the windows, and `two_adic_window`
allows two units more than the stated bound of Proposition 8.3 on integer
windows. The grade confirms both, rules that the table was fair as a list of
comparisons, and accepts the verdict because neither the Claim and Covers
paragraphs nor the table stated the weaker forms. The verdict is a finding
about the statements. It disproves no result of the paper.

The other eight targets were found faithful: the two levels of Theorem D,
Theorems B and C, the divergence of Theorem F, the limit of Theorem I, and the
construction and the unbounded gap of Theorem J(a). The rate of Theorem F, the
error term and the explicit clause of Theorem I, the two further clauses of
Theorem J(a), Theorems G and H and Propositions 8.1 and 8.4 have no target.

## Scope

The claim page records the claim as full, on the reading its Covers paragraph
gives: that the question asks for the leading asymptotic of $f$. The reviewer
and the grader each found that reading defensible and the scope accurate. The
target `f393_div_tendsto_one` gives $f(n)\sim n$; the first level is decided
exactly; and the gap $n-f(n)$ is bounded on both sides, from above in the
weaker form. The grade adds that the order of the largest gaps stays open on
these statements, and that full scope does not certify the paper's secondary
terms or the explicit thresholds of Theorems H and I.

## Exposures and rulings

The reviewer reported no exposure to excluded material. The grader read the
six pages the subject
was cut from, for its check of the cut, and saw the standing, assessment and
review sentences they carry, among them the pages' own comparisons with the
Lean statements; it records that it gave them no weight.

The grader found one surplus passage in the cut, the last paragraph of the
Statement section of the result page for Theorem F, on priority and on another
route to divergence, and ruled it immaterial by the content test of
`docs/verification.md` "Independence and the assignment". It ruled the same of
the comments in `Challenge.lean`, one of which labels the weak form: the report
derives both differences from the types. It found no other defect in the
assignment.

The commissioner reports that the reviewer and the grader each had a
general instruction file on writing style and tools in context. It contained
no text about the subject. A separate grader found this and the other
disclosed exposures immaterial to the report and grade. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/exposure_ruling|exposure ruling]]
gives the content test and the evidence for this review.

## Corrections after the grade

The grade requires five corrections of wording and says that its verdict holds
once each is made word for word and disclosed, with no second review needed
for that judgment. They were made as the grade gives them, so that in these
places the pages differ from the reviewed text, which
`mathematical_subject.md` keeps:

- on the claim page, the sentence that introduces the list of the paper's
  claims, which now gives the convention for $n\ge2$ and says that the Lean
  targets cover part of the list;
- on the claim page, the Covers sentence on Theorem J(b), which now gives the
  weaker bound of the Lean target and the two-sided display it yields;
- on the result page for Theorem I, the statement of Proposition 8.3, which now
  takes integer endpoints and gives the stated bound beside the Lean target's;
- on the result page for Theorem J, the sentence on the location of the
  windows, which now requires at least two factors and says that no target
  states the location bound;
- on the result page for Theorem J, the statement of Proposition 8.4, in two
  places, which now takes integer endpoints and uses digit sums for $d\ge0$.

The grade declines the reviewer's other proposed replacements, which would
have put the Lean coverage in place of the paper's claims.

A second independent cycle read the same ten targets against the pages with
these corrections made; its records are in
[`statement_fidelity_4/`](../statement_fidelity_4/_index.md).

No support file was returned with either record, so this folder has no `util/`
folder, which both records name.
