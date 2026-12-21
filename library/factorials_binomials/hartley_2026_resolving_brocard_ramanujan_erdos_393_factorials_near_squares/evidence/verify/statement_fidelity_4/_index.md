---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4
desc: Second independent statement-fidelity review and grading for ten Lean targets of Hartley's tree, for Problem 393.
created: 2026-12-20T05:17:00Z
updated: 2026-12-21T00:42:30Z
---

# factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/_index|..]]

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/grade|grade]]: Pass for the second-cycle statement-fidelity report on the Problem 393
targets, with the verdict refutation-failed accepted, the scope found full
on the reading the claim page gives, the second-cycle attacks found
distinct and no change to a page required.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/review|review]]: The reviewer's report of 2026-12-20, a second independent cycle, on whether
ten Lean targets of Hartley's tree say what the claim page, the problem
page and four result pages say for Problem 393: verdict
refutation-failed, every target found faithful at the strength the pages
give it, and the leading-asymptotic question found answered in full.

***

## Subject custody

The retained review inputs under `evidence/assets/statement_fidelity_4/` are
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
The cut of the result page for Theorem F stops before that section's last
paragraph, on priority and on another route to divergence. A line of the
report as returned, from its second on, is 15 lines further down the filed
page, and a line of the grade 14.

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

Both records and the two programs under `util/` are filed as returned, except
for added page metadata and the separator after the first heading of each
record; no statement, argument, scope or verdict changed.

## The second cycle

This review is a second independent cycle on the ten targets, by a fresh
reviewer and a distinct grader. The
[first cycle](../statement_fidelity_2/_index.md) read the same targets against
the claim page and the result pages for Theorems I and J as they stood before
the corrections its grade required, and against a table that put two targets
forward for sentences stronger than they state. Here the reviewed pages carry
those corrections, and the assignment's table puts `f393_gap_upper` and
`two_adic_window` forward for the weaker forms the pages give them, with a
separate row saying that no target is put forward for each stronger sentence
of the paper.

The assignment gives the first cycle's six attack routes and neither its verdict
nor its report, and requires three attacks that cycle did not use: a computed
reproduction, a mutation of every target, and an attack on the scope from the
problem's side. The reviewer's `util/check.py` makes two searches, one written
from the problem's Statement and one from `Challenge.lean`, and compares the
minima for $2\le n\le23$ and the Lean predicates for all $n$ and widths from 0
to 23, the empty cases at $n=0,1$ among them. Its finite tests cover the two
levels of Theorem D, Theorems B and C for $0\le x\le10000$, the divisibility
implication of Theorem J(a), and Proposition 8.3 for $1\le a\le b\le18$. It
found no discrepancy. These tests establish no limit, eventual bound or
unboundedness. The report also tests a stronger and a weaker version of each
target against the pages' words. The report explains how its three attacks
differ from the six routes. The grader ran the program, found its output to be
the output the report prints, made a count of its own (`util/recount.py`), and
accepted all three attacks as distinct. The grader did not read the first
cycle's report and took the assignment's account of its routes. From this
folder, the programs run as `python3 -I util/check.py` and `python3 -I
util/recount.py`. The first raises an error on a failed comparison and the
second on a failed power bound; the minima, totals and tight cases the second
prints are to be compared with the ones the grade gives.

## The verdict

The accepted verdict is refutation-failed. All ten targets were found to say
what the pages put them forward for, at the strength the pages give: the two
levels of Theorem D, with `spread_one` and `spread_two` taken together for the
second; Theorems B and C; the divergence of Theorem F; the limit of Theorem I;
the construction and the unbounded gap of Theorem J(a); Theorem J(b) in the
weaker form $n-f(n)\le(2+\delta)\log_2n$; and Proposition 8.3 in the weaker
form $b-a\ge n-s_2(n)-\lfloor\log_2b\rfloor-2$. Each row of the table that
says no target is put forward was checked against all 18 statements and
stands: the rate of Theorem F, the error term and the explicit clause of
Theorem I, the stated bound of Proposition 8.3, the two further clauses of
Theorem J(a), the stated bound and the location clause of Theorem J(b),
Theorems G and H and Propositions 8.1 and 8.4 have no target.

## Scope

The claim page records the claim as full, on the reading its Covers paragraph
gives: that the question asks for the leading asymptotic of $f$. The reviewer
tested that reading against other things the question could ask, and the
reviewer and the grader each found the scope accurate. The grade lists what
full scope does not cover on these statements: the sharp remainder of Theorem
J(b), the order of the largest gaps, whether the gap returns to 2 infinitely
often, the levels beyond the first two, the location of the windows and the
explicit thresholds of Theorems H and I.

## Exposures and rulings

The reviewer disclosed no exposure beyond the assignment's account of the
first cycle's routes, which the rule for a second cycle requires. The grader
records two. Its reading of the sections it was allowed in `docs/anatomy.md`
and `docs/lean_authoring.md` also returned general text between them, which it
calls a reading error and from which it took no rule or premise. And its
comparison of the cut with the six pages showed it their standing and review
sentences, among them the first cycle's verdict and the account of its
findings; it records that it set them aside and used the assignment's section
on the first cycle alone.

The grader ruled the comments in `Challenge.lean` immaterial to independence,
found the omission of the last paragraph of the Statement section for Theorem
F to remove nothing the statement needs, and found no defect in the
assignment.

The commissioner reports that the reviewer and the grader each had a
general instruction file on writing style and tools in context. It contained
no text about the subject. A separate grader found this and the other
disclosed exposures immaterial to the report and grade. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/exposure_ruling|exposure ruling]]
gives the content test and the evidence for this review.

## Corrections after the grade

The grade requires no change to a page. It notes that the reviewer's
biconditional wording for Theorems B and C is an optional clarification and no
condition of the grade.
