# Assignment: statement-fidelity review of four Lean targets and one lemma from Conjectures.io records, on Problems 579, 108, 944 and 1057

This assignment is complete in itself. Read all of it before you read anything
else.

## The question

Four records on the bounty site Conjectures.io each hold a Lean 4 file that
proves a target. Conjectures.io states each target through a declaration of the
formal-conjectures project. The corpus has a claim page for each record. Each
claim page gives a reading of the formal statement in ordinary mathematical
words, and says that the statement is the question of an Erdős problem with a
stated answer. The corpus also has a page for each problem, which gives the
problem's Statement and, for Problem 579, a Formulation that says how the
Statement is read.

This review asks two things of each target. Does the Lean statement say what
the claim page's reading says? And is that the problem's question, as the
problem page states it, with the answer the claim page gives, so that a proof
of the Lean statement answers the question as the claim page says? For Problem
108 a further Lean statement is under review beside the target: a lemma of the
record's file, which the claim page names and describes.

It is a whole-statement fidelity review under `docs/verification.md` and the
fidelity form of `docs/lean_authoring.md` (section 4.5 below). It compares
statements. The proofs are not under review, and nothing is built.

## Who reviews

This assignment is for a reviewer in a fresh context, given only this
assignment, who took no part in writing the claim pages, the problem pages, the
Lean files or the formal-conjectures statements, and who has not seen the
context in which they were written. If that is not true of you, write so in the
report file named in section 5 and stop. A grader distinct from you and from
the pages' authors grades your report; you do not grade it.

Sections 1 to 7 follow the order of the list in `docs/verification.md`, section
"Independence and the assignment".

## 1. Refutation charge

Your charge is to refute. For each of the five claims of section 2, try to show
that the Lean statement does not say what the claim page's reading says, or
that it is not the question with the stated answer: that it is weaker, stronger
or differently conditioned than the reading or the question; that it differs
in an object, quantifier, hypothesis, convention, constant, exceptional case or
conclusion; that the claim page describes a definition wrongly; that a sentence
of the kept text that draws a consequence, such as "so the negation the target
states is the negation of the Statement", does not follow; that a default
value, a junk value or a degenerate case of a Lean definition makes the
statement say something other than the mathematics; or that the statement or
its reading fails an item of the audit checklist in section 4. Treat each
sentence of each problem page's kept text that describes the formal statement
the same way.

Agreement is not the goal. A finding that a statement is faithful needs a
report that exhibits serious attempts to break it.

## 2. Claim statements, conventions and consumed ledger rows

**The five claims.** Each claim is that the Lean statement in its row says what
the claim page's reading says, and that this is the question in its row with
the stated answer. The claim page's reading is its title, its description and
its Claim section, as the extraction file gives them (the claim page of F4
calls that section "The theorem"); for F1 it also includes the kept part of
the paragraph "The result", for F2 the section "Formal statement", for F3 the
kept sentence of the Acceptance paragraph, and for F5 the section "The formal
statement". The question is the problem page's Statement, read as its
Formulation says where the page has one.

| Claim | The Lean statement                                                                                    | Reading (extraction file) | Question (extraction file) | The stated answer                                                                    |
| ----- | ----------------------------------------------------------------------------------------------------- | ------------------------- | -------------------------- | ------------------------------------------------------------------------------------ |
| F1    | The target of the Problem 579 task: the negation of the type of `Erdos579.erdos_579`                  | `01_e0579_claim.txt`      | `02_e0579_problem.txt`     | No: the Statement is false                                                           |
| F2    | The target of the Problem 108 task: the negation of the type of `Erdos108.erdos_108`                  | `03_e0108_claim.txt`      | `04_e0108_problem.txt`     | No, to the Statement                                                                 |
| F3    | The lemma of the Problem 108 record: the type of `counterexample_family`, in the solution file's lines | `03_e0108_claim.txt`      | `04_e0108_problem.txt`     | The family that the Claim section states, and with it the answer no at $r=5$, $k=7$  |
| F4    | The target of the Problem 944 task: the type of `Erdos944.erdos_944`                                  | `05_e0944_claim.txt`      | `06_e0944_problem.txt`     | Yes, to the Statement                                                                |
| F5    | The target of the Problem 1057 task: the type of `Erdos1057.erdos_1057`                               | `07_e1057_claim.txt`      | `08_e1057_problem.txt`     | Yes, to the Statement                                                                |

The extraction files are in `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/` of the corpus repository.

**How each target is stated.** Conjectures.io's task for a record is a folder
that holds a file `Challenge.lean`. That file declares
`theorem target` in the namespace `Bounty`, whose type is written with the
term elaborator `fcTypeOfName%` applied to the name of a formal-conjectures
declaration; for F1 and F2 the type is the negation of that term. The
elaborator is defined in the file `lean/TaskSupport.lean` of Conjectures.io's
validator. The formal-conjectures tree a task is built against is a public
commit of formal-conjectures with Conjectures.io's audit patch applied. In the
corpus's replay the tree was also ported to the corpus's pinned toolchain by a
diff that the corpus keeps, and built with the option `weak.google.answer` set
to `"always_true"`. The four tasks pin three different trees. Section 3.2
names every one of these files and versions. Part of your work is to establish
from them what each target's type is: what `fcTypeOfName%` produces, what the
audit patch changes in the declaration and in each definition its statement
reaches, whether the port touches any of them, and what the answer option does
to an answer marker.

**F1.** The claim page says that the formal statement is quoted under
Formalization on the problem page, and that the problem page's Formulation
reads it as the Statement clause for clause. The extraction file
`02_e0579_problem.txt` keeps the opening of that Formalization paragraph, with
the quoted declaration and the formal-conjectures commit it was read at;
section 3.2 gives that commit. Whether the quotation is the type that the
target negates, in the replay environment, is part of the claim. The Claim
section states the result at a named density, and it and the Formulation
restate the question in the language of several papers and cite a 1983
theorem. No Lean text of the record's own lemmas is in the subject, and the
papers are not in it: whether the record's file proves the result at that
density, and whether the papers say what the page attributes to them, are
outside this review. Inside it are what the target says, whether that is the
Statement's falsity, and each sentence of the kept text that draws a
consequence.

**F2 and F3.** The claim page's Acceptance paragraph says that the record's
file derives the target from a lemma, which it calls
`Bounty.counterexample_family`, and says what the lemma gives; the extraction
keeps that sentence. The claim under F2 is about the target. The claim under
F3 is that the lemma's type says what that sentence and the Claim section's
first two sentences say, and that a proof of it answers the Statement no at
$r=5$ and $k=7$, as the Claim section says. The record's file is under
reserved terms, so the library does not hold it. Section 3.3, item 7, names the
six lines of it that you may read: they are the whole of the lemma's statement.
In the corpus's replay the file is compiled between the two small files
`SolutionHeader.lean.txt` and `SolutionFooter.lean.txt` of the task folder,
which you may read.

**F4.** The section "The theorem" of `05_e0944_claim.txt` quotes a Lean
statement; whether that quotation is the target's type, in the replay
environment, is part of the claim. The section also argues that every graph
the formal predicate admits is finite. That argument is part of the reading:
attack it as section 1 says.

**F5.** The section "The formal statement" of `07_e1057_claim.txt` names the
formal-conjectures commit it cites two files at, and says what the audit patch
changes in one of them; section 3.2 gives that commit. Whether the page
describes the statement, the definition and that change rightly is part of the
claim.

**Conventions.** The meaning of each Lean statement is fixed by Lean and by the
definitions of formal-conjectures, Mathlib and Mathlib's dependencies at the
versions section 3.2 names. The readings use the conventions that the
extraction states. This assignment adds no convention of its own.

**Explicit assumptions.** This review takes three things as given, and none is
under review here. First, that each record's file proves `Bounty.target` with
the type that the task's `Challenge.lean` gives it in the corpus's replay
environment, and that the file of Problem 108's record compiles there with the
lemma as its six named lines state it; the corpus's kernel replay is the check
of that. Second, that the kept text's words "which the kernel replayed with
it" refer to that replay and add nothing to it. Third, a statement of the
preparer about the lines of the solution file that you do not read: the
preparer searched the file and found that it declares no notation, macro,
syntax, instance, attribute or option, that its line 13 is its only `open`, and
that none of its declarations is named `girth`, `chromaticNumber`, `Colorable`,
`coe`, `Subgraph` or `Nonempty`. Record all three under the report's Premises
part.

**Consumed ledger rows: none.** This list was derived from the frozen bytes of
the extraction. The extraction names no native corpus claim (no L-number). The
Lean statements belong to external developments, which carry no row of the
corpus's claim ledger. If you find that the subject consumes a corpus claim,
disclose the omission in the report as an assignment defect; the grader
resolves it.

## 3. Exact subject

### 3.1 The corpus subject

The subject is the text of these eight pages of the corpus repository, as they
stood at its commit of 2026-11-29T06:09:03Z, cut on 2026-11-29 (UTC) to a
reviewer's subject under `docs/verification.md` "Independence and the
assignment", item 3, and six lines of one Conjectures.io solution file:

- `wiki/problems/extremal_graph_theory/E0579/claims/2026_10_03_jordan.md` (the
  claim page of F1)
- `wiki/problems/extremal_graph_theory/E0579/_index.md` (Problem 579)
- `wiki/problems/graph_coloring/E0108/claims/2026_09_15_kohlmeyer_kruer.md`
  (the claim page of F2 and F3)
- `wiki/problems/graph_coloring/E0108/_index.md` (Problem 108)
- `wiki/problems/graph_coloring/E0944/claims/2026_09_11_kruer_kohlmeyer.md`
  (the claim page of F4)
- `wiki/problems/graph_coloring/E0944/_index.md` (Problem 944)
- `wiki/problems/integer_sequences/E1057/claims/2026_10_10_jenw1n.md` (the
  claim page of F5)
- `wiki/problems/integer_sequences/E1057/_index.md` (Problem 1057)
- the solution file of the Conjectures.io record
  `8c083793-9c3c-4960-8a23-869e54fcb584` (Problem 108),
  <https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution/download>,
  which the library does not hold, lines 13, 15 and 1797 to 1800 only (the
  lemma of F3)

You read the eight pages only through the frozen extraction. These files are
the only pages you read from the corpus about the subject:

- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/index.txt`,
  which lists each extraction file with the path and commit it was cut from
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/01_e0579_claim.txt`
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/02_e0579_problem.txt`
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/03_e0108_claim.txt`
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/04_e0108_problem.txt`
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/05_e0944_claim.txt`
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/06_e0944_problem.txt`
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/07_e1057_claim.txt`
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/08_e1057_problem.txt`

Open only these nine files of that folder.

Each extraction file is its page's text at the commit, unchanged except where
text was removed. Each removal is marked by a line that begins
`[Extraction cut:` and says why the text was removed. Do not try to recover
removed text.

### 3.2 External revisions

These are the external versions this review relies on. All are public.

- **formal-conjectures**, <https://github.com/google-deepmind/formal-conjectures>,
  at commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa` (1 September 2026). Its
  `lean-toolchain` reads `leanprover/lean4:v4.33.1`, and its
  `lake-manifest.json` pins Mathlib at revision
  `0df444a360eaa60ab8c11dca51a86af692955474` and Batteries at revision
  `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d`. The declarations are in
  `FormalConjectures/ErdosProblems/579.lean`,
  `FormalConjectures/ErdosProblems/108.lean`,
  `FormalConjectures/ErdosProblems/944.lean` and
  `FormalConjectures/ErdosProblems/1057.lean`. The definitions they reach are
  under `FormalConjecturesForMathlib/` and under the top-level folder
  `FormalConjecturesUtil/`, which holds the answer marker
  (`FormalConjecturesUtil/Answer.lean`). The two root files
  `FormalConjecturesForMathlib.lean` and `FormalConjecturesUtil.lean` list what
  those folders export.
- **The audit patch**, the file
  `tiers/tier-1/formal-conjectures-audit-fixes.patch` of
  <https://github.com/conjectures-io/conjectures-tasks>, at three commits. Each
  task's tree is the formal-conjectures commit above with the patch of its row
  applied; the tasks call the trees by ids that do not resolve in the public
  repository.

  | Claims    | The tree's id in the task                  | The patch's commit in conjectures-tasks    | The corpus's port diff |
  | --------- | ------------------------------------------ | ------------------------------------------ | ---------------------- |
  | F1        | `6a786f997e18e8f095762a2830d191b7e25e505e` | `2a58149e6edb0f1dc15b32391f8c29fdd85e9db3` | `fc_6a786f99.diff`     |
  | F2 to F4  | `8432eac998110a563e03df65a28c117e97c8c142` | `7af5c26410631a213de97a3d327a5fac8ad9ca14` | `fc_8432eac9.diff`     |
  | F5        | `4b69a7dca3e731dd1f28cb523b9ebd2ea32527f4` | `78b724408bb5d5a0600441bcc4851273447e7d3c` | `fc_4b69a7dc.diff`     |

  A patched tree's own toolchain and dependency pins are the ones its
  `lean-toolchain` and `lake-manifest.json` give after the patch. The patch of
  F5 rewrites both: its tree reads `leanprover/lean4:v4.35.0-rc2` and pins
  Mathlib at revision `065356127b1dc0016f66b7283ce0ce2c4055aa55` and Batteries
  at revision `ed9b316aabe389fec1ef43c3326ab48c7e59be42`. Establish the pins of
  the other two trees from their patches, and use a tree's own revisions
  wherever you judge a statement in the task's own tree.
- **The commits that the pages cite.** The problem page of F1 quotes
  `FormalConjectures/ErdosProblems/579.lean` at formal-conjectures commit
  `d5ba143cc2fafd48cc6d5b6320a3aab287c38df7`. The claim pages of F2 and F5 cite
  `FormalConjectures/ErdosProblems/108.lean`,
  `FormalConjectures/ErdosProblems/1057.lean` and
  `FormalConjecturesForMathlib/NumberTheory/Carmichael.lean` at
  formal-conjectures commit `6fbb54f24ccc2e64dcfaffc28c58950e377110d2`. Neither
  is the commit the tasks' trees are built from. Where a declaration or a
  definition it reaches differs between a cited commit and the task's tree,
  say so.
- **The task folders** of conjectures-tasks, each holding `Challenge.lean` and
  `manifest.json`:
  - F1: `pool/tier-1/erdos-579-counterexample` at commit
    `2a58149e6edb0f1dc15b32391f8c29fdd85e9db3`;
  - F2 and F3: `pool/tier-1/erdos-108-counterexample` at commit
    `275ef4824c41d41f97ac4e9fff95ca471de9341d`, which also holds
    `SolutionHeader.lean.txt` and `SolutionFooter.lean.txt`;
  - F4: `pool/tier-1/erdos-944-formalized` at the commit of F2;
  - F5: `versions/fc-v2-erdos1057-erdos-1057-89043d2c6193205901d196e4-formalized`
    at commit `fdf8b83a74b4edf4419462dc0ff242c21eee4a05`.
- **The validator's support file**, `lean/TaskSupport.lean` of
  <https://github.com/conjectures-io/conjectures-validator> at commit
  `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- **The corpus's replay environment.** The corpus replayed all four records on
  `leanprover/lean4:v4.34.1` with Mathlib
  (<https://github.com/leanprover-community/mathlib4>) at revision
  `d13f23b723b8a846827a245b89c10fc7d3f11612` and Batteries
  (<https://github.com/leanprover-community/batteries>) at revision
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`, with the option
  `weak.google.answer = "always_true"`, and each against its task's tree
  ported to that toolchain by the corpus's diff of its row, in
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/`. Each port diff also rewrites
  `lake-manifest.json`; the revisions it writes there are the replay tree's
  pins of every dependency. The source of Lean's core library is at the tag
  `v4.34.1` of <https://github.com/leanprover/lean4>.

Judge each statement as it reads in the corpus's replay environment: the
formal-conjectures files at commit `7d1a8c99…`, with the audit patch and the
port of its row applied, against Mathlib, Batteries and Lean at the replay
revisions. Where a definition the statements reach differs between the replay
revisions and the ones a task's own tree pins, say so.

### 3.3 What you may read

1. This assignment.
2. The nine extraction files of section 3.1, in full.
3. From formal-conjectures at commit `7d1a8c99…`: the four problem files,
   `lean-toolchain`, `lake-manifest.json`, `lakefile.toml`, the two root files
   `FormalConjecturesForMathlib.lean` and `FormalConjecturesUtil.lean`, and any
   file under `FormalConjecturesForMathlib/` or `FormalConjecturesUtil/` that a
   statement under review reaches or that defines notation it uses. From
   formal-conjectures at the two cited commits of section 3.2: the files named
   there, and any file under those two folders that their declarations reach.
   Fetch a file from
   `https://raw.githubusercontent.com/google-deepmind/formal-conjectures/<commit>/<path>`.
4. From conjectures-tasks: the audit patch at its three commits; the files
   `Challenge.lean` and `manifest.json` of the four task folders; and the files
   `SolutionHeader.lean.txt` and `SolutionFooter.lean.txt` of the Problem 108
   task folder; all at the commits of section 3.2, fetched the same way from
   `conjectures-io/conjectures-tasks`. Nothing else from that repository.
5. From conjectures-validator: the one file `lean/TaskSupport.lean` at the
   commit of section 3.2. Nothing else from that repository.
6. The corpus's three port diffs named in section 3.2, read from the working
   tree you are given, by exactly those paths.
7. Six lines of the solution file of the Conjectures.io record
   `8c083793-9c3c-4960-8a23-869e54fcb584` (Problem 108),
   <https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution/download>,
   read from the working tree you are given with exactly this command, and no
   other line of it: `sed -n '13p;15p;1797,1800p' <its path there>`.

8. Mathlib's source files at the three revisions of section 3.2, and the
   source files of Lean's core library at the tags `v4.34.1`, `v4.33.1` and
   `v4.35.0-rc2`, through the public repositories only, fetched the same way.
   To find a file, fetch the listing
   `https://api.github.com/repos/leanprover-community/mathlib4/git/trees/<revision>?recursive=1`
   once, save it to a scratch file and search it there.
9. Batteries' source files at the three revisions of section 3.2, and the
   source files of any other dependency that a tree's `lake-manifest.json`
   pins, at the revision it pins, where that dependency defines a notion or a
   notation that a statement under review reaches. Fetch them the same way
   from the repository the manifest names.
10. These rule pages of the corpus, at its commit, by exactly these commands:
    - `git -C . show <the commit of 2026-11-29T06:09:03Z>:docs/verification.md`,
      in full;
    - `git -C . show <the commit of 2026-11-29T06:09:03Z>:docs/lean_authoring.md`,
      for its section "Statement fidelity and validation";
    - `git -C . show <the commit of 2026-11-29T06:09:03Z>:docs/anatomy.md`, for
      its section "Tiers".

    Each command prints the whole page. The pages' other sections hold general
    rules and no text about this subject.

Fetch every outside file without credentials. The extraction keeps the links
and URLs that the pages carry. Do not follow them.

### 3.4 What you may not read

- Any other text of the corpus. In particular: the claim pages and the problem
  pages themselves, in any checkout or at any commit, since the extraction is
  your only copy; any other page, source card, result page, research note,
  evidence folder, receipt or review record; and the corpus's history. Run no
  git command on the corpus except the three `git show <commit>:<path>`
  commands of section 3.3. Never run `git show` on a commit without a path, and
  run no `git log`, `git blame`, `git branch`, `git grep` or other search of
  the repository.
- The corpus repository's pull requests, issues and their comments.
- Anything in the working storage that holds this assignment other than this
  assignment, the nine extraction files of section 3.1, the three port diffs,
  the six named lines of the solution file and the files you write yourself.

- The four records' Lean files, in any copy, beyond the six lines that item 7
  of section 3.3 names. The proofs are not under review.
- Anything else in formal-conjectures, conjectures-tasks or
  conjectures-validator: their other files, commit messages, branches, issues,
  pull requests, discussions and CI logs.
- Anything about who has checked the proofs or the statements, in any form:
  Conjectures.io's pages, records, reports and reviews; erdosproblems.com and
  erdosproblems.ai, their threads and claims; web pages, announcements, forum
  or chat threads, news, social media, papers and preprints. Make no web search
  on the subject.
- The issues, pull requests, discussions and chat of Mathlib, Lean, Batteries
  and the other dependencies. Read only their source files at the stated
  revisions.

### 3.5 How you work

- You read only. You build nothing: no Lean, no `lake`, no compilation, no
  package installation, and no elaboration of any file.
- You contact no one. Send no message, post nothing, and open no issue or
  comment. If something in this assignment blocks you, record it in the report
  as an assignment defect and go as far as the assignment allows.
- You write only the report and the support files named in section 5. You run
  no git command that writes, in any repository.
- If excluded material reaches you, stop reading it. Disclose in the report's
  independence record exactly what you received and how. The grader rules on
  whether it matters.

## 4. Audit checklist and report contract

The complete report contract and audit checklist of `docs/verification.md` at
the corpus commit are copied below without change: the shared report contract
(4.1), the shared audit checklist (4.2), and the Erdos-specific whole-claim
report (4.3) and audit checklist (4.4), which govern the report's part names
and its checklist here. Section 4.5 copies the fidelity form of
`docs/lean_authoring.md`, and section 4.6 copies the verdict words the rules
allow.

The whole-claim checklist governs this fidelity report. For each of the five
claims, the report gives an explicit verdict on every item of the Erdos audit
checklist (4.4), with a reason for each item that does not apply, and marks
each shared canonical failure mode and each named pattern of the shared
checklist (4.2).

The five claims form a batch. The report has one Subject and independence part
for the whole review, and gives the mathematical parts (Restatement,
Checklist, Weakest steps, Strongest attack, Premises, and the verdict and its
limitations) separately for each claim. Under "Verdict and grading", give your
verdicts and limitations only; the grading is the grader's.

In the report:

- Identify yourself by role and by the independence facts that qualify you
  (fresh context, isolation, and your model if you disclose it), never by the
  name of a person, agent, session or tool harness.
- Name the corpus subject by the repository-relative paths of section 3.1 and
  its freeze time, 2026-11-29T06:09:03Z, and say that you read it through the
  supplied extraction, named by its path.
- Name the external revisions as section 3.2 gives them; they are the external
  versions this review relies on. Name no corpus commit, tree or blob id and no
  per-file hash.
- Give the UTC date of your examination, and list the material you were
  allowed and the material you actually read.

### 4.1 Report contract

Copied from `docs/verification.md`, section "Report contract — void if any part
is missing":

This complete contract applies to a report used to warrant tier 1. Focused
reviews retain their stated scope and carry no tier. Tier 2 requires a Lean
proof that passes the tier law's axiom audit and an independent whole-statement
fidelity audit; a compiler-assumed proof records `assumes: compiler` under
[[compiler_trust]].

A report opens with a **subject** block containing the reviewer's role and
independence facts, the frozen subject as its repository-relative paths and the
date it was frozen, the exact claim scope and convention, and the independent
reasoning and, when computational, code location and rerun instructions. Its
**independence** section records how the reviewer was separated from authorship,
which material was allowed and actually read, whether the frozen subject stayed
unchanged (what was read is the frozen text of those paths), and whether any
excluded communication or search exposure occurred. It records relevant facts
and their basis, not a runtime transcript. A reader must be able to resolve what
was assessed and why the review qualifies as independent.

Use identifiable sections for every contract part below; in a batch, file
(a)–(e) for each claim. Equivalent descriptive headings are acceptable when the
parts are unambiguous.

- **(a) Restatement.** Restate the claim in the reviewer's own words, preserving
  all quantifiers, scope conditions, and the convention.
- **(b) Checklist verdicts.** Give an item-by-item verdict against every
  bulleted canonical failure mode and named pattern below. Mark an inapplicable
  mode explicitly; silence is not a verdict. The two disciplines referenced
  after the list are checked under their home pages and reported where they
  apply, rather than counted as additional checklist items.
- **(c) Weakest steps.** Re-derive the weakest steps, up to three, in the
  reviewer's own words.
- **(d) Strongest attack.** Explain the strongest attack attempted and why it
  failed, or exhibit the defect and its exact witness if it succeeded.
- **(e) Dependencies.** Every claim consumed as a premise on which the proof's
  validity rests must stand at tier at least 1, with no `standing: stale` mark,
  in the live claim ledger at verdict filing. A tier-0 load-bearing citation
  fails the audit. Record the dependency reading used; do not silently use the
  frozen ledger when the relevant standing has changed.

A claim mentioned only as the identification or refutation target, as
terminology, or as quoted definitional material is not automatically an (e)
citation. Definitional material is admissible only after the reviewer confirms
it is well-defined without relying on the tier-0 claim's unproved assertions. An
explicit hypothesis of a conditional statement is assumed, not certified: the
audit can warrant the implication while leaving its antecedent unresolved. The
reviewer checks that the statement and standing expose this qualification and
that no conditional conclusion is presented as unconditional. When a dependency
is pending, report (e) under both the current and pending standing if the
verdict cannot wait; the grader identifies the applicable reading rather than
granting the prospective tier.

A batch-internal citation satisfies (e) exactly when the cited claim passes in
the same report and the report records an acyclic verification order, cited
claims before citing claims. External dependencies must already satisfy (e). The
same rule applies to separate reports accepted together: grade and promote the
cited claim first, then the consuming claim, and record that ordering on both
cards. Batch-internal dependencies are declared on claim cards like any other
dependencies. Circular promotion does not establish a foundation.

A conclusion needs more than agreement with an author's output. Preserve the
independent mathematical attacks and reasoning. When verification relies on
computation, retain its independent code under the evidence contract, with exact
arithmetic where required, necessary inputs, and concrete rerun instructions. A
scratch-only implementation cannot satisfy that recomputation requirement; a
purely mathematical verification need not manufacture executable evidence.

### 4.2 Audit checklist

Copied from `docs/verification.md`, section "Audit checklist — the canonical
failure modes":

Every failure mode here is demotion on sight, wherever found, with the finding
filed in the report:

- "almost all" quietly upgraded to "all";
- induction that presupposes termination;
- probabilistic or averaging heuristics presented as proofs;
- circular use of a statement equivalent to the claim;
- exceptional sets dropped from density arguments;
- finite verification cited as more than base-case coverage;
- convergence of a relaxed or averaged system standing in for the actual
  objects.

Named patterns checked explicitly, each an instance of a canonical mode above:

- **Model-class transport instead of entailment** (an instance of circular use
  on the classification side): classify an axiom-system or certificate-class
  extension by the model class it admits — what structures satisfy it — never by
  the syntactic form of its axioms; two syntactically parallel extensions can
  differ wildly in strength. The entailment check is mandatory: before calling
  an extension new, check whether the base system already entails it.
- **Uniformity over an infinite family asserted from finitely many instances**
  (an instance of finite verification overreach): a constant or bound verified
  on finitely many family members quietly claimed uniform in the family
  parameter. Every uniformity claim states whether its constants depend on the
  family parameter.
- **Extremal claims are audited in the claim's own units**: a sharpness,
  inf/sup, or attained/not-attained sentence is checked by computing the
  extremum in exactly the claim's own coordinates (exact-rational ratios for a
  ratio claim), never by re-verifying neighboring absolute quantities — slack
  margins, counts, exit codes — however many independent implementations agree
  on those: redundant re-verification of the same coordinates adds no eyes.
- **Consequence sentences are claim surfaces**: every "hence X" / "so no Y" on a
  claim page is auditable and refutable on its own, independent of the display
  it follows — attack them separately. A stronger reading of your own corollary
  is a NEW claim (its own id, its own verification), never an in-place upgrade.
  Prefer budget phrasing over forcing phrasing for quantitative consequences
  ("depletes at rate r, repaid by Z" over "forces Z"): budget forms state
  exactly what is proved; forcing forms smuggle a quantifier and die under
  attack.
- **Carry hypotheses actually used by a quantified argument**: when an argument
  relies on an inventory's boundedness or realizability, state that hypothesis
  and the family it concerns. Dropping it can turn a true per-inventory result
  into an unsupported global assertion. An infinite family does not itself
  require a boundedness hypothesis; valid nonconstructive arguments remain
  available.
- **A composition inherits its unproved premises**: if a component leaves a
  consumed clause owed or unsupported, the claimed proof lacks that link,
  however sound its arithmetic. The source may stand at any tier without
  asserting the clause consumed. State the missing clause as an explicit
  hypothesis or prove it. Without another complete argument, the conclusion
  remains unresolved; refuting its statement requires a disproof, not merely a
  defect in the proposed proof. Read source statements and standing against the
  actual composition.
- **Reproducibility notes are claims**: rerun instructions, "N/N checks pass"
  lines, and harness-coverage statements are auditable claims — rerun the stated
  line verbatim from committed bytes and refute mismatches exactly like
  mathematical statements.
- **Verifier quotations are claims**: a card sentence characterizing a
  verifier's ruling is checked against the filed report and independent legs; an
  absent or reversed ruling is refuted exactly like a mathematical statement;
  see [[approach_vetting]] for source fidelity. The grader or integrator, who
  are not blind, make this check; the reviewer's subject excludes the card's
  standing text.
- **Verdict words spelled in full**: refutation-failed (the claim survived
  attack) and refuted-as-stated (the pinned statement fell) compress to the same
  abbreviation and are opposites — write the verdict words in full, every time,
  in every surface that carries them.
- **Certified-bracket functions fail loudly**: a numeric routine returning
  brackets or enclosures under a step or iteration cap must raise on cap
  exhaustion, never return the cap artifact as if certified; phase-sensitive
  quantities of periodic data use period-safe windows. The catch pattern:
  hand-derive one instance analytically and refuse to believe the code until
  they agree.
- **A harness leg with no failing input is decoration**: a leg that passes on
  every input whether or not the claim holds checks nothing — for each leg, name
  the input that would make it fail; replace tautological legs with sampled
  checks that can fail on both sides of the claimed boundary.
- **A gate that reads caches instead of re-running is defective**: a final gate
  that parses previously written summaries — return-code green over cached bytes
  — certifies nothing, per [[anatomy]]'s evidence contract. Check explicitly
  that every gate the verdict rides re-executes its generators; re-run them
  yourself where the reading leaves doubt.

Two neighboring disciplines live elsewhere: account for correlated samples
before statistical inference under [[approach_vetting]], and match each proof or
computational check to its actual coverage under
[[anatomy#evidence|the evidence contract]].

State a discovered failure mode in reusable mathematical terms and preserve its
exact witness or argument. The authorized integrator corrects the reviewed
result and reassesses directly affected consumers. Inspect analogous uses when
there is a concrete reason to suspect the same error and the search is worth its
cost. A reviewer stays inside the commissioned read set; wider independent
review follows the commissioning criterion above.

### 4.3 Erdos-specific whole-claim report

Copied from `docs/verification.md`, section "Erdos-specific", subsection
"Whole-claim report":

Erdos reports use the part names below, which filed records cite; this form
governs the report contract here.

A report used for tier 1 contains every part below. Equivalent headings are
acceptable; a batch reports the mathematical parts separately for each claim.

- **Subject and independence.** Identify reviewer, frozen statement and
  conventions, proof/code/input paths, allowed and actual reading, exclusions,
  and any exposure. Give independent code locations and concrete rerun commands
  when computation is used. Record facts supporting independence, not a process
  transcript.
- **Restatement.** Restate the proposition in the reviewer's own words with
  every quantifier, hypothesis, and scope qualification.
- **Checklist.** Give an explicit verdict for each item below, including why an
  item is inapplicable. Silence is not a verdict.
- **Weakest steps.** Identify and independently rederive the weakest steps, up
  to three, including how they compose with their surrounding argument.
- **Strongest attack.** Explain the strongest attempted refutation and why it
  failed, or retain the precise defect and witness if it succeeded.
- **Premises.** Record the consumed local claims' current standing, the exact
  external-source interfaces and reading depth, all explicit assumptions, and
  any batch acceptance order.
- **Verdict and grading.** Give the mathematical verdict and limitations. A
  distinct grader records pass or void for the report contract and independence,
  with reviewer and grader attribution on the claim.

Noncomputational reviews retain the mathematical attacks without artificial
code.

### 4.4 Erdos-specific audit checklist

Copied from `docs/verification.md`, section "Erdos-specific", subsection "Audit
checklist":

Erdos reports give their checklist verdicts against the items below, whose names
filed records cite; this list governs the checklist part here.

Inspect each item against the precise proposition and its proof:

- Quantifiers and scope: almost-all versus all, eventual versus all-order, limit
  inferior versus superior, and exceptional sets or boundary cases.
- Circularity: a target or equivalent statement assumed in its own proof,
  including induction that already presupposes its intended conclusion.
- Model and convention changes: a relaxed, averaged, transformed, or abstract
  system substituted for the actual objects without a proved transfer; compare
  hypotheses and entailment, not similar vocabulary or formula shapes.
- Finite and statistical overreach: finite cases or heuristic averages used as
  universal proofs; correlated samples counted as independent evidence.
- Uniformity: constants, error terms, exchanges of limits or sums, and bounds
  over an infinite family justified at their claimed parameter dependence.
- Extremal conclusions: infima, suprema, attained values, and sharpness checked
  in the proposition's own units, with required existence and boundedness.
- Consequences and composition: each “hence” statement checked separately; every
  consumed clause, inventory property, and interface supplied at its actual
  strength. A sound computation cannot fill an unproved bridge.
- Computation: exact inputs and arithmetic or certified bounds, correct ranges
  and coverage, meaningful failing cases, and nonzero failure exits. Exhausted
  numerical limits must not masquerade as certified enclosures.
- Reproduction: stated rerun commands and coverage claims checked from retained
  inputs; required computations rerun rather than inferred from cached success.
- Source and verdict fidelity: quotations and characterizations checked against
  the exact source or independent report, without strengthening its finding.

Keep findings scoped to the failed statement or argument. A new reusable failure
mode needs its actual witness or derivation, not a ban by analogy. Focused
reviews use the relevant items while retaining their narrower remit.

### 4.5 Fidelity form

Copied from `docs/lean_authoring.md`, section "Statement fidelity and
validation", first paragraph (the rest of that section governs the corpus's own
Lean builds and gate):

Tier 2 requires a kernel proof and an independent audit of the whole intended
mathematical statement, accepted by a grader distinct from author and reviewer.
The report identifies the exact source version and the Lean modules it read, by
path and date, unfolds necessary definitions, and compares objects, quantifiers,
hypotheses, conventions, constants, exceptional cases, and conclusion. It
accounts for every clause and the exact source specialization. A theorem of a
weaker or conditional statement does not verify the original target. Preserve
partial coverage explicitly under [[verification]] without extending a verdict
beyond its reviewed subject or inferring public acceptance.

### 4.6 Verdict words

The rules allow only these verdict words. Copied from `docs/verification.md`,
section "Grading and claim standing":

If only the proposed proof fails, report **proof defective; statement
unresolved**. That is neither a disproof nor a successful verification. Use
**refuted-as-stated** for an actual disproof of the frozen statement, and
**refutation-failed** when the claimed proof survives the commissioned attacks
under the full contract.

Write **refutation-failed** and **refuted-as-stated** in full wherever verdicts
are carried. They are opposites despite sharing initials. Never abbreviate them
into an ambiguous verdict.

Copied from `docs/verification.md`, section "Erdos-specific", subsection
"Durable reports and current standing":

Use **refutation-failed** when a proof survives the commissioned attacks under
the full contract, **refuted-as-stated** for a disproof of the frozen statement,
and **proof defective; statement unresolved** when only its supplied argument
fails. Write the first two in full because their initials coincide. A void
report warrants no tier. An unsound disproof restores only the standing
independently warranted by the record; it does not automatically promote the
claim.

Give one verdict for each of the five claims, written in full. The claim that
each verdict decides is the claim of its row in section 2: that the Lean
statement says what the claim page's reading says and is the question with the
stated answer. Use **refutation-failed** when the claim survives your attacks,
and **refuted-as-stated** when you exhibit a difference between the Lean
statement and the reading or the question; say exactly where the difference
lies and what each side says.

## 5. Report location and durable home

Write the report to `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/review.md`.

Keep your independent reasoning in the report itself. Record each definition
you rely on by its repository, file path, line and revision; these are the
review's required mathematical inputs. If you use code, or need to keep an
input beside the report, put it in `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/util/`, and give in the report
each file's path, what it does and the exact command that reruns it. Keep
temporary work in your own scratch directory, outside the workspace.

Quote Lean exactly, and name its license beside the quotation.
formal-conjectures, Mathlib and Batteries are published under the Apache
License 2.0, and you may quote the declarations and definitions you compare.
From conjectures-tasks and conjectures-validator quote no more than the one
line that states a target or a declaration's header line, and say the rest in
words. The solution file that item 7 of section 3.3 names is under reserved
terms: quote from it no more than the lemma's header line, its line 1798, and
say the rest in words. Cite everything else by repository, commit, path and
line.

The record's durable home in the corpus is the card's verification folder,
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/`, where the record is filed after grading. You write
nowhere else in the corpus.

## 6. Dependency standing at verdict filing

No corpus claim is consumed (section 2), so there is no dependency standing to
check, and you do not read the claim ledger. Under the report's Premises part,
record that no corpus claim is consumed; record the external interfaces, which
are the formal-conjectures, Mathlib, Batteries and core definitions at the
pinned revisions that the statements reach, with your reading depth for each;
and record every explicit assumption, the three of section 2 among them. If
you find a consumed corpus claim, treat it as section 2 says.

## 7. Batch reproduction leg and second cycle

`docs/verification.md`, section "Independent routes and repeated review",
requires a structurally disjoint reproduction leg for a batch whose
verification relies on computation. This review compares statements by reading
and relies on no computation, so it needs no reproduction leg. If you do use a
computation, keep it as section 5 says.

This assignment supplies no earlier review's attack routes and asks for no
disjointness from one, so the second-cycle requirement does not apply to it.
