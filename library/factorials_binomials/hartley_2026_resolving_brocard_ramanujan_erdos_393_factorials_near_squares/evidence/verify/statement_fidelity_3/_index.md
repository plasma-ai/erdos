---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3
desc: Independent statement-fidelity review and grading for the two Lean targets of Hartley's tree on products of two factorials, for Problem 373.
created: 2026-12-20T04:46:00Z
updated: 2026-12-21T00:42:30Z
---

# factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/_index|..]]

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3/grade|grade]]: Pass for the statement-fidelity report on the two Problem 373 targets, with
the verdict refutation-failed accepted, the scope found partial and one
correction of wording required.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3/review|review]]: The reviewer's report of 2026-12-20 on whether two Lean targets of
Hartley's tree say what the claim page, the problem page and the card's
result page say for Corollaries 8.7 and E on Problem 373: verdict
refutation-failed, both targets found faithful, and the scope found
partial.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity_3/` are
`mathematical_subject.md` and the reviewer's `assignment.md`; the statement
file is the `Challenge.lean` kept under `evidence/assets/statement_fidelity/`.
The review is of two of its 18 theorems,
`BrocardErdos.factorial_mul_factorial_finite` and
`BrocardErdos.factorial_mul_factorial_near`. `mathematical_subject.md` holds
the Statement of the problem page for Problem 373, the Claim and Covers
paragraphs of the claim page, and the Statement section of the card's result
page for Corollary 8.7, cut without change from those pages as they stood at
the freeze time the two records name.

The reviewer and the grader read no file of the external tree but that copy of
its `Challenge.lean`. Each read the source of Mathlib, of Batteries and of
Lean's core library, at the revisions the tree pins, to fix the meaning of the
names the statements reach, and compiled no Lean. Neither compared the copy with
the tree. Both records therefore rest on two assumptions that the assignment
states: that the copy is `palomar/Challenge.lean` of the repository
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

## Scope

The claim page records the claim as partial. The reviewer and the grader each
found that scope accurate. `factorial_mul_factorial_finite` gives the
finiteness of all solutions of $n!=a_1!\,a_2!$ with $n-1>a_1\ge a_2\ge2$,
with no explicit bound. `factorial_mul_factorial_near` says that a solution
with $n-a_1\le4$ must be $(n,a_1,a_2)=(10,7,6)$; it has no lower bound on its
smallest variable, and the case it adds, a factorial of $0$, has no solution.
That $(10,7,6)$ is a solution is not part of either target and is the direct
check $8\cdot9\cdot10=6!$. Neither target treats three or more factorials, so
the problem's Statement stays beyond them.

## Exposures and rulings

The reviewer reported no exposure to excluded material. The grader read the
three pages the subject
was cut from, for its check of the cut, and saw the standing, assessment and
review sentences they carry; it records that it used none of them.

The grader applied the content test of `docs/verification.md` "Independence
and the assignment" to the cut. It allowed the outline of the proofs in the
Claim paragraph as mathematical context for reading the statements. It found
that the last sentence of the result page's Statement section, on priority and
on another route to the full problem, should have been left out, and ruled the
exposure immaterial: the report takes no attribution, result or method from
it. It found no other defect in the assignment.

The commissioner reports that the reviewer and the grader each had a
general instruction file on writing style and tools in context. It contained
no text about the subject. A separate grader found this and the other
disclosed exposures immaterial to the report and grade. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/exposure_ruling|exposure ruling]]
gives the content test and the evidence for this review.

## Correction after the grade

The grade requires one correction of wording and says that its verdict holds
once the correction is made word for word and disclosed, with no second review
needed. The first sentence of the claim page's Covers paragraph ran the Lean
theorem and the check of the solution together; it now reads as the grade
gives it, in four sentences that separate the finiteness, the absence of a
bound, the implication for $n-a_1\le4$ and the check that $(10,7,6)$ is a
solution. In that place the claim page differs from the reviewed text, which
`mathematical_subject.md` keeps. The Claim paragraph, the second Covers
sentence and the result page stand as they were reviewed.

No support file was returned with either record, so this folder has no `util/`
folder, which both records name.
