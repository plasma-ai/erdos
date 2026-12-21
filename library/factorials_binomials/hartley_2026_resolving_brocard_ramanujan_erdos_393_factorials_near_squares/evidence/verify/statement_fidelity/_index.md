---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity
desc: Independent statement-fidelity review and grading for the Lean target of Theorem A in Hartley's tree, for Problem 398.
created: 2026-12-20T04:46:00Z
updated: 2026-12-21T00:42:30Z
---

# factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/_index|..]]

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity/grade|grade]]: Pass for the statement-fidelity report on the Problem 398 target, with the
verdict refutation-failed accepted, the scope found full on the integer
reading and no change to a page required.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-12-20 on whether the Lean target
`BrocardErdos.brocard_ramanujan` of Hartley's tree says what the claim page,
the problem page and the card's result page say for Problem 398: verdict
refutation-failed, the target found faithful on every point, and the
problem found answered in full on the integer reading.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity/` are
`Challenge.lean`, `mathematical_subject.md` and the reviewer's `assignment.md`.
`Challenge.lean` is the statement file of the tree, with its 18 theorems and
three definitions; this review is of one target,
`BrocardErdos.brocard_ramanujan`, and the other three reviews read the same
copy.
`mathematical_subject.md` holds the Statement of the problem page for Problem
398, the Claim paragraph of the claim page, and the Statement section of the
card's result page for Theorem A, cut without change from those pages as they
stood at the freeze time the two records name.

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

## Scope

The claim page has no Covers paragraph: it records the claim as full. The
assignment placed that scope under review. The reviewer and the grader each
found that the target answers the problem in full: it gives a solution exactly
at $n=4,5,7$, excludes every other $n$, and recovers the three pairs
$(4,5)$, $(5,11)$ and $(7,71)$ in nonnegative integers. The problem's
Statement does not say where $x$ ranges. Both read it as an integer, as the
claim page and the result page do, and the grade notes that negative roots add
no index and that a reading over the real numbers would be another question,
on which nothing is accepted.

## Exposures and rulings

The reviewer reported no exposure to excluded material. The grader disclosed
two of its own: rule
sections outside its read set that a search displayed, which hold no text about
this subject, and the three full pages, read for its check of the subject, with
the standing and review sentences they carry.

The grader found the cut wider than needed in two sentences: the last sentence
of the Claim paragraph, which sketches why the paper says the result holds, and
the last sentence of the result page's Statement section, on priority and a
cutoff. It ruled both immaterial by the content test of `docs/verification.md`
"Independence and the assignment": no finding of the report depends on them.
It found no unresolved defect in the assignment.

The commissioner reports that the reviewer and the grader each had a
general instruction file on writing style and tools in context. It contained
no text about the subject. A separate grader found this and the other
disclosed exposures immaterial to the report and grade. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/exposure_ruling|exposure ruling]]
gives the content test and the evidence for this review.

The grade calls for no change to a page. The reviewed passages stand on the
problem page, the claim page and the result page as they were reviewed.

No support file was returned with either record, so this folder has no `util/`
folder, which both records name.
