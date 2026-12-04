---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5
title: Statement-fidelity review and grade of the Conjectures.io targets for Problems 579, 108, 944 and 1057
desc: |
  The statement-fidelity review of 2026-11-29 of the Conjectures.io task
  targets for Problems 579, 108, 944 and 1057, and of a lemma of the Problem
  108 record, against their claim pages' readings and their problems'
  questions, and its distinct grade: pass on each of the five reports, with
  the verdict refutation-failed accepted for the four targets, one of them on
  a correction to the Problem 579 page, and refuted-as-stated for the lemma
  against one sentence of the Problem 108 claim page.
tags: []
sources: []
created: 2026-11-29T07:20:47Z
updated: 2026-12-04T01:58:19Z
---

# Statement-fidelity review and grade of the Conjectures.io targets for Problems 579, 108, 944 and 1057

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/_index|..]]

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/grade|grade]]: Pass for the report on each of the five claims. The verdict accepted is
refutation-failed for the four targets, for the Problem 579 target on one
correction to the problem page's Formulation, given here, and
refuted-as-stated for the lemma of the Problem 108 record against one
sentence of the claim page. The assignment's defects are resolved.

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/review|review]]: The reviewer's report of 2026-11-29 comparing four Conjectures.io task
targets, for Problems 579, 108, 944 and 1057, and a lemma of the Problem 108
record with their claim pages' readings and their problems' questions:
verdict refutation-failed for the four targets and refuted-as-stated for the
lemma against one sentence of the Problem 108 claim page, with three defects
of its assignment disclosed.

***

This record assesses eight pages as they stood at 2026-11-29T06:09:03Z, the
freeze, each named by its repository-relative path, and six lines of one
Conjectures.io solution file:

- `wiki/problems/extremal_graph_theory/E0579/claims/2026_10_03_jordan.md` and
  `wiki/problems/extremal_graph_theory/E0579/_index.md`;
- `wiki/problems/graph_coloring/E0108/claims/2026_09_15_kohlmeyer_kruer.md` and
  `wiki/problems/graph_coloring/E0108/_index.md`;
- `wiki/problems/graph_coloring/E0944/claims/2026_09_11_kruer_kohlmeyer.md` and
  `wiki/problems/graph_coloring/E0944/_index.md`;
- `wiki/problems/integer_sequences/E1057/claims/2026_10_10_jenw1n.md` and
  `wiki/problems/integer_sequences/E1057/_index.md`;
- the solution file of the Conjectures.io record
  `8c083793-9c3c-4960-8a23-869e54fcb584` (Problem 108),
  <https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution/download>,
  lines 13, 15 and 1797 to 1800, the statement of the lemma
  `counterexample_family`.

The subject is the cut of the pages that `docs/verification.md` "Independence
and the assignment" prescribes for a reviewer. From each claim page it keeps
the title, the description and the Claim section (on the Problem 944 page the
section "The theorem"), for Problem 579 the opening of the paragraph "The
result", for Problems 108 and 1057 the section on the formal statement, and
for Problem 108 the one sentence of the Acceptance paragraph that says what
the lemma gives: these are the readings. From each problem page it keeps the
title, the description, the Statement and, for Problem 579, the Formulation
and the opening of the Formalization paragraph, which quotes the declaration:
these are the questions. The standing, acceptance, certification, replay,
authorship and status text, the accounts of the arguments, the Submission note
and the navigation links were cut. The solution file is under reserved terms, so
the library does not hold it; the reviewer and the grader read its six named
lines and no other, and the report and the grade quote its header line alone.

The Lean side is public. It is formal-conjectures
(<https://github.com/google-deepmind/formal-conjectures>) at commit
`7d1a8c9912747679d0093f6d1216420c33ee5ffa`, and, for the files the pages cite,
at commits `d5ba143cc2fafd48cc6d5b6320a3aab287c38df7` and
`6fbb54f24ccc2e64dcfaffc28c58950e377110d2`; Conjectures.io's audit patch at
three commits and the task folders in
<https://github.com/conjectures-io/conjectures-tasks>, as the assignment names
them; `lean/TaskSupport.lean` of
<https://github.com/conjectures-io/conjectures-validator> at commit
`bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`; and Mathlib, Batteries and Lean's
core library at the revisions the report and the grade list. Each statement is
judged as it reads in the environment of this repository's replay: the
formal-conjectures tree of its task with the audit patch and this card's port,
against Mathlib at revision `d13f23b723b8a846827a245b89c10fc7d3f11612`,
Batteries at revision `f2effa3d803fda822b1f97b806c47cf2adfbcbc2` and Lean
`v4.34.1`. These external versions are the ones the review and the grade rely
on.

The five claims. Each is that the Lean statement says what the claim page's
reading says, and that this is the problem's question with the stated answer.

| Claim | The Lean statement                                                                       | The stated answer                                                            |
| ----- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| F1    | The Problem 579 task's target, the negation of the type of `Erdos579.erdos_579`          | No: the Statement is false                                                   |
| F2    | The Problem 108 task's target, the negation of the type of `Erdos108.erdos_108`          | No, to the Statement                                                         |
| F3    | The lemma of the Problem 108 record, the type of `counterexample_family`                 | The family the Claim section states, and with it the answer no at $r=5$, $k=7$ |
| F4    | The Problem 944 task's target, the type of `Erdos944.erdos_944`                          | Yes, to the Statement                                                        |
| F5    | The Problem 1057 task's target, the type of `Erdos1057.erdos_1057`                       | Yes, to the Statement                                                        |

The files filed here:
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/review|review]],
the reviewer's report, verdict **refutation-failed** for F1, F2, F4 and F5 and
**refuted-as-stated** for F3, with what each target's type is worked out from
the task's elaborator, the audit patches, the ports and the answer option,
every definition unfolded to formal-conjectures', Mathlib's and Lean core's
objects, an explicit verdict on every item of the audit checklist and on every
canonical failure mode and named pattern for each claim, the weakest steps
rederived and the strongest attacks given, and three defects of the assignment
disclosed;
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/grade|grade]],
the distinct grade of that report, dated 2026-11-29: **pass** on each of the
five reports, the reviewer's independence upheld, the defects of the
assignment resolved from the task folders' own records, the grader's own
reading of the sources confirming each target's type, and six disagreements
with the report, one of which leads to the correction on Problem 579. The
assignment the review answered, `assignment.md`, and the frozen extraction it
read, `extraction/` (the index `index.txt` and the eight files
`01_e0579_claim.txt` to `08_e1057_problem.txt`), are retained under
[`../../assets/statement_fidelity_5/`](../../assets/statement_fidelity_5/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze with every cut marked. Within the
kept text the current pages differ from it in one place, the definition of the
Ramsey–Turán density in the Problem 579 problem page's Formulation, which
takes the grade's correction.

Exposures. The review reports no exposure to excluded material and discloses
two facts: general working instructions that reached its context automatically
and say nothing about the subject; and the names of unrelated files, with the
lines a search printed, in one of the audit patches. The grade rules each
immaterial and independence upheld. The grader's own exposures are recorded as
well: the same working instructions; the eight full pages with their standing,
replay and certification text, which it read to check the extraction and uses
nowhere in its finding; the catalog's own tags on whether a problem is open,
in the task folders' records; the same patch lines; and one listing of this
record's folder, which its task did not allow and which showed only the
report. The grader's task named none of the report's verdicts, findings,
defects or limits; it asked the grader to find and rule on whatever the report
states. Outside their assignments, the reviewer and the grader received the
location of the working tree, the commit behind the freeze time and working
rules for the machine, none of which concerns the subject. The five statements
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
correction and asserts nothing of its own. Author, reviewer and grader are
three distinct roles.

## What the grade accepts

The grade accepts, for the environment of this repository's replay:

- **F1.** The Problem 579 task's target says exactly that the Statement is
  false, as the Formulation reads it. The problem page quotes the declaration
  that the target negates, and the reading's consequence sentences follow from
  their stated premises. This acceptance is on the correction that the next
  section gives.
- **F2.** The Problem 108 task's target says exactly that the answer to the
  Statement is no, with no junk value or convention doing the work: its $r$,
  $k$ and $f$ are natural numbers, the value $0$ of the formal girth on a
  graph without cycles matters nowhere, and the all-graphs form is equivalent
  to the finite one by the de Bruijn–Erdős theorem.
- **F3.** The lemma's type says what the claim page's Acceptance sentence says
  of it: a graph, on some type, of chromatic number at least $M$ all of whose
  subgraphs of girth at least $5$ are $6$-colorable. A proof of it answers the
  Statement no at $r=5$, $k=7$, and at every $r\ge5$, $k\ge7$. It does not say
  what the Claim section's second sentence says, as the section after next
  records.
- **F4.** The Problem 944 task's target says that for every $k\ge4$ and
  $r\ge1$ there is a finite graph with chromatic number $k$, every vertex
  critical and no critical set of at most $r$ edges. That is the question
  answered yes, and the page's quotation and its argument that every admitted
  graph is finite are right.
- **F5.** The Problem 1057 task's target says that $\log C(x)/\log x\to1$ for
  the function counting Carmichael numbers, which is the question answered
  yes. The page describes the statement, the definition and the audit patch's
  one change rightly.

The judgment concerns statements only. It does not say that any theorem is
proved, and it assesses no build, kernel replay or axiom report. It warrants no
tier, since the subjects are claim pages of outside results and not native
claims. Under `docs/anatomy.md` "Tiers" it supplies the graded fresh-context
fidelity finding; the local rebuild and kernel replay that the same sentence
asks for are the receipts beside this record. It also takes as given that each
record's file proves `Bounty.target` with the type its task gives, and that
the Problem 108 file compiles with the lemma as its six lines state it, which
is the replay's check and not this record's.

Not covered: the accounts of the proofs and constructions; on Problem 579 the
density $3/2048$ and what the cited papers say; on Problem 108 the family in
its four-cycle-free form, the word "finite" as a property of the record's
graphs, and their triangle-freeness; on Problem 944 the sentences on the
proof's witnesses, on $r=0$ and on what is new; on Problem 1057 the statistics
of the proof file and the outside record.

**The answer in the task's own tree.** The reviewer could not settle which
answer mode governs in the unported tree of three of the tasks, where a second
library builds the same files with the answer postponed. The grader settles it
from the task folders' own records: for the declarations of Problems 579, 108
and 944 the task generator records a type that begins `True ↔`, with no answer
annotation, and for Problem 1057 the task's records match the patched tree's
pins and show the same. So for these four tasks the answer is true in the
task's own tree as in the replay's. The same question arose in the card's
fourth record, whose grade read the build tool's source as pointing the other
way and left it open.

**The correction on Problem 579.** On the problem page as reviewed, the
Formulation defined the Ramsey–Turán density as
$\theta(H)=\lim_{\epsilon\to0}\lim_{n\to\infty}\mathrm{RT}(n,H,\epsilon n)/n^2$.
The report found that the claim page's sentence placing $\theta(K_{2,2,2})$ in
$[3/2048,1/8]$ then needs the inner limit to exist, which nothing states, and
left its verdict as it was. The grade rules the sentence inside the claim and
accepts **refutation-failed** on F1 only with the inner limit replaced by the
upper limit, `\limsup_{n\to\infty}`. With it the Formulation's statement that
the two forms are the same, and the claim page's interval, both follow from
their premises, and the claim page needs no change. The grade says that the
correction, made exactly as given and disclosed on the owning page as the
place where the current text differs from the reviewed text, leaves the
acceptance in force. The problem page carries it, and its Status paragraph
discloses it.

**The lemma and the Claim's sentence on Problem 108.** The Claim section's
second sentence says that for every $M$ there is a finite graph of chromatic
number above $M$ in which every subgraph containing no four-cycle is
$6$-colorable. The lemma's type constrains only the subgraphs of girth at
least $5$, which have no triangle, of a graph on some type. The word "finite"
alone is no difference, by the de Bruijn–Erdős theorem. The class of subgraphs
is: the lemma implies the sentence only through Rödl's theorem, the case
$r=4$ of the problem itself, which no reviewed Lean statement supplies. So the
verdict the grade accepts on F3 is **refuted-as-stated**, against that
sentence only, and the grade says that the page should not present that form
as what the Lean record states. It gives no replacement. The claim's
acceptance does not rest on the lemma, since the grade finds the target itself
to be the Statement's negation; the claim page's Acceptance paragraph says
what the review found on the lemma. The card's seventh record, a second cycle,
compares that sentence with another theorem of the same file and finds that it
states the four-cycle-free form.

## The assignment's defects

The report discloses three points and leaves one open; the grade rules on each
and finds no verdict unsupported.

- The assignment said the replay was built with the answer option set, and no
  port sets it. The option's default is that value, and every replay tree
  drops the one library that set another.
- Which answer mode governs in the task's own tree: settled from the task
  folders' records, as the section above says.
- The manifest of the Problem 1057 task names no tree, so the link between
  that task and its tree rested on the assignment alone. The grader confirms
  it from the task's own version record.
- The task folders are named at other commits than their audit patches. The
  grader compared the patch file at each folder's commit and found it
  identical to the one the assignment names, so this is no defect.
- Two kept phrases carry verification or standing words, "which the kernel
  replayed with it" and "author-recorded". The grade rules both immaterial.

The grade also confirms that the subject consumes no claim of the corpus's
ledger.

## Filing edits

The reviewer and the grader wrote the report and the grade at their filed
paths, with repository-relative paths and no commit of this repository. In
filing, `review.md` and `grade.md` each gained page metadata before the first
heading, which is kept, and the wiki separator `***` after that heading. In
`grade.md` one blank line was also added before a list item, the one that
begins "**F2: pass.**", which the wiki tool asks for. No other byte, date,
path, scope or verdict changed. The assignment and the
extraction are as the reviewer read them. The record names no commit, tree or
blob id of this repository and no per-file hash; the commits of
formal-conjectures, conjectures-tasks, conjectures-validator, Mathlib and
Batteries are the external versions the review and the grade rely on.

The assignment, `review.md` and `grade.md` differ from the text as read and
filed in one respect: each passage on the solution file names it as this page
does, by its Conjectures.io record and address or as the solution file, and the
passages that give the subject say that the library does not hold it. No
statement, scope, date or verdict changes.

This is the fifth statement-fidelity record for the card. It covers the four
records named above, and each of the four claim pages now rests its acceptance
on it.
