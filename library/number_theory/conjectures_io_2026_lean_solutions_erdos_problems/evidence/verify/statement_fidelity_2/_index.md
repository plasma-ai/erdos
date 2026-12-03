---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_2
title: Statement-fidelity review and grade of the Conjectures.io targets for Problems 14, 354 and 10
desc: |
  The statement-fidelity review of 2026-11-29 of the Conjectures.io task
  targets for Problems 14 (both questions), 354 and 10 against their claim
  pages' readings and their problems' questions, and its distinct grade: pass
  on each of the four reports, with the verdict refutation-failed accepted for
  three claims and refuted-as-stated for the Problem 354 claim at one sentence
  of its page's description.
tags: []
sources: []
created: 2026-11-29T06:30:50Z
updated: 2026-11-29T07:51:26Z
---

# Statement-fidelity review and grade of the Conjectures.io targets for Problems 14, 354 and 10

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/_index|..]]

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_2/grade|grade]]: Pass for the report on each of the four claims. The verdict accepted is
refutation-failed for the two Problem 14 targets and the Problem 10 target,
and refuted-as-stated for the Problem 354 target at one sentence of the
claim page's description, whose correction it gives. Five defects of the
assignment are resolved.

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_2/review|review]]: The reviewer's report of 2026-11-29 comparing four Conjectures.io task
targets, for Problems 14 (both questions), 354 and 10, with their claim
pages' readings and their problems' questions: verdict refutation-failed for
three claims and refuted-as-stated for the Problem 354 claim at one sentence
of its page's description, with one defect of its assignment disclosed.

***

This record assesses six pages as they stood at 2026-11-29T05:35:28Z, the
freeze, each named by its repository-relative path:

- `wiki/problems/additive_bases/E0014/claims/2026_09_14_jenw1n.md` and
  `wiki/problems/additive_bases/E0014/_index.md`;
- `wiki/problems/additive_bases/E0354/claims/2026_09_11_jenw1n.md` and
  `wiki/problems/additive_bases/E0354/_index.md`;
- `wiki/problems/additive_bases/E0010/claims/2026_08_06_5gegry_uluscv.md` and
  `wiki/problems/additive_bases/E0010/_index.md`.

The subject is the cut of them that `docs/verification.md` "Independence and
the assignment" prescribes for a reviewer. From each claim page it keeps the
title, the description and the Claim section, and for Problem 14 the Reading
paragraph, for Problems 354 and 10 the Covers paragraph: these are the
readings. From each problem page it keeps the title, the description, the
Statement and, where the page has one, the Formulation: these are the
questions. The standing, acceptance, certification, replay, authorship and
status text, the accounts of the arguments, the Submission note and the
navigation links were cut, and with them some words inside kept paragraphs
that report a certification, a replay or a site's review.

The Lean side is public. It is formal-conjectures
(<https://github.com/google-deepmind/formal-conjectures>) at commit
`7d1a8c9912747679d0093f6d1216420c33ee5ffa`, and for the Problem 10 task's own
tree at commit `f7349f32ba6df6e7b7baf77467a3c6c7777a634d`; Conjectures.io's
audit patch and task folders in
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

| Claim | The Lean statement                                                                             | The stated answer                                                         |
| ----- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| F1    | The target of the task on Problem 14's first question, the type of `Erdos14.erdos_14.parts.i`  | Yes, to the first question of the Statement                               |
| F2    | The target of the task on its second question, the negation of the type of `Erdos14.erdos_14.parts.ii` | No, to the second question of the Statement                       |
| F3    | The Problem 354 task's target, the type of `Erdos354.erdos_354.parts.i`                        | Yes, to the first question of the Statement, and only it                  |
| F4    | The Problem 10 task's target, the type of `Erdos10.erdos_10.variants.grechuk`                  | No answer to the Statement's question: the result the Claim section states |

The files filed here:
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_2/review|review]],
the reviewer's report, verdict **refutation-failed** for F1, F2 and F4 and
**refuted-as-stated** for F3, with what each target's type is worked out from
the task's elaborator, the audit patch, the port and the answer option, every
definition unfolded to formal-conjectures', Mathlib's and Lean core's objects,
an explicit verdict on every item of the audit checklist and on every
canonical failure mode and named pattern for each claim, the weakest steps
rederived and the strongest attacks given, and one defect of the assignment
disclosed;
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_2/grade|grade]],
the distinct grade of that report, dated 2026-11-29: **pass** on each of the
four reports, the reviewer's independence upheld, five defects of the
assignment resolved, the grader's own reading of the sources confirming each
target's type and each verdict, and four disagreements with the report, none
of which changes a verdict. The assignment the review answered,
`assignment.md`, and the frozen extraction it read, `extraction/` (the index
`index.txt` and the six files `01_e0014_claim.txt` to `06_e0010_problem.txt`),
are retained under
[`../../assets/statement_fidelity_2/`](../../assets/statement_fidelity_2/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze with every cut marked. Within the
kept text the current pages differ from it in two places, both in a
description and both made as the grade gives them: on the Problem 354 claim
page "two reals" reads "two positive reals", and on the Problem 10 claim page
"infinitely many even integers" reads "infinitely many even natural numbers".

Exposures. The review reports no exposure to excluded material and discloses
four facts: general working instructions that reached its context
automatically and say nothing about the subject; the catalog's own tags, in
allowed formal-conjectures files, on whether a problem is open; ten lines of a
rule page outside the section it was sent to; and the two root files of
formal-conjectures, which its assignment did not name and which it read for
their import lists. The grade rules each immaterial and independence upheld.
The grader's own exposures are recorded as well: the six full pages with their
standing, replay and certification text, which it read to check the
extraction and uses nowhere in its finding; the same working instructions;
and a listing of the two folders that hold the extraction and the report,
which showed only those files. The grader's task named none of the report's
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
corrections and asserts nothing of its own. Author, reviewer and grader are
three distinct roles.

## What the grade accepts

The grade accepts, for the environment of this repository's replay:

- **F1.** The target of the task on Problem 14's first question says that for
  every set $A$ of natural numbers, $0$ allowed, and every $\epsilon>0$, the
  number of $n\le N$ without exactly one unordered representation as a sum of
  two elements of $A$ is eventually at least a positive multiple of
  $N^{1/2-\epsilon}$. That is what the claim page says of the first target,
  and it is the first question, as the Formulation reads it, with the answer
  yes.
- **F2.** The target of the task on the second question is a negation, and it
  says that no set $A$ of natural numbers has that count $o(N^{1/2})$. That is
  what the page says of the second target, and it is the second question with
  the answer no.
- **F3.** The Problem 354 task's target says that for all positive reals
  $\alpha,\beta$ with irrational ratio, every large integer is a sum of terms
  of the interleaved sequence $\lfloor2^s\alpha\rfloor$,
  $\lfloor2^t\beta\rfloor$ at distinct indices. That is the first question of
  Problem 354 with the answer yes, and only that question; the page's title,
  its Claim section with the Lean it quotes, and its Covers paragraph say it
  faithfully. The claim as frozen fails at one sentence, as the next section
  says.
- **F4.** The Problem 10 task's target says that infinitely many even natural
  numbers are not a prime plus at most three powers of $2$, exponent $0$ and
  repeated powers allowed. That is the result the Claim section states, and it
  bears on Problem 10's question as the page says: no $k\le3$ works, and
  nothing is decided for larger $k$.

The judgment concerns statements only. It does not say that any theorem is
proved, and it assesses no build, kernel replay or axiom report. It warrants no
tier, since the subjects are claim pages of outside results and not native
claims. Under `docs/anatomy.md` "Tiers" it supplies the graded fresh-context
fidelity finding; the local rebuild and kernel replay that the same sentence
asks for are the receipts beside this record. It also takes as given that each
record's file proves `Bounty.target` with the type its task gives, which is the
replay's check and not this record's.

Not covered: the claim pages' descriptions of the records' internal lemmas and
proofs, among them the uniform bound and the finite obstruction on the Problem
14 claim page, whose Lean statements the review did not read; that page's and
the Problem 14 problem page's sentences on Erdős and Freud's paper, which the
assignment excluded; the attribution of the Problem 10 variant to
erdosproblems.com and the claim value of the Problem 10 claim page; the
literature fact about Hegyvári's conjecture on the Problem 354 claim page;
and the task trees beyond what the replay environment defines. The review did
check, from the pages' own text, that both answers on Problem 14 follow from
the uniform bound as the Claim section states it.

**The verdict on Problem 354.** On the claim page as reviewed, the description
said that the proof "shows that the doubling floors of two reals with
irrational ratio form a complete sequence". The Lean statement assumes both
reals positive, and without that the sentence is false: for $\alpha=-1$ and
$\beta=-\sqrt2$ every term is negative. So the verdict the grade accepts on F3
is **refuted-as-stated**, at that sentence only. The grade gives the
correction, "two positive reals", and the claim page's description carries it
word for word. The grade also says that the correction does not turn the
verdict on the frozen page into refutation-failed, and that a reading with the
corrected description is a new text. So this record does not accept F3 as a
whole. The card's sixth record reviews the corrected page.

**The optional correction on Problem 10.** The grade rules that "even
integers" in the Problem 10 claim page's description claims no more than the
Lean statement does, so it is no difference, and it gives an optional
replacement, "infinitely many even natural numbers". The page carries it, and
its Acceptance paragraph discloses it. A further rewording of a claim page's
title, description, Claim, Reading or Covers text would be a change to an
examined reading, which this grade would not cover.

## The assignment's defects

The report discloses one defect of the assignment and the grade finds four
more. The grade rules that none leaves a verdict unsupported.

- The read set named the two folders of formal-conjectures that hold the
  reached definitions but not the two root files that import them. The
  reviewer read both for their import lists and said so; the grader finds the
  handling sound.
- A kept sentence of the Problem 10 Claim section says what "the claim value
  records", and the extraction cut the field it points at. The report recorded
  the sentence as unchecked. It is a statement about the page's metadata, and
  the grade does not accept it.
- The Problem 14 Reading paragraph rests on Erdős and Freud's paper, which the
  assignment excluded without saying whether those sentences are inside the
  claim. The report recorded the paper as unread and checked the sentences
  against the problem page's own account. They say nothing about the Lean
  statements, and the grade does not accept them.
- The assignment states as fact that the trees the tasks name by ids that do
  not resolve are public commits with the audit patch applied. No public
  source in the read set confirms it, so it should have been an explicit
  assumption. Each statement is judged in the replay environment, which is
  defined directly, so no verdict turns on it.
- The assignment says the reached definitions lie under the two folders; some
  lie in the problem files themselves and in Mathlib. The grade notes it under
  the first defect.

The grade also confirms that the subject consumes no claim of the corpus's
ledger.

## Filing edits

The reviewer and the grader wrote the report and the grade at their filed
paths, with repository-relative paths and no commit of this repository. In
filing, `review.md` and `grade.md` each gained page metadata before the first
heading, which is kept, and the wiki separator `***` after that heading. In
`review.md` one blank line was also added before a list item, the one that
begins "`FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean`
lines 38", which the wiki tool asks for. No other byte, date, path, scope or
verdict changed. The assignment and the
extraction are as the reviewer read them. The record names no commit, tree or
blob id of this repository and no per-file hash; the commits of
formal-conjectures, conjectures-tasks, conjectures-validator, Mathlib and
Batteries are the external versions the review and the grade rely on.

This is the second statement-fidelity record for the card. It covers the four
records named above, behind three claim pages. Two of those pages, on Problems
14 and 10, now rest their acceptance on it. The third, on Problem 354, stayed
accepted on its own check until the review of its corrected page, the card's
sixth record, was filed.
