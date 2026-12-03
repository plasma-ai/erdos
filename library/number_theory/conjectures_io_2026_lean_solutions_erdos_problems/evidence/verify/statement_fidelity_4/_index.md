---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_4
title: Statement-fidelity review and grade of the Conjectures.io targets for Problems 96, 653, 416 and 1062
desc: |
  The statement-fidelity review of 2026-11-29 of the Conjectures.io task
  targets for Problems 96, 653, 416 and 1062 against their claim pages'
  readings and their problems' questions, and its distinct grade: pass on each
  of the four claims, verdict refutation-failed, with two phrases of the
  Problem 1062 claim page's Scope paragraph corrected as the grade gives them.
tags: []
sources: []
created: 2026-11-29T07:05:43Z
updated: 2026-11-29T07:20:47Z
---

# Statement-fidelity review and grade of the Conjectures.io targets for Problems 96, 653, 416 and 1062

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/_index|..]]

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_4/grade|grade]]: Pass for the report on each of the four claims, with the verdict
refutation-failed accepted for each; for the Problem 1062 target the
acceptance is conditional on two corrections to the claim page's Scope
paragraph, given here. Six defects of the assignment and the extraction are
resolved.

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_4/review|review]]: The reviewer's report of 2026-11-29 comparing four Conjectures.io task
targets, for Problems 96, 653, 416 and 1062, with their claim pages' readings
and their problems' questions: verdict refutation-failed for each of the four
claims, with four wording findings left outside its verdicts and two defects
of its assignment disclosed.

***

This record assesses eight pages as they stood at 2026-11-29T05:53:48Z, the
freeze, each named by its repository-relative path:

- `wiki/problems/distance_problems/E0096/claims/2026_09_10_kruer_kohlmeyer.md`
  and `wiki/problems/distance_problems/E0096/_index.md`;
- `wiki/problems/distance_problems/E0653/claims/2026_09_15_gus.md` and
  `wiki/problems/distance_problems/E0653/_index.md`;
- `wiki/problems/arithmetic_functions/E0416/claims/2026_09_14_kruer_kohlmeyer.md`
  and `wiki/problems/arithmetic_functions/E0416/_index.md`;
- `wiki/problems/integer_sequences/E1062/claims/2026_09_21_jenw1n.md` and
  `wiki/problems/integer_sequences/E1062/_index.md`.

The subject is the cut of them that `docs/verification.md` "Independence and
the assignment" prescribes for a reviewer. From each claim page it keeps the
title, the description and the Claim section, for Problems 96 and 653 the
section on the formal statement, for Problem 416 the Covers paragraph and for
Problem 1062 the Scope paragraph: these are the readings. From each problem
page it keeps the title, the description, the Statement and, for Problem 416,
the Formulation: these are the questions. The standing, acceptance,
certification, replay, authorship and status text, the accounts of the
arguments, the Submission notes and the navigation links were cut.

The Lean side is public. It is formal-conjectures
(<https://github.com/google-deepmind/formal-conjectures>) at commit
`7d1a8c9912747679d0093f6d1216420c33ee5ffa`, and, for the later statement the
Problem 653 claim page compares with, at commit
`6fbb54f24ccc2e64dcfaffc28c58950e377110d2`; Conjectures.io's audit patch and
task folders in <https://github.com/conjectures-io/conjectures-tasks> at the
commits the assignment names; `lean/TaskSupport.lean` of
<https://github.com/conjectures-io/conjectures-validator> at commit
`bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`; and Mathlib, Batteries and Lean's
core library at the revisions the report and the grade list. Each statement is
judged as it reads in the environment of this repository's replay: the
formal-conjectures tree with the audit patch and this card's port, against
Mathlib at revision `d13f23b723b8a846827a245b89c10fc7d3f11612`, Batteries at
revision `f2effa3d803fda822b1f97b806c47cf2adfbcbc2` and Lean `v4.34.1`. These
external versions are the ones the review and the grade rely on.

The four claims. Each is that the Lean statement says what the claim page's
reading says, and that this is the problem's question with the stated answer.

| Claim | The Lean statement                                                                 | The stated answer                                                                      |
| ----- | ---------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| F1    | The Problem 96 task's target, the negation of the type of `Erdos96.erdos_96`       | No, to the Statement                                                                   |
| F2    | The Problem 653 task's target, the type of `Erdos653.erdos_653`                    | Yes, to the Statement                                                                  |
| F3    | The Problem 416 task's target, the type of `Erdos416.erdos_416.parts.i`            | Yes, to the first question of the Statement, and only it                               |
| F4    | The Problem 1062 task's target, the type of `Erdos1062.erdos_1062.parts.ii`        | Yes, to the second question; the first only as far as the Scope paragraph says         |

The files filed here:
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_4/review|review]],
the reviewer's report, verdict **refutation-failed** for each of the four
claims, with what each target's type is worked out from the task's elaborator,
the audit patch, the port and the answer option, every definition unfolded to
formal-conjectures', Mathlib's and Lean core's objects, an explicit verdict on
every item of the audit checklist and on every canonical failure mode and named
pattern for each claim, the weakest steps rederived and the strongest attacks
given, and two defects of the assignment disclosed;
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_4/grade|grade]],
the distinct grade of that report, dated 2026-11-29: **pass** on each of the
four claims, the reviewer's independence upheld, six defects of the assignment
and the extraction resolved, the grader's own reading of the sources
confirming each target's type and each reading, and four disagreements with
the report, one of which leads to the correction on Problem 1062. The
assignment the review answered, `assignment.md`, and the frozen extraction it
read, `extraction/` (the index `index.txt` and the eight files
`01_e0096_claim.txt` to `08_e1062_problem.txt`), are retained under
[`../../assets/statement_fidelity_4/`](../../assets/statement_fidelity_4/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze with every cut marked. Within the
kept text the current pages differ from it in one paragraph, the Scope
paragraph of the Problem 1062 claim page, which takes the grade's two
corrections.

Exposures. The review reports no exposure to excluded material and discloses
two facts: general working instructions that reached its context automatically
and say nothing about the subject; and three public files of
formal-conjectures at the pinned commit that its assignment did not name, two
root files read for their import lists and one file that no statement reaches.
The grade rules each immaterial and independence upheld. The grader's own
exposures are recorded as well: the eight full pages with their standing,
replay and certification text, which it read to check the extraction and uses
nowhere in its finding; the same working instructions; and one listing of
this record's folder, which its task forbade and which showed only the
report. The grader's task named none of the report's verdicts, findings,
defects or limits; it asked the grader to find and rule on whatever the report
states. Outside their assignments, the reviewer and the grader received the
location of the working tree, the commit behind the freeze time and working
rules for the machine, none of which concerns the subject. The four statements
had no earlier fresh-context review, so the grade rests on this report alone
and on no second cycle.

Roles. Reviewer: the statement-fidelity reviewer, in a fresh context, given
only its assignment, charged to refute, with no part in the pages, the Lean
files or the formal-conjectures statements (model: Claude Opus 5.5). Grader: a
distinct grader in a fresh context, given only its grading task, who wrote none
of the pages, the assignment, the extraction or the report (model: Claude Opus
5.5). Commissioner and extraction preparer: distinct from the reviewer and the
grader; the extraction's index names the source paths and the cut. Filing: the
integrator of this record, who adds page metadata, applies the grade's
corrections and asserts nothing of its own. Author, reviewer and grader are
three distinct roles.

## What the grade accepts

The grade accepts, for the environment of this repository's replay:

- **F1.** The Problem 96 task's target says that the maximum number of
  unit-distance pairs among $n$ points of the plane in strictly convex
  position is not $O(n)$. That is what the claim page's section on the formal
  statement says, and it is the answer no to the Statement.
- **F2.** The Problem 653 task's target says that the maximum number $g(n)$ of
  distinct values of the per-point counts of distinct distances satisfies
  $g(n)\ge(1-o(1))n$. The page describes the count's self-distance and its
  change at the later formal-conjectures commit rightly, and the target is the
  answer yes to the Statement.
- **F3.** The Problem 416 task's target says that $V(2x)/V(x)\to2$ as real
  $x\to\infty$, with $V(x)$ the number of totient values in $[1,x]$. That is
  the answer yes to the first question and to no other, and the Covers
  sentences hold for scales $c>0$.
- **F4.** The Problem 1062 task's target says that $f(n)/n$ converges to an
  irrational limit, with $f(n)$ the largest size of a subset of
  $\{1,\ldots,n\}$ in which no element divides two others. That settles the
  second question exactly. It answers the first only as $f(n)=(l+o(1))n$ with
  $l$ not determined, and the grade accepts the Scope paragraph's opening
  sentence and its sentence on the claim value only as corrected, as the next
  section says.

The judgment concerns statements only. It does not say that any theorem is
proved, and it assesses no build, kernel replay or axiom report. It warrants no
tier, since the subjects are claim pages of outside results and not native
claims. Under `docs/anatomy.md` "Tiers" it supplies the graded fresh-context
fidelity finding; the local rebuild and kernel replay that the same sentence
asks for are the receipts beside this record. It also takes as given that each
record's file proves `Bounty.target` with the type its task gives, which is the
replay's check and not this record's.

Not covered: the records' other theorems, among them the theorem with explicit
sizes on the Problem 96 claim page and the exact formula and the series on the
Problem 1062 claim page, whose Lean statements the review did not read; the
problem pages' Formalization paragraphs and later sections; what the pages say
of outside sources, among them the literature bounds, the curator's remark and
the write-ups' authors and dates; and the dates of formal-conjectures commits.

**The answer in the task's own tree.** Three of the claim pages say that the
task fixed the statement's open answer to true. The grade accepts each claim
for the replay's tree, where the answer marker is `True`, and does not accept
the attribution to the task. In the task's own unported tree two libraries
build the same problem files, one of them with the option that postpones the
answer, and the grader finds that the build tool at that tree's version
resolves a problem file to the last library declared, which is that one. The
grader did not trace the task's own build, so it calls this a strong
indication and not a proof. It touches no verdict, since each statement is
judged in the replay's tree, where the port removes that library. The grade
recommends the words "in the corpus's replay" for those sentences and does not
require them; the pages keep their wording, and this paragraph records the
point. For the same reason the grade notes that the Problem 653 claim page's
words on a port that touches neither the file nor the definitions it reaches
are right for those files and leave out the one change of the port that bears
on the target's type. The card's fifth record takes the answer mode up again for
its own tasks, and its grade settles it there from the task folders' records.

**The corrections on Problem 1062.** On the claim page as reviewed, the Scope
paragraph opened "Full for the erdosproblems.com wording, which asks how large
$f(n)$ can be and whether $\lim f(n)/n$ is irrational." and described the claim
value as "a yes to the irrationality question together with a determination of
the size in asymptotic form". The report found that the target alone does not
support "Full", since it leaves the limit undetermined, and left the verdict
as it was because the paragraph's later sentences say "only in asymptotic
form". The grade rules both phrases part of the reading and rules that they
say more than the target gives. It accepts **refutation-failed** on F4 with
two replacements, which the claim page carries word for word and its
Acceptance paragraph discloses: the opening sentence gains "on the reading
that the asymptotic form $f(n)=(l+o(1))n$ answers the first question; the
replayed target does not give the value of $l$", and the claim-value phrase
reads "a yes to the irrationality question together with the asymptotic form
$f(n)=(l+o(1))n$, with $l$ irrational and not otherwise determined by the
target". A further rewording of a claim page's title, description, Claim,
Covers, Scope or formal-statement text would be a change to an examined
reading, which this grade would not cover.

## The assignment's defects

The report discloses two defects of the assignment and the grade finds four
more, in the assignment and the extraction. The grade rules that none leaves a
verdict unsupported.

- The assignment gave no way to find formal-conjectures' files. The reviewer
  followed the imports through two root files outside the folders the
  assignment names, and fetched one file that no statement reaches; the grader
  finds the handling sound.
- The allowed material does not settle which answer option governs in the
  task's own tree. The reviewer judged in the replay's tree, as the assignment
  directs; the grader took the point further, as the section above says. The
  assignment also did not clearly allow the build tool's source, which that
  needs.
- The extraction cut more of the problem pages than the rule requires:
  Problem 1062's section on the accepted proof, a mathematical section, and
  all four Formalization paragraphs. The claims take their questions from the
  Statement and the Formulation, so no verdict needed them; the grade does not
  cover them.
- One cut inside the Problem 96 claim page's section on the formal statement
  removed, under a reason about verification records, a sentence that says the
  statement reads the same at a later formal-conjectures commit. The sentence
  was outside the claim; the grader checked it and found it true.
- The assignment's summary of the Problem 1062 Scope paragraph left out its
  opening sentence. The table's definition of the reading and the reviewer's
  own attack on that sentence cure it.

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

This is the fourth statement-fidelity record for the card. It covers the four
records named above, and each of the four claim pages now rests its acceptance
on it.
