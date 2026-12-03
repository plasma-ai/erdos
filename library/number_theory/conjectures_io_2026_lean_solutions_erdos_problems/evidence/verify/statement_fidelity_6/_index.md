---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_6
title: Second-cycle statement-fidelity review and grade of the Conjectures.io target for Problem 354
desc: |
  The second-cycle statement-fidelity review of 2026-11-29 of the
  Conjectures.io task target for Problem 354 against its corrected claim page
  and the problem's first question, with attacks structurally different from
  the first cycle's, and its distinct grade: pass, verdict refutation-failed.
tags: []
sources: []
created: 2026-11-29T07:51:26Z
updated: 2026-11-29T07:51:26Z
---

# Second-cycle statement-fidelity review and grade of the Conjectures.io target for Problem 354

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/_index|..]]

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_6/grade|grade]]: Pass for the second-cycle report on the Problem 354 target, with the verdict
refutation-failed accepted and no correction to any page; six of its seven
attacks are ruled structurally different from the first cycle's.

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_6/review|review]]: The reviewer's second-cycle report of 2026-11-29 comparing the
Conjectures.io task target for Problem 354 with the corrected claim page and
the problem's first question, by seven attacks set against the six of the
first cycle: verdict refutation-failed, with three points of its assignment
disclosed.

***

This record assesses two pages as they stood at 2026-11-29T06:45:23Z, the
freeze, each named by its repository-relative path:

- `wiki/problems/additive_bases/E0354/claims/2026_09_11_jenw1n.md`;
- `wiki/problems/additive_bases/E0354/_index.md`.

It is a second cycle. The card's
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_2/_index|second record]]
reviewed the same target against the claim page as it stood earlier that day.
Its grade found the target to be the problem's first question answered yes and
refuted one sentence of the description, which lacked the word "positive". The
description took that grade's correction, and the grade said that a reading
with the corrected description is a new text. This record reviews that
corrected page.

The subject is the cut of the two pages that `docs/verification.md`
"Independence and the assignment" prescribes for a reviewer. From the claim
page it keeps the title, the description, the Claim section and the Covers
paragraph: these are the reading. From the problem page it keeps the title,
the description, the Statement and the Formulation: these are the question.
The standing, acceptance, certification, replay, authorship and status text,
the account of the argument and the navigation links were cut, and with them
the claim page's account of the first review.

The Lean side is public. It is formal-conjectures
(<https://github.com/google-deepmind/formal-conjectures>) at commit
`7d1a8c9912747679d0093f6d1216420c33ee5ffa`; Conjectures.io's audit patch and
task folder in <https://github.com/conjectures-io/conjectures-tasks> at the
commits the assignment names; `lean/TaskSupport.lean` of
<https://github.com/conjectures-io/conjectures-validator> at commit
`bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`; and Mathlib, Batteries, Lean's core
library and its build tool at the revisions the report and the grade list.
The statement is judged as it reads in the environment of this repository's
replay: the formal-conjectures tree with the audit patch and this card's port,
against Mathlib at revision `d13f23b723b8a846827a245b89c10fc7d3f11612`,
Batteries at revision `f2effa3d803fda822b1f97b806c47cf2adfbcbc2` and Lean
`v4.34.1`. These external versions are the ones the review and the grade rely
on.

The one claim, F1: the target of the Problem 354 task, the type of
`Erdos354.erdos_354.parts.i`, says what the claim page's reading says, and
that is the first question of the Statement with the answer yes, and that
question only.

The files filed here:
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_6/review|review]],
the reviewer's report, verdict **refutation-failed**, with what the target's
type is worked out from the task's elaborator, the audit patch, the port and
the answer mode, an explicit verdict on every item of the audit checklist and
on every canonical failure mode and named pattern, the weakest steps rederived,
seven attacks set against the six of the first cycle, and three points of the
assignment disclosed;
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_6/grade|grade]],
the distinct grade of that report, dated 2026-11-29: **pass**, verdict
**refutation-failed** accepted, the reviewer's independence upheld, the
grader's own reading of the sources confirming the target's type and the
reading, and four disagreements with the report, none of which changes the
verdict. The assignment the review answered, `assignment.md`, and the frozen
extraction it read, `extraction/` (the index `index.txt` and the two files
`01_e0354_claim.txt` and `02_e0354_problem.txt`), are retained under
[`../../assets/statement_fidelity_6/`](../../assets/statement_fidelity_6/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze with every cut marked. Within the
kept text the current pages do not differ from it.

The second-cycle requirement. `docs/verification.md` "Independent routes and
repeated review" asks that a second cycle's assignment identify the first
cycle's attacks from the frozen report and require structurally different
ones. The assignment lists six attacks of the first cycle and gives none of
its findings or verdicts; the grade finds the list faithful and neutral and
notes two minor checks of the first cycle that it leaves out. The report's
attacks are on the inference of the types of $\alpha$ and $\beta$, which the
statement does not write; on the build configuration and the task's
elaborator; on every instance and notation in scope; on drift between the
replay's revisions and the unported tree's; on degenerate cases and vacuity,
with concrete examples; on quantifier order; and on the Statement's agreement
with its own "That is" clause. The grade rules six of the seven structurally
different from the first cycle's and counts the one on quantifier order as not
new, and rules that the requirement is met.

Exposures. The review reports no exposure to excluded material and discloses
general working instructions that reached its context automatically and say
nothing about the subject. The grade rules that immaterial and independence
upheld. The grader's own exposures are recorded as well: the two full pages
with their standing, acceptance and certification text, among it the claim
page's account of the first review and of the correction; the section of the
first cycle's report on this claim, with its verdict, which its task allowed
it for the one check of the assignment's list; the same working instructions;
and the formal-conjectures support files, which it fetched for a text search.
It uses none of the first three in its finding. The grader's task named none
of the report's verdicts, findings, defects or limits. Outside their
assignments, the reviewer and the grader received the location of the working
tree, the commit behind the freeze time and working rules for the machine,
and each was asked to leave a blank line before every list; none of that
concerns the subject.

Roles. Reviewer: the statement-fidelity reviewer, in a fresh context, given
only its assignment, charged to refute, with no part in the pages, the Lean
file, the formal-conjectures statement or the first review (model: Claude Opus
5.5). Grader: a distinct grader in a fresh context, given only its grading
task, who wrote none of the pages, the assignment, the extraction or the
report and took no part in the first review (model: Claude Opus 5.5). Neither
is the reviewer or the grader of the first cycle. Commissioner and extraction
preparer: distinct from the reviewer and the grader; the extraction's index
names the source paths and the cut. Filing: the integrator of this record, who
adds page metadata and asserts nothing of its own. Author, reviewer and grader
are three distinct roles.

## What the grade accepts

The grade accepts, for the environment of this repository's replay, that the
target of the Problem 354 task says what the claim page's title, description,
Claim section and Covers paragraph say: for all positive reals
$\alpha,\beta$ with irrational ratio, every large integer is a sum of terms of
the interleaved sequence $\lfloor2^s\alpha\rfloor$, $\lfloor2^t\beta\rfloor$ at
distinct indices. It accepts that this is the first question of Problem 354,
as the problem page's Statement and Formulation state it, answered yes, and no
other question. The pass depends on no correction to any page.

The judgment concerns statements only. It does not say that any theorem is
proved, and it assesses no build, kernel replay or axiom report. It warrants no
tier, since the subject is a claim page of an outside result and not a native
claim. Under `docs/anatomy.md` "Tiers" it supplies the graded fresh-context
fidelity finding; the local rebuild and kernel replay that the same sentence
asks for are the receipt beside this record. It takes as given that the
record's file proves `Bounty.target` with the type its task gives, and that
the task's own tree is the public commit with the audit patch.

Not covered: the problem page's fidelity to erdosproblems.com; the second
question of Problem 354; the literature fact about Hegyvári's conjecture,
beyond that the target, which assumes an irrational ratio, says nothing of
rational ratios; and the answer mode of the task's own unported tree.

## The assignment's points

The report discloses three points of the assignment and the grade finds no
other defect. None leaves the verdict unsupported.

- To settle which support files the statement reaches, the reviewer read all
  of them. The grade calls it a gap in the assignment's wording, soundly
  handled, and made the same reading for its own search.
- The reviewer fetched the listing of Lean's own repository once, to find the
  build tool's files; the assignment named a listing for two other
  repositories only. The grade rules it a minor departure.
- The assignment says the answer marker is in one file; its syntax is declared
  in another beside it. The reviewer read both.

The grade also confirms that the subject consumes no claim of the corpus's
ledger.

## Filing edits

The reviewer and the grader wrote the report and the grade at their filed
paths, with repository-relative paths and no commit of this repository. In
filing, `review.md` and `grade.md` each gained page metadata before the first
heading, which is kept, and the wiki separator `***` after that heading. No
other byte, date, path, scope or verdict changed. The assignment and the
extraction are as the reviewer read them. The record names no commit, tree or
blob id of this repository and no per-file hash; the commits of
formal-conjectures, conjectures-tasks, conjectures-validator, Mathlib and
Batteries are the external versions the review and the grade rely on.

This is the sixth statement-fidelity record for the card. With it the
Problem 354 claim page rests its acceptance on a graded review of the page as
it now reads.
