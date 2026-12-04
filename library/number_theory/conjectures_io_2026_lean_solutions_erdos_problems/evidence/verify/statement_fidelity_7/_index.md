---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_7
title: Second-cycle statement-fidelity review and grade of a theorem of the Conjectures.io record for Problem 108
desc: |
  The second-cycle statement-fidelity review of 2026-11-29 of the theorem
  `arc_counterexample_family` of the Conjectures.io record for Problem 108
  against the second sentence of the claim page's Claim section, and its
  distinct grade: pass, with the verdict refuted-as-stated accepted at the
  word "finite" only and no correction to the page.
tags: []
sources: []
created: 2026-11-29T07:51:26Z
updated: 2026-12-04T01:58:19Z
---

# Second-cycle statement-fidelity review and grade of a theorem of the Conjectures.io record for Problem 108

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/_index|..]]

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_7/grade|grade]]: Pass for the second-cycle report on the theorem of the Problem 108 record,
with the verdict refuted-as-stated accepted at the word "finite" only and no
correction to any page; the assignment's defect is resolved.

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_7/review|review]]: The reviewer's second-cycle report of 2026-11-29 comparing the theorem
`arc_counterexample_family` of the Conjectures.io record for Problem 108 with
the second sentence of the claim page's Claim section: verdict
refuted-as-stated at the word "finite", with one defect of its assignment
disclosed.

***

This record assesses two pages as they stood at 2026-11-29T06:45:23Z, the
freeze, each named by its repository-relative path, and eleven lines of one
Conjectures.io solution file:

- `wiki/problems/graph_coloring/E0108/claims/2026_09_15_kohlmeyer_kruer.md`;
- `wiki/problems/graph_coloring/E0108/_index.md`;
- the solution file of the Conjectures.io record
  `8c083793-9c3c-4960-8a23-869e54fcb584` (Problem 108),
  <https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution/download>,
  lines 13, 15, 60 to 63 and 1763 to 1767: the file's one `open` line, its
  universe line, its definition `FourCycleFree` and the statement of its theorem
  `arc_counterexample_family`.

It is a second cycle. The card's
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/_index|fifth record]]
compared another lemma of the same file, `counterexample_family`, with the
same claim page. Its grade found that the lemma's type constrains only the
subgraphs of girth at least $5$, and so does not state the second sentence of
the Claim section, which speaks of every subgraph containing no four-cycle.
This record compares that sentence with the file's inner theorem, which is
stated in the four-cycle-free form.

The subject is the cut of the two pages that `docs/verification.md`
"Independence and the assignment" prescribes for a reviewer: from the claim
page the title, the description, the Claim section, the section on the formal
statement and the one sentence of the Acceptance paragraph that names the
other lemma; from the problem page the title, the description and the
Statement. Only the second sentence of the Claim section is under review; the
rest is its context. The solution file is under reserved terms, so the library
does not hold it; the reviewer and the grader read its eleven named lines and no
other, and the report and the grade quote the theorem's header line alone.

The Lean side is Mathlib at revision
`d13f23b723b8a846827a245b89c10fc7d3f11612`, Batteries at revision
`f2effa3d803fda822b1f97b806c47cf2adfbcbc2` and Lean `v4.34.1`, the environment
of this repository's replay, with formal-conjectures
(<https://github.com/google-deepmind/formal-conjectures>) at commit
`7d1a8c9912747679d0093f6d1216420c33ee5ffa` for the one file the solution's
header imports, the header and footer files of the task folder in
<https://github.com/conjectures-io/conjectures-tasks> at the commit the
assignment names, and, for the grade, `lean/TaskSupport.lean` of
<https://github.com/conjectures-io/conjectures-validator> at commit
`bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`. These external versions are the
ones the review and the grade rely on.

The one claim, F1: the type of `arc_counterexample_family`, read with the
file's definition `FourCycleFree`, says what the second sentence of the Claim
section says, that for every $M$ there is a finite graph of chromatic number
above $M$ in which every subgraph containing no four-cycle is $6$-colorable.

The files filed here:
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_7/review|review]],
the reviewer's report, verdict **refuted-as-stated** at the word "finite",
with the theorem's type and the definition restated, an explicit verdict on
every item of the audit checklist and on every canonical failure mode and named
pattern, the weakest steps rederived, five attacks set against the three of
the first cycle, and one defect of the assignment disclosed;
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_7/grade|grade]],
the distinct grade of that report, dated 2026-11-29: **pass**, verdict
**refuted-as-stated** accepted, the reviewer's independence upheld, the
defect resolved by the grader's own reading, and five disagreements with the
report, none of which changes the verdict. The assignment the review answered,
`assignment.md`, and the frozen extraction it read, `extraction/` (the index
`index.txt` and the two files `01_e0108_claim.txt` and
`02_e0108_problem.txt`), are retained under
[`../../assets/statement_fidelity_7/`](../../assets/statement_fidelity_7/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze with every cut marked. Within the
kept text the current pages do not differ from it.

The second-cycle requirement. The assignment lists three attacks of the first
cycle on the other lemma and gives none of its findings or verdicts; the grade
finds the list faithful and neutral. The report's attacks are on the file's
own definition, by listing which vertices may coincide and testing rival
readings of "four-cycle"; on which structures satisfy each side; on whether a
name of an opened namespace could capture the file's definition; on the
infinite value of the chromatic number; and on the passage between spanning
subgraphs and all subgraphs. The grade rules three of the five structurally
different from the first cycle's and one partly, and counts the attack on
which structures satisfy each side, the one that finds the missing word, as
the first cycle's comparison of the object made again. It rules that the
report is not void for that.

Exposures. The review reports no exposure to excluded material and discloses
general working instructions that reached its context automatically and say
nothing about the subject. The grade rules that immaterial and independence
upheld. The grader's own exposures are recorded as well: the two full pages
with their standing, acceptance and certification text; the section of the
first cycle's report on the other lemma, with its verdict, which its task
allowed it for the one check of the assignment's list; the same working
instructions; and the file names of one outside repository's listing. It uses
none of them in its finding. The grader's task named none of the report's
verdicts, findings, defects or limits. Outside their assignments, the reviewer
and the grader received the location of the working tree, the commit behind
the freeze time and working rules for the machine, and each was asked to leave
a blank line before every list. The grader was also asked, for any change to a
page that its grade might call for, to give the exact sentence and its
replacement and to say whether its verdict holds once the change is made and
disclosed; that request named nothing of the report. None of this concerns the
subject.

Roles. Reviewer: the statement-fidelity reviewer, in a fresh context, given
only its assignment, charged to refute, with no part in the pages, the Lean
file or the first review (model: Claude Opus 5.5). Grader: a distinct grader
in a fresh context, given only its grading task, who wrote none of the pages,
the assignment, the extraction or the report and took no part in the first
review (model: Claude Opus 5.5). Neither is the reviewer or the grader of the
first cycle. Commissioner and extraction preparer: distinct from the reviewer
and the grader; the extraction's index names the source paths and the cut.
Filing: the integrator of this record, who adds page metadata and asserts
nothing of its own. Author, reviewer and grader are three distinct roles.

## What the grade accepts

The grade accepts that the type of `arc_counterexample_family`, as the eleven
named lines, Mathlib at the pinned revision and Lean core fix it, asserts for
every natural $M$ a nonempty graph on some type with chromatic number at least
$M$ all of whose four-cycle-free spanning subgraphs are $6$-colorable. The
file's definition means "contains no four-cycle", not necessarily induced, and
passing between spanning subgraphs and all subgraphs changes nothing. That is
the claim page's second sentence except that the type does not say the graph
is finite: at $M=0$ the natural numbers with no edges satisfy it. The de
Bruijn–Erdős theorem, which Mathlib proves and neither side states, closes
that gap. So the verdict the grade accepts is **refuted-as-stated**, at that
word only.

The pass depends on no correction to a page. The kept text never says that the
Claim section's second sentence is the type of this theorem, so nothing on the
page is refuted, and the grade gives no replacement. The claim page's
Acceptance paragraph says what this review found: the four-cycle-free form is
what the Lean record states, and the word "finite" rests on the de
Bruijn–Erdős theorem.

The judgment concerns statements only. It does not say that any theorem is
proved, that the record's graphs are finite or triangle-free, or that the
theorem or the file answers Problem 108; the claim's acceptance rests on the
review of the task's target, in the card's fifth record. It assesses no build,
kernel replay or axiom report, and it warrants no tier. It takes as given that
the record's file compiles in the replay's environment with the definition and
the theorem as the eleven lines state them, and the preparer's statement about
the lines of the file that were not read: that it declares no notation, macro,
syntax, instance, attribute or option, that `FourCycleFree` is defined once and
outside every section, and that none of its declarations is named like the
notions the statement uses.

## The assignment's defects

The report discloses one defect of the assignment, and the grade resolves it
and three points of its own. None leaves the verdict unsupported.

- The solution's header imports the validator's support file as well as the
  formal-conjectures file, and the assignment named only the second. The
  reviewer recorded as an assumption that the support file declares nothing
  that could change the type. The grader read it and found that it declares
  nothing in the namespace `Bounty`, no instance and no notation touching the
  statement's notions.
- The kept sentence of the Acceptance paragraph carries the words "which the
  kernel replayed with it". The assignment disclosed it and made it an
  explicit assumption. Immaterial.
- The claim page's paragraph on the construction, a mathematical section, was
  cut. For a comparison of statements that narrows the subject without
  removing anything about the type.
- Where a cut begins or ends inside a line, the kept part lost its leading or
  trailing blank, and in the description its indentation, though the
  extraction's index says such a part is printed unchanged. The deviation is
  whitespace only.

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

The assignment, `review.md` and `grade.md` differ from the text as read and
filed in one respect: each passage on the solution file names it as this page
does, by its Conjectures.io record and address or as the solution file, and the
passages that give the subject say that the library does not hold it. No
statement, scope, date or verdict changes.

This is the seventh statement-fidelity record for the card. It changes no
claim's standing.
