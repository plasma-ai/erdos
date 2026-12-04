---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity
title: Statement-fidelity review and grade of three Conjectures.io targets
desc: |
  The statement-fidelity review of 2026-11-29 of the Conjectures.io task
  targets for Problems 156, 12 and 1068, and of the uniform form for Problem
  12, against their claim pages' readings and their problems' questions, and
  its distinct grade: pass on each of the four claims, with one sentence of
  the Problem 1068 claim page corrected as the grade gives it.
tags: []
sources: []
created: 2026-11-29T05:11:33Z
updated: 2026-12-04T01:46:49Z
---

# Statement-fidelity review and grade of three Conjectures.io targets

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/_index|..]]

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/grade|grade]]: Pass for the report on each of the four claims. The verdict accepted is
refutation-failed for the Problem 156 target, the Problem 12 target and the
uniform form; for the Problem 1068 target it is refuted-as-stated at one
sentence of the claim page as reviewed, and refutation-failed with the
correction given here. The three defects of the assignment are resolved.

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-11-29 comparing three Conjectures.io task
targets and the uniform form for Problem 12 with their claim pages' readings
and their problems' questions: verdict refutation-failed for each of the four
claims, with the sentence on the size of the Problem 1068 graph left outside
its verdict and three defects of its assignment disclosed.

***

This record assesses seven pages as they stood at 2026-11-29T04:14:09Z, the
freeze, each named by its repository-relative path:

- `wiki/problems/additive_bases/E0156/claims/2026_11_03_howe_huffman_kohlmeyer_kruer.md`
  and `wiki/problems/additive_bases/E0156/_index.md`;
- `wiki/problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer.md`
  and `wiki/problems/integer_sequences/E0012/_index.md`;
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e0012_86e606de.md`,
  for the Lean text of the uniform form only;
- `wiki/problems/set_theory/E1068/claims/2026_11_15_howe_huffman_kohlmeyer_kruer.md`
  and `wiki/problems/set_theory/E1068/_index.md`.

The subject is the cut of them that `docs/verification.md` "Independence and
the assignment" prescribes for a reviewer. From each claim page it keeps the
title, the description, the Claim section and the section "The formal
statement", and for Problem 12 the Covers paragraph: these are the readings.
From each problem page it keeps the title, the description, the Statement and
the Formulation: these are the questions. From the receipt it keeps the title
and the Lean text of the theorem `uniformCheck`. The standing, acceptance,
certification, replay, authorship and status text, the accounts of the
arguments, the Submission note and the navigation links were cut.

The Lean side is public. It is formal-conjectures
(<https://github.com/google-deepmind/formal-conjectures>) at commit
`7d1a8c9912747679d0093f6d1216420c33ee5ffa`; Conjectures.io's audit patch and
task folders in <https://github.com/conjectures-io/conjectures-tasks> at the
commits the assignment names; `lean/TaskSupport.lean` of
<https://github.com/conjectures-io/conjectures-validator> at commit
`bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`; and Mathlib, Batteries and Lean's
core library at the revisions the report and the grade list. Each statement is
judged as it reads in the environment of this repository's replay: the
formal-conjectures tree with the audit patch and this card's port, against
Mathlib at revision `d13f23b723b8a846827a245b89c10fc7d3f11612` and Lean
`v4.34.1`. These external versions are the ones the review and the grade rely
on.

The four claims. Each is that the Lean statement says what the claim page's
reading says, and that this is the problem's question with the stated answer.

| Claim | The Lean statement                                                   | The stated answer                                         |
| ----- | -------------------------------------------------------------------- | --------------------------------------------------------- |
| F1    | The Problem 156 task's target, the type of `Erdos156.erdos_156`      | Yes, to the Statement                                     |
| F2    | The Problem 12 task's target, the type of `Erdos12.erdos_12.parts.iii` | Yes, to the third question of the Statement, and only it  |
| F3    | The uniform form, the type of the receipt's theorem `uniformCheck`   | The absolute-constant bound the Claim section states      |
| F4    | The Problem 1068 task's target, the negation of the type of `Erdos1068.erdos_1068` | No, to the Statement as the Formulation reads it |

The files filed here:
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/review|review]],
the reviewer's report, verdict **refutation-failed** for each of the four
claims, with what each target's type is worked out from the task's elaborator,
the audit patch, the ports and the answer option, every definition unfolded to
formal-conjectures', Mathlib's and Lean core's objects, an explicit verdict on
every item of the audit checklist and on every canonical failure mode and named
pattern for each claim, the weakest steps rederived and the strongest attacks
given, three defects of the assignment disclosed, and one limit stated: the
Problem 1068 claim page's sentence on the size of the graph, which the report
left outside its verdict;
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/grade|grade]],
the distinct grade of that report, dated 2026-11-29: **pass** on each of the
four claims, the reviewer's independence upheld, the three defects resolved by
the grader's own reading, the grader's own reading of the sources confirming
each target's type and each reading, and one disagreement with the report, on
the Problem 1068 sentence. The assignment the review answered, `assignment.md`,
and the frozen extraction it read, `extraction/` (the index `index.txt` and the
seven files `01_e0156_claim.txt` to `07_e1068_problem.txt`), are retained under
[`../../assets/statement_fidelity/`](../../assets/statement_fidelity/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze with every cut marked. Within the
kept text the current pages differ from it in one place, the sentence of the
Problem 1068 claim page's Claim section that takes the grade's correction.

Exposures. The review reports no exposure to excluded material and discloses
three facts: general working instructions that reached its context
automatically and say nothing about the subject; docstrings in an allowed
formal-conjectures file about the other two parts of Problem 12; and fragments
of unrelated problem files in searches of the audit patch. The grade rules
each immaterial and independence upheld. It also rules that one sentence of
the report, which attributes an assumption to "the receipt", is a
misattribution and not an exposure, since the assignment supplies that fact.
The grader's own exposures are recorded as well: the same working
instructions; the seven full pages with their standing, replay and
certification text, which it read to check the extraction and uses nowhere in
its finding; one listing of this record's folder, which its task forbade and
which showed only the report; and the same patch fragments. The grader's task
named the report's three disclosed defects and its limit on the Problem 1068
sentence and asked for a ruling on each; it gave none of the report's
verdicts. Outside their assignments, the reviewer and the grader received the
location of the working tree, the commit behind the freeze time and working
rules for the machine, none of which concerns the subject. An earlier reading
of the three statements, made while the pages were under review for merging,
was read by neither the reviewer nor the grader, so the grade rests on this
report alone and on no second cycle.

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

The grade accepts, for the environment of this repository's replay:

- **F1.** The Problem 156 task's target says that for every large $N$ some
  maximal Sidon set in $\{1,\ldots,N\}$ has at most $CN^{1/3}$ elements. That
  is the claim page's reading and Problem 156's question with the answer yes.
- **F2.** The Problem 12 task's target says that every infinite set with
  property P, in the reading with distinct larger elements, has a convergent
  reciprocal sum. That is the third question with the answer yes, and it
  covers the reading in which the larger elements may coincide.
- **F3.** The type of `uniformCheck` says that one absolute constant bounds the
  convergent reciprocal sum of every finite or infinite set with property P.
  That is the Claim section's sentence beginning "In fact". It holds under the
  recorded assumption that `uniformCheck` compiles as quoted, against Mathlib's
  own `Summable`, `tsum` and `∑'`.
- **F4.** The Problem 1068 task's target, a negation, says that some graph of
  chromatic number $\aleph_1$ has no countable set of vertices inducing an
  infinitely connected subgraph; by a closure argument it then has no
  infinitely connected subgraph on two or more vertices at all. That is the
  answer no to Problem 1068 as its Formulation reads it.

The judgment concerns statements only. It does not say that any theorem is
proved, and it assesses no build, kernel replay or axiom report. It warrants no
tier, since the subjects are claim pages of outside results and not native
claims. Under `docs/anatomy.md` "Tiers" it supplies the graded fresh-context
fidelity finding; the local rebuild and kernel replay that the same sentence
asks for are the receipts beside this record. It also takes as given that each
record's file proves `Bounty.target` with the type its task gives, which is the
replay's check and not this record's.

Not covered: the manuscripts' statements beyond the targets, among them the
lower bound and the remark on the exact order on the Problem 156 claim page;
the first two questions of Problem 12 and that page's Formalization paragraph;
the proof term of `uniformCheck`; the size of the Problem 1068 graph and the
account of its construction; the link in Problem 1068's Formulation to another
formal-conjectures commit; and the pages' sentences about the records' files.

**The correction on Problem 1068.** On the claim page as reviewed, the Claim
section said "The graph has continuum many vertices." The report left that
sentence outside its verdict as a description of the proof's witness. The grade
rules it part of the reading: it sits in the Claim section, carries no
attribution, and states a property of the claimed graph, and no Lean statement
under review says or implies it. So for the page as reviewed the verdict the
grade accepts on F4 is **refuted-as-stated**, at that sentence only. The grade
gives the replacement, "The graph the Lean file constructs has continuum many
vertices, a feature of the construction that the formal statement does not
state.", and says that once it is made exactly and disclosed on the page the
verdict accepted is **refutation-failed**. The claim page carries the
replacement word for word, and its Acceptance paragraph discloses it as the
place where the page differs from the reviewed text. A further rewording of a
claim page's title, description, Claim or formal-statement section would be a
change to an examined reading, which this grade would not cover.

## The assignment's defects

The report discloses three defects of the assignment. The grade finds each
real, the reviewer's handling of each sound, and no verdict left unsupported.

- The assignment named a folder `FormalConjectures/Util/` that does not exist
  at the commit; the utility library is the top-level `FormalConjecturesUtil/`.
  The reviewer read the one file the item meant, which decides what the answer
  marker becomes, and the grader read the same file.
- The statements reach two notions that Batteries defines, and the assignment
  did not name Batteries. The reviewer pinned their meaning through proof terms
  in allowed files; the grader read both definitions at the revisions the
  replay tree, formal-conjectures and the patched tree pin.
- The audit patch moves the task's tree to a third Mathlib revision, which the
  assignment did not name. The reviewer judged each statement in the replay's
  environment, as the assignment directs; the grader read the reached
  definitions at the third revision and found them the same.

The grade also notes one phrase of the assignment that should have been an
explicit assumption, that `uniformCheck` is written with Mathlib's notions
only, and rules it immaterial.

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

This is the first statement-fidelity record for the card. It covers the three
records named above. The card's other fifteen claim pages rest their acceptance
on its later records: the pages on Problems 14 and 10 on the second, the page
on Problem 354 on the sixth, the pages on Problems 196, 272, 18 and 859 on the
third, those on Problems 96, 653, 416 and 1062 on the fourth, and those on
Problems 579, 108, 944 and 1057 on the fifth.
