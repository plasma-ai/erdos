---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_3
title: Statement-fidelity review and grade of the Conjectures.io targets for Problems 196, 272, 18 and 859
desc: |
  The statement-fidelity review of 2026-11-29 of the Conjectures.io task
  targets for Problems 196, 272, 18 and 859 against their claim pages'
  readings and their problems' questions, and its distinct grade: pass on each
  of the four claims, verdict refutation-failed, with one clause of the
  Problem 859 claim page's description corrected as the grade gives it.
tags: []
sources: []
created: 2026-11-29T06:48:12Z
updated: 2026-11-29T06:48:12Z
---

# Statement-fidelity review and grade of the Conjectures.io targets for Problems 196, 272, 18 and 859

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/_index|..]]

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_3/grade|grade]]: Pass for the report on each of the four claims, with the verdict
refutation-failed accepted for each; for the Problem 859 target the
acceptance is for the reading with one clause of the claim page's
description corrected as given here. Three defects of the assignment are
resolved.

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_3/review|review]]: The reviewer's report of 2026-11-29 comparing four Conjectures.io task
targets, for Problems 196, 272, 18 and 859, with their claim pages' readings
and their problems' questions: verdict refutation-failed for each of the four
claims, with a wording point on the Problem 859 description left outside its
verdict and two defects of its assignment disclosed.

***

This record assesses eight pages as they stood at 2026-11-29T05:53:48Z, the
freeze, each named by its repository-relative path:

- `wiki/problems/additive_combinatorics/E0196/claims/2026_09_09_kruer_kohlmeyer.md`
  and `wiki/problems/additive_combinatorics/E0196/_index.md`;
- `wiki/problems/additive_combinatorics/E0272/claims/2026_09_09_jenw1n.md` and
  `wiki/problems/additive_combinatorics/E0272/_index.md`;
- `wiki/problems/divisors/E0018/claims/2026_09_16_jenw1n.md` and
  `wiki/problems/divisors/E0018/_index.md`;
- `wiki/problems/divisors/E0859/claims/2026_09_18_kruer_kohlmeyer.md` and
  `wiki/problems/divisors/E0859/_index.md`.

The subject is the cut of them that `docs/verification.md` "Independence and
the assignment" prescribes for a reviewer. From each claim page it keeps the
title, the description and the Claim section, for Problems 272 and 18 the
Covers paragraph and for Problem 859 the section "The formal statement": these
are the readings. From each problem page it keeps the title, the description,
the Statement and, for Problem 272, the Formulation: these are the questions.
Problem 196's page has no Formulation, and the cut keeps the sentences of its
Status paragraph that compare the formal statement with the wording, which the
review attacked as well. The standing, acceptance, certification, replay,
authorship and status text, the accounts of the arguments, the Submission
notes and the navigation links were cut.

The Lean side is public. It is formal-conjectures
(<https://github.com/google-deepmind/formal-conjectures>) at commit
`7d1a8c9912747679d0093f6d1216420c33ee5ffa`, and, for the file the Problem 859
claim page cites, at commit `6fbb54f24ccc2e64dcfaffc28c58950e377110d2`;
Conjectures.io's audit patch and task folders in
<https://github.com/conjectures-io/conjectures-tasks> at the commits the
assignment names; `lean/TaskSupport.lean` of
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

| Claim | The Lean statement                                                                       | The stated answer                                                          |
| ----- | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| F1    | The Problem 196 task's target, the negation of the type of `Erdos196.erdos_196`          | No, to the Statement                                                       |
| F2    | The Problem 272 task's target, the type of `Erdos272.erdos_272.variants.szabo_strong`    | No answer to the Statement's question: the result the Claim section states |
| F3    | The Problem 18 task's target, the type of `Erdos18.erdos_18b`                            | Yes, to the second question of the Statement, and only it                  |
| F4    | The Problem 859 task's target, the negation of the type of `Erdos859.erdos_859`          | No, to the Statement                                                       |

The files filed here:
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_3/review|review]],
the reviewer's report, verdict **refutation-failed** for each of the four
claims, with what each target's type is worked out from the task's elaborator,
the audit patch, the port and the answer option, every definition unfolded to
formal-conjectures', Mathlib's and Lean core's objects, an explicit verdict on
every item of the audit checklist and on every canonical failure mode and named
pattern for each claim, the weakest steps rederived and the strongest attacks
given, and two defects of the assignment disclosed;
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_3/grade|grade]],
the distinct grade of that report, dated 2026-11-29: **pass** on each of the
four claims, the reviewer's independence upheld, three defects of the
assignment resolved, the grader's own reading of the sources confirming each
target's type and each reading, and three disagreements with the report, one
of which leads to the correction on Problem 859. The assignment the review
answered, `assignment.md`, and the frozen extraction it read, `extraction/`
(the index `index.txt` and the eight files `01_e0196_claim.txt` to
`08_e0859_problem.txt`), are retained under
[`../../assets/statement_fidelity_3/`](../../assets/statement_fidelity_3/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze with every cut marked. Within the
kept text the current pages differ from it in one place, the clause of the
Problem 859 claim page's description that takes the grade's correction.

Exposures. The review reports no exposure to excluded material and discloses
four facts: general working instructions that reached its context
automatically and say nothing about the subject; the public listing of
formal-conjectures' file names at the pinned commit, which its assignment did
not allow and which it fetched to find the defining files; the message that
commissioned it, which held working facts only; and a section of a rule page
outside the one it was sent to. The grade rules each immaterial and
independence upheld. The grader's own exposures are recorded as well: the
eight full pages with their standing, replay and certification text, which it
read to check the extraction and uses nowhere in its finding; the same working
instructions; and one listing of this record's folder, which its task forbade
and which showed only the report. The grader's task named none of the report's
verdicts, findings, defects or limits; it asked the grader to find and rule on
whatever the report states. Outside their assignments, the reviewer and the
grader received the location of the working tree, the commit behind the freeze
time and working rules for the machine, none of which concerns the subject.
The four statements had no earlier fresh-context review, so the grade rests on
this report alone and on no second cycle.

Roles. Reviewer: the statement-fidelity reviewer, in a fresh context, given
only its assignment, charged to refute, with no part in the pages, the Lean
files or the formal-conjectures statements (model: Claude Opus 5.5). Grader: a
distinct grader in a fresh context, given only its grading task, who wrote none
of the pages, the assignment, the extraction or the report (model: Claude Opus
5.5). Commissioner and extraction preparer: distinct from the reviewer and the
grader; the extraction's index names the source paths and the cut. Filing: the
integrator of this record, who adds page metadata, applies the grade's
correction and asserts nothing of its own. Author, reviewer and grader are
three distinct roles.

## What the grade accepts

The grade accepts, for the environment of this repository's replay, in the
default answer mode:

- **F1.** The Problem 196 task's target says that some permutation of the
  natural numbers has no monotone four-term arithmetic progression. That is the
  claim page's reading and the answer no to Problem 196 as stated. Each
  sentence of the problem page's clause-by-clause comparison holds.
- **F2.** The Problem 272 task's target says that $t(N)=N^2/2+O(N)$ for the
  Statement's own $t(N)$ with distinct sets, the subtraction taken in the
  reals and the bound two-sided. It answers yes whether
  $t(N)=\binom N2+O(N)$, and it does not answer the Statement's question of
  the exact value, as the page says.
- **F3.** The Problem 18 task's target says that $h(n!)<n^{o(1)}$, with $h$
  read so that a new set of divisors may be chosen for each integer. That is
  the answer yes to the second question of Problem 18, and to no other.
- **F4.** The Problem 859 task's target is a negation, and it says that no
  constants $c_1,c_2>0$ give $d_t\sim c_1/(\log t)^{c_2}$. Every density $d_t$
  exists, by an elementary argument, so that is the answer no to Problem 859.
  This acceptance is for the reading with the description corrected, as the
  next section says.

The judgment concerns statements only. It does not say that any theorem is
proved, and it assesses no build, kernel replay or axiom report. It warrants no
tier, since the subjects are claim pages of outside results and not native
claims. Under `docs/anatomy.md` "Tiers" it supplies the graded fresh-context
fidelity finding; the local rebuild and kernel replay that the same sentence
asks for are the receipts beside this record. It also takes as given that each
record's file proves `Bounty.target` with the type its task gives, which is the
replay's check and not this record's.

Not covered: the accounts of the proofs; the explicit bounds on the Problem
272 claim page and the two estimates on the Problem 859 claim page, whose Lean
statements the review did not read; the literature sentences, among them the
one on [DEGS77], the attribution of the linear-error question to Szabó and the
reported small values; what the bounty site's own build or record contains;
and the cut sentences of the problem pages that describe the formal
statements. Where a page says that the statement at the commit the bounty site
pinned has its answer fixed to true, the grade covers that for the replay's
tree only: the task's own unported tree also builds the same files in a second
library that postpones the answer, and which of the two governs there was not
established.

**The correction on Problem 859.** On the claim page as reviewed, the
description said that the density "is asymptotic to no constant times a power
of $\log t$". The report called that a summary's looseness. The grade rules it
part of the reading, and rules that as written it claims more than the target,
which excludes only $c_1/(\log t)^{c_2}$ with $c_1,c_2>0$. The grade gives the
replacement, "is asymptotic to no $c_1/(\log t)^{c_2}$ with constants
$c_1,c_2>0$", and says that its acceptance of F4 takes effect when the
correction is made and disclosed on the page as the place where the current
text differs from the reviewed text. The claim page carries the replacement
word for word, and its Acceptance paragraph discloses it. A further rewording
of a claim page's title, description, Claim, Covers or formal-statement text
would be a change to an examined reading, which this grade would not cover.

## The assignment's defects

The report discloses two defects of the assignment and the grade finds one
more. The grade rules that none leaves a verdict unsupported.

- The assignment allowed any file of formal-conjectures that a statement
  reaches but allowed a path listing only for Mathlib. The reviewer fetched
  the public listing of file names at the pinned commit and said so; the
  grader finds the handling sound.
- The read set does not show where the replay sets the answer option. The
  option's default is the value the assignment names, no file under review
  overrides it, and the port removes the one library that set another value.
- The assignment states as fact that the tree the tasks pin is the public
  commit with the audit patch applied. The read set cannot confirm it, and the
  report relied on it without listing it as a premise. Each statement is
  judged in the replay's tree, which is defined directly, so no verdict turns
  on it.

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

This is the third statement-fidelity record for the card. It covers the four
records named above, and each of the four claim pages now rests its acceptance
on it.
