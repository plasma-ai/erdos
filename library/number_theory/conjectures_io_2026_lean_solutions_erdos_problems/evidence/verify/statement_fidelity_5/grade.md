---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/grade
title: "Grade: statement-fidelity review of Problems 579, 108, 944 and 1057"
desc: |
  Pass for the report on each of the five claims. The verdict accepted is
  refutation-failed for the four targets, for the Problem 579 target on one
  correction to the problem page's Formulation, given here, and
  refuted-as-stated for the lemma of the Problem 108 record against one
  sentence of the claim page. The assignment's defects are resolved.
created: 2026-11-29T07:20:47Z
updated: 2026-12-04T01:58:19Z
---

# Grade: statement-fidelity review of Problems 579, 108, 944 and 1057

***

In this record "the card folder" is
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/`, and
paths that begin `evidence/` are relative to it.

## Subject and independence

**Grader.** An independent grader in a fresh context, given only its grading
task. It did not write the report, the assignment, the extraction, the claim
pages, the problem pages, the Lean files or the formal-conjectures statements,
and it took no part in the context in which any of them was written. It is
distinct from the pages' authors and from the reviewer. It worked in isolation
and contacted no one. Model: Claude Opus 5.5. The report discloses the same
model for the reviewer; the two ran in separate fresh contexts, each given only
its own task.

**Date of examination.** 2026-11-29 (UTC).

**What was graded.**

- The report, `evidence/verify/statement_fidelity_5/review.md`.
- The assignment it answers,
  `evidence/assets/statement_fidelity_5/assignment.md`.
- The frozen extraction it read, the nine files of
  `evidence/assets/statement_fidelity_5/extraction/` (`index.txt` and
  `01_e0579_claim.txt` to `08_e1057_problem.txt`).

**The reviewed subject.** The text of these eight corpus pages as they stood at
the corpus's commit of 2026-11-29T06:09:03Z, read by the reviewer through the
extraction, and lines 13, 15 and 1797 to 1800 of the solution file of the
Conjectures.io record `8c083793-9c3c-4960-8a23-869e54fcb584` (Problem 108),
<https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution/download>,
which the library does not hold:

- `wiki/problems/extremal_graph_theory/E0579/claims/2026_10_03_jordan.md`
- `wiki/problems/extremal_graph_theory/E0579/_index.md`
- `wiki/problems/graph_coloring/E0108/claims/2026_09_15_kohlmeyer_kruer.md`
- `wiki/problems/graph_coloring/E0108/_index.md`
- `wiki/problems/graph_coloring/E0944/claims/2026_09_11_kruer_kohlmeyer.md`
- `wiki/problems/graph_coloring/E0944/_index.md`
- `wiki/problems/integer_sequences/E1057/claims/2026_10_10_jenw1n.md`
- `wiki/problems/integer_sequences/E1057/_index.md`

**External revisions**, as the assignment names them.

- formal-conjectures (<https://github.com/google-deepmind/formal-conjectures>)
  at `7d1a8c9912747679d0093f6d1216420c33ee5ffa`, and at the cited commits
  `d5ba143cc2fafd48cc6d5b6320a3aab287c38df7` and
  `6fbb54f24ccc2e64dcfaffc28c58950e377110d2`.
- conjectures-tasks (<https://github.com/conjectures-io/conjectures-tasks>):
  `tiers/tier-1/formal-conjectures-audit-fixes.patch` at
  `2a58149e6edb0f1dc15b32391f8c29fdd85e9db3`,
  `7af5c26410631a213de97a3d327a5fac8ad9ca14` and
  `78b724408bb5d5a0600441bcc4851273447e7d3c`; the task folders
  `pool/tier-1/erdos-579-counterexample` at `2a58149e…`,
  `pool/tier-1/erdos-108-counterexample` and
  `pool/tier-1/erdos-944-formalized` at
  `275ef4824c41d41f97ac4e9fff95ca471de9341d`, and
  `versions/fc-v2-erdos1057-erdos-1057-89043d2c6193205901d196e4-formalized` at
  `fdf8b83a74b4edf4419462dc0ff242c21eee4a05`. The tasks name the trees
  `6a786f997e18e8f095762a2830d191b7e25e505e` (F1) and
  `8432eac998110a563e03df65a28c117e97c8c142` (F2 to F4); the assignment
  assigns `4b69a7dca3e731dd1f28cb523b9ebd2ea32527f4` to F5.
- conjectures-validator
  (<https://github.com/conjectures-io/conjectures-validator>),
  `lean/TaskSupport.lean` at `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- The replay environment: Lean `v4.34.1`; Mathlib
  (<https://github.com/leanprover-community/mathlib4>) at
  `d13f23b723b8a846827a245b89c10fc7d3f11612`; Batteries at
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`; the port diffs
  `fc_6a786f99.diff`, `fc_8432eac9.diff` and `fc_4b69a7dc.diff` in
  `evidence/assets/ports/`. The task trees' own Mathlib revisions
  `0df444a360eaa60ab8c11dca51a86af692955474` (F1 to F4) and
  `065356127b1dc0016f66b7283ce0ce2c4055aa55` (F5) were read for comparison.

**What the grader read.** The task; the report, the assignment and the nine
extraction files in full; from the corpus at its commit, `docs/verification.md`
(the governing sections), `docs/lean_authoring.md` ("Statement fidelity and
validation", first paragraph) and `docs/anatomy.md` ("Tiers"); the eight full
pages at the commit, for the extraction check only; the six permitted lines of
the solution file, by the assignment's command; the three port diffs. From the
public repositories, at the revisions above: the four problem files,
`lean-toolchain`, `lake-manifest.json`, `lakefile.toml`, the two root files,
`FormalConjecturesUtil/Answer.lean`,
`FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean` and
`FormalConjecturesForMathlib/NumberTheory/Carmichael.lean` of
formal-conjectures, and `579.lean`, `108.lean`, `1057.lean` and `Carmichael.lean` at the cited
commits; the three patches; the four `Challenge.lean` and `manifest.json` files
and the Problem 108 header and footer; `lean/TaskSupport.lean`; Lean core
`src/Init/Meta/Defs.lean` and `src/Init/Core.lean` at `v4.34.1`; and at all
three Mathlib revisions the files `Girth`, `Coloring/Vertex`, `Copy`, `Maps`,
`Clique`, `Subgraph`, `DeleteEdges` and `Finite` under
`Mathlib/Combinatorics/SimpleGraph/`, `Mathlib/NumberTheory/FermatPsp.lean`,
`Mathlib/NumberTheory/CarmichaelNumber.lean` and `Mathlib/Data/Set/Card.lean`.
To resolve assignment defects, as the task allows, it also read from
conjectures-tasks `source-metadata.json` in the four task folders,
`task-version.json` in the F5 task folder, and the audit patch at
`275ef4824c41d41f97ac4e9fff95ca471de9341d` and at
`fdf8b83a74b4edf4419462dc0ff242c21eee4a05`.

**The grader's exposures.** (1) When the grader first read a file in the given
working tree, the repository's root agent-instruction file was placed in its
context automatically. It holds general repository rules and no text about the
four problems, the records or any review. (2) Reading the eight full pages for
check 2 exposed the grader to their standing, acceptance, certification and
replay-record text, the claim pages' metadata (their status and claim fields),
a forum post quoted on the Problem 108 claim page, and the pages' Current
assessment sections; the cut acceptance paragraphs include the corpus's own
statement checks and remarks on earlier replay records. None of it is used in
the grader's finding below; where the finding touches the same points, it rests
on the Lean sources and the task records named here. (3) The conjectures-tasks
`source-metadata.json` files print formal-conjectures' category tag for each
declaration ("research open"); that is catalog metadata, not a check of the
proofs or the statements. (4) Patch `78b72440…` carries unrelated files; only
their names and the lines a keyword scan printed reached the grader. (5) Once,
the grader listed the folder `evidence/verify/statement_fidelity_5/`, which the
task does not allow; the listing showed only `review.md`, which the grader was
given.

## The assignment

**The seven items.** All seven are present. (1) Section 1 gives a refutation
charge that names the failure routes, including unsound consequence sentences
and junk or degenerate values, and asks for serious attempts. (2) Section 2
gives each claim, its reading and question by extraction file, its stated
answer, the conventions, three explicit assumptions and the consumed ledger
rows (none), with the derivation stated. (3) Section 3 gives the subject by
repository-relative paths and the freeze time, the extraction's path and the
external revisions. (4) Section 4 copies the contract and checklists. (5)
Section 5 gives the durable home and the instructions to keep reasoning, inputs
and any code. (6) Section 6 explains why no dependency standing needs checking.
(7) Section 7 explains why no reproduction leg and no second cycle apply. The
exclusions are respected: the assignment carries no private plans, motivating
narrative, argument for the claims or sibling verdict.

**Sections 4.1 to 4.5.** The grader compared each section line by line with
the rule pages at the commit. Section 4.1 is identical to "Report contract —
void if any part is missing"; 4.2 to "Audit checklist — the canonical failure
modes"; 4.3 to the Erdos-specific "Whole-claim report"; 4.4 to the
Erdos-specific "Audit checklist"; 4.5 to the first paragraph of "Statement
fidelity and validation". Nothing is missing or changed. Section 4.6 is a
labelled excerpt: it copies the two verdict paragraphs of "Grading and claim
standing" and omits the intervening paragraphs on stale standing and on
refutation certificates, which govern no verdict word; it also copies the
verdict paragraph of "Durable reports and current standing" exactly.

**Neutrality.** The assignment's descriptions of the subject are neutral. They
say what each page claims and what is in or out of scope, and give no reason
why a claim should hold. Two passages convey that the corpus replayed the
proofs: assumption A1 ("the corpus's kernel replay is the check of that") and
the kept words "which the kernel replayed with it", which assumption A2
neutralizes. They concern proofs, which are out of scope and assumed, not the
statements under review.

**Facts the assignment states.** The grader checked each statement of fact
about the subject against the sources. These are right: the shape of every
`Challenge.lean` and the negation for F1 and F2; the elaborator's home; the
pins of formal-conjectures at `7d1a8c99…` (`leanprover/lean4:v4.33.1`, Mathlib
`0df444a…`, Batteries `4488d40d…`); the F5 patch's pins
(`v4.35.0-rc2`, Mathlib `065356…`, Batteries `ed9b316a…`); the port diffs'
replay pins (Mathlib `d13f23b…`, Batteries `f2effa3d…`, Lean `v4.34.1`); the
cited commits; the header and footer files; and that the six lines hold the
whole of the lemma's statement. Two are not supported by the sources the
assignment names. First, no port diff sets `weak.google.answer`, so the
sentence that the replay was "built with the option `weak.google.answer` set to
`"always_true"`" has no basis in the read set. Second, "The four tasks pin three
different trees" holds by tree id for F1 to F4 only: the F5 manifest names no
tree. Both are resolved under "Assignment defects" and change no verdict.

## The extraction

**Check.** The grader printed each of the eight pages at the commit and
compared it with its extraction file by a script in its scratch storage, which
splits each file at its marker lines and finds each kept span verbatim and in
order in the page. All eight files pass: every kept span is the page's text
unchanged, every removed span sits under a marker, and nothing was added beyond
the markers.

**What the cuts removed.** Claim pages: frontmatter other than title and
description (name, authors, status, claim, scope, evidence, dates, links); the
words of titles and descriptions that say who verified, certified or accepted a
proof; the accounts of the proofs (the Problem 579 construction, the Problem
108 arc-graph construction, the Problem 944 bridge lemma and witnesses, the
Problem 1057 route and its zero-free input); authorship and posting paragraphs;
a quoted forum post (Problem 108); the dependence paragraphs; and the
Acceptance, certification and replay-record paragraphs, which include the
corpus's own statement that each target's type equals its task statement.
Problem pages: frontmatter, the description's standing sentence, navigation
links, Status, Provenance (579), Source and References; the Formalization
paragraphs (for 108, 944 and 1057 whole, for 579 after the quoted declaration);
and every later section, including Current assessment.

**Cut text the review needed.** None. The cut Formalization paragraphs of
Problems 108 and 1057 only point to the formal-conjectures file, as the kept
claim pages also do. That of Problem 944 points to the file at another commit
and reports the catalog's tags and an outside formal proof of the case $k=4$,
$r=1$; that is standing and literature, not a description of the target. The
cut Acceptance paragraphs assert that each target's type matches the task
statement; that is the author's own check, which the reviewer rightly did not
have and replaced with its own derivation. The cut proof accounts bear on
whether the proofs establish the pages' wider claims, which is outside this
review.

**Kept text a reviewer should not have had.** Two small items. The kept F3
sentence includes "which the kernel replayed with it", verification-record
words that item 3 would cut; the assignment kept them because the rest of the
sentence is F3's reading, and neutralized them by assumption A2. The kept F4
sentence calls the finiteness remark "author-recorded", a standing word. Under
the content test neither is material: the report draws nothing from them, and
both concern proofs or provenance, not what a statement says.

## Assignment defects

The report discloses four points under "Assignment defects and other
disclosures" and an open point under D5. The grader rules on each and on one
further mapping the report did not check.

1. **The answer option.** Defect: the assignment's sentence that the replay was
   built with `weak.google.answer = "always_true"` is unsupported; no port sets
   it. The reviewer's handling was sound: the option's registered default is
   `alwaysTrue` (`FormalConjecturesUtil/Answer.lean`, lines 66 to 69). The
   grader adds that no replay tree holds a library that sets another value. The
   upstream `lakefile.toml` declares `FormalConjecturesAnswerPostpone` with
   `weak.google.answer = "postpone"` over the same modules; patch `2a58149e…`
   deletes it (F1 tree), port `fc_8432eac9.diff` deletes it (F2 to F4), and
   patch `78b72440…` deletes it (F5 tree). So the problem modules are built
   with the default in every replay tree. No verdict is left unsupported.
2. **The postpone library in the F2 to F4 task tree (report D5).** The report
   left open which option governs that task's own tree. Resolved by the task
   folders' `source-metadata.json`: for `Erdos108.erdos_108` and
   `Erdos944.erdos_944` (and for `Erdos579.erdos_579`) the generator records
   `"contains_answer_annotation": false`, `"contains_sorry_in_type": false` and
   a pretty-printed type that begins `True ↔`. The task trees therefore give
   the same types as the replay. This matters for F4, whose reading speaks of
   the statement "at the formal-conjectures commit Conjectures.io's task pins
   with its answer instantiated to true"; that sentence holds in the task's
   own tree too. No verdict is left unsupported.
3. **The F5 tree.** Defect: the F5 manifest names no tree, so the assignment's
   link between that task and tree `4b69a7dc…` rests on the assignment alone.
   Resolved: the task folder's `task-version.json` pins
   `leanprover/lean4:v4.35.0-rc2`, Mathlib `065356…` and Batteries `ed9b316a…`,
   the pins patch `78b72440…` writes; it records the local constants
   `Erdos1057.carmichaelCounting`, `Erdos1057.erdos_1057` and the root
   `IsCarmichael` of `FormalConjecturesForMathlib/NumberTheory/Carmichael`; and
   its `source-metadata.json` records a type beginning `True ↔`. The audit
   patch at the task folder's commit is byte-identical to the one at
   `78b72440…`. The F5 claim is in any case judged in the replay tree that the
   port diff `fc_4b69a7dc.diff` defines, whose removed manifest lines match
   that patch. No verdict is left unsupported.
4. **Consumed ledger rows.** The report found none. The grader agrees: the
   extraction names no L-number, and the links to the Rödl and Nguyen–Walczak
   claim pages are literature mentions that no fidelity claim consumes.
5. **Not disclosed by the report: the task folders' commits.** The F2 to F4
   task folders are at `275ef482…` while their patch is named at `7af5c264…`;
   the F5 folder is at `fdf8b83a…` while its patch is named at `78b72440…`. The
   grader compared the patch file at each folder's commit: each is
   byte-identical to the one the assignment names. This is not a defect.
6. **The kept verification words and A1.** Discussed under "The assignment"
   and "The extraction": not a defect that needs a fresh review, and
   immaterial.

## Contract, part by part

**The review as a whole.** The Subject and independence part identifies the
reviewer by role, independence facts and model; gives the frozen subject by
path and freeze time and says it was read through the extraction; states the
claim scope and conventions; lists the external revisions as the assignment
names them; lists the material allowed and read; records the one exposure; and
gives the date. It has a shared derivation (D1 to D6), a list of definitions
relied on by repository, file, line and revision, and a statement that no
computation was used, so no code and no rerun command are owed. The report
names no corpus commit and no per-file hash, puts no machine path in the
record, quotes from conjectures-tasks one target line, quotes from the solution
file only line 1798, and names the license beside each formal-conjectures and
Mathlib quotation. All present and adequate.

**Each claim.** For each of F1 to F5 the report has a Restatement; a Checklist
that gives an explicit verdict on all ten Erdos items, all seven canonical
failure modes and all twelve named patterns (the grader counted each list for
each claim), with a reason for every item marked not applicable; three Weakest
steps rederived; a Strongest attack; a Premises part with the consumed corpus
claims (none), the external interfaces with reading depth, assumptions A1 to
A3 and the batch order; and a verdict with limitations, written in full. Every
part is present.

Whether each part does what the contract asks:

- **F1.** All parts do their work, with one gap. The checklist marks
  "Extremal conclusions" and "Carry hypotheses actually used" as finding F1-c,
  but the verdict does not say whether the interval sentence stands or why a
  hit on a named pattern leaves the claim standing. The grader resolves this
  below. "Circularity: not applicable; no proof is under review" is a thin
  reason, but adequate, since the Restatement compares the target with the
  Statement itself and not only with the page's own Formulation.
- **F2.** All parts adequate.
- **F3.** All parts present. The checklist's "fail on the object" for finiteness
  is inconsistent with F2 and F4 (see "Disagreements"); it does not affect the
  verdict, which rests on the subgraph class.
- **F4.** All parts adequate.
- **F5.** All parts adequate. One sentence of the Strongest attack is
  imprecise (see "Disagreements"); the attack's conclusion stands.

## Independence and exposure ruling

**The reviewer's independence.** The report records a fresh context, the
assignment as its only brief, no part in authorship, isolation and no contact.
Nothing in the report points to authorship or to excluded material. Accepted.

**Exposure 1: the repository's root agent-instruction file.** The grader
received the same file in the same way and read it. It holds general rules on
the repository's layout, gates, conventions and publishing, and no text about
Problems 579, 108, 944 or 1057, the records, their standing or any review.
Content test: nothing in the report could only have come from it, and no
attack's direction or the strength of any charge follows it. Immaterial.

**Exposure 2: unrelated files in patch `78b72440…`.** Only file names and
keyword-scan lines of unrelated mathematics reached the reviewer. Immaterial.

**Wider content test.** The grader checked whether any point of the report
could only have come from the cut text it saw in check 2. It found none. The
attack on the type of $r$ in F2 is invited by the kept "Formal statement"
section, which discusses that type. The two finiteness routes of F4 and the
Rödl bridge in F3 are standard mathematics. The resolution of the answer
marker follows from the allowed sources. Ruling: the review is independent,
and both disclosed exposures are immaterial.

## The grader's own finding

### Shared facts

**The elaborator.** In `lean/TaskSupport.lean` (conjectures-validator,
`bc4e1f7d…`) the elaborator `fcTypeOfName%` (lines 54 to 60) calls
`constantType`, which returns the named constant's stored type with no change
(lines 8 to 10). The answer-replacing elaborators (lines 70 to 97) are not used
by any task. Each task's `Challenge.lean` line 6 states the target; for
example (conjectures-tasks, task folder `pool/tier-1/erdos-108-counterexample`
at `275ef482…`):

```lean
theorem target : ¬ (fcTypeOfName% "Erdos108.erdos_108") := by
```

The 579 task negates `Erdos579.erdos_579` in the same way; the 944 and 1057
tasks have no negation.

**The answer marker.** `FormalConjecturesUtil/Answer.lean` at `7d1a8c99…`
(formal-conjectures, Apache License 2.0), lines 138 to 139:

```lean
      if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
        return .const `True []
```

In Lean `v4.34.1`, `↔` is plain notation for `Iff` (`src/Init/Core.lean`,
line 197), so `answer(sorry)` is elaborated against the binder type `Prop`,
which is `Expr.sort .zero`; and syntax equality is `Syntax.structEq`, which
ignores source positions (`src/Init/Meta/Defs.lean`, lines 518 to 527). Each
stored type is therefore `True ↔ P`, with no annotation left. The task
generator's own records agree for all four declarations (`source-metadata.json`
in each task folder, as above). So the targets are `¬(True ↔ P)` for F1 and
F2, which is `¬P`, and `True ↔ P` for F4 and F5, which is `P`.

**Patches and ports.** Patches `2a58149e…` and `7af5c264…` touch no file that
the four statements reach; patch `78b72440…` changes `1057.lean` only at line
46 (`IsCarmichael` to `_root_.IsCarmichael`). The ports touch none of the
problem files and none of `Coloring/Vertex.lean`, `Carmichael.lean`,
`Answer.lean`. A scan of every added and removed line of the three patches and
three ports for instances, notation, macros, syntax, attributes and options
found nothing in scope of the statements: the patch `78b72440…` adds a
`Decidable` instance and `set_option` lines only in unrelated files, and port
`fc_4b69a7dc.diff` removes one instance on quadratic algebras over the
rationals. `FormalConjecturesUtil.lean` imports all of Mathlib and all of
`FormalConjecturesForMathlib`, so every statement sees the same definitions.

**Definitions across revisions.** The definitions the statements reach have the
same meaning at Mathlib `0df444a…`, `065356…` and `d13f23b…`. The grader read
`egirth` and `girth`, `Colorable` and `chromaticNumber`, `Copy`,
`IsContained` and `Free`, `comap` and `completeMultipartiteGraph`,
`IsIndepSet`, `IsNIndepSet` and `indepNum`, `Subgraph.coe`, the top subgraph,
`Subgraph.induce` and `Subgraph.deleteVerts`, `deleteEdges`, `edgeFinset`,
`ProbablePrime` and `FermatPsp`, and `Set.ncard` at all three. For example
(Mathlib `d13f23b…`, `Mathlib/Combinatorics/SimpleGraph/Girth.lean`, lines 121
to 122; Apache License 2.0):

```lean
noncomputable def girth (G : SimpleGraph α) : ℕ :=
  G.egirth.toNat
```

`Nat.IsCarmichael` exists at `065356…` and `d13f23b…`
(`Mathlib/NumberTheory/CarmichaelNumber.lean`, line 47) and not at `0df444a…`.
At `0df444a…` the binders of `Copy`, `IsContained` and `Free` are named
differently; the definitions are the same.

**Cited commits.** `579.lean` at `d5ba143c…` is byte-identical to `579.lean` at
`7d1a8c99…`. `108.lean` and `1057.lean` at `6fbb54f2…` differ from `7d1a8c99…`
only by the lines `module`, `public import FormalConjecturesUtil` and
`@[expose] public section`, which govern visibility. `Carmichael.lean` is
identical at both.

### F1: the Problem 579 target

The target is `¬P` with `P` the type of `erdos_579` at
`FormalConjectures/ErdosProblems/579.lean`, lines 52 to 56, under
`open scoped Classical in`. The problem page's quotation of the declaration
matches those lines exactly apart from line breaks, and the task record's
pretty-printed type is `True ↔` followed by the same proposition. So `¬P` says:
some $\delta>0$ is such that for every $c>0$ there are infinitely many $n$ and
a graph on $n$ labelled vertices with no subgraph copy of $K_{2,2,2}$, at least
$\delta n^2$ edges and independence number below $cn$. That is the negation of
the Statement as the Formulation reads it, with the same quantifier order and
the same counting.

**The grader's own attack: is `¬P` trivially true?** If the negation could be
witnessed by a degenerate family, the target would say less than the
Statement's falsity. The grader looked for one. Complete bipartite graphs are
$K_{2,2,2}$-free and have about $n^2/4$ edges, but their independence number is
about $n/2$, so they fail $\alpha<cn$ for small $c$. Small $n$ cannot help,
since the negation needs infinitely many $n$. `indepNum` on `Fin n` is the
supremum of a set of naturals that contains $0$ and is bounded by $n$, so it is
the true independence number and has no junk value. `Free` forbids an injective
homomorphism, which is subgraph containment, the Statement's sense. The attack
failed: `¬P` has exactly the content of the Statement's falsity.

**The interval sentence (report finding F1-c).** The Claim's last sentence says
that, with Theorem 1 of the 1983 paper, $\theta(K_{2,2,2})$ lies in
$[3/2048,1/8]$. The problem page defines
$\theta(H)=\lim_{\epsilon\to0}\lim_{n\to\infty}\mathrm{RT}(n,H,\epsilon n)/n^2$.
The Claim's density sentence gives, for each $\epsilon>0$, infinitely many $n$
with $\mathrm{RT}(n;K_{2,2,2};\epsilon n)\ge(3/2048)n^2$. That bounds the upper
limit in $n$, not a limit, and nothing in the subject shows that the inner
limit exists. As written, the sentence asserts the value of a quantity whose
existence is not established, which is a failure of the "Extremal conclusions"
item (required existence) and of "Carry hypotheses actually used". The same gap
sits in the Formulation's own sentence that "$\theta(K_{2,2,2})=0$ ... says the
same": the Statement implies that the upper limits tend to $0$, but not that
each inner limit exists. With the upper limit in the definition both sentences
are exact. The outer limit then exists, because the upper limit is
nondecreasing in $\epsilon$. The lower end follows from the density sentence.
The upper end follows from Theorem 1 as the page states it: for $\delta>1/8$
some $c$ gives $\mathrm{RT}(n;K_{2,2,2};\epsilon n)<\delta n^2$ for large $n$
and every $\epsilon<c$, so $\theta\le\delta$. The grader's acceptance of F1 is
therefore conditional on the correction given under "Grade".

Finding: the Lean statement is the negation of the Statement, as the reading
says. The interval sentence needs the correction.

### F2: the Problem 108 target

The target is `¬P` with `P` the type of `erdos_108` at
`FormalConjectures/ErdosProblems/108.lean`, lines 36 to 41. The task record's
pretty-printed type shows the casts `↑f ≤ G.chromaticNumber` and
`H.coe.chromaticNumber ≥ ↑k` and no cast in `H.coe.girth ≥ r`. That confirms
from the generator's side what elaboration gives: $r$, $k$ and $f$ are natural
numbers. `girth` is $0$ on an acyclic graph. The report's two convention
arguments hold. A forest has chromatic number at most $2$, so the girth
convention matters only at $k=2$, where both forms hold with $f=r$. The
all-graphs form is equivalent to the finite form by the de Bruijn–Erdős
theorem, in each universe, since finite graphs exist in every universe.

**The grader's own attack: junk subgraphs.** `G.Subgraph` allows a subgraph with
an empty vertex set or with isolated vertices. The empty subgraph has girth $0$
and chromatic number $0$, so it never meets `girth ≥ r` with $r\ge4$.
Isolated vertices change neither girth nor chromatic number. So no junk
subgraph can make `P` true, or `¬P` false, for a reason the Statement does not
share. The explicit hypothesis `Nonempty V` excludes only the empty graph,
which no $f\ge1$ admits and which $f=0$ cannot help. The attack failed.

Finding: `¬P` is exactly the negation of the Statement, as the page's "Formal
statement" section says.

### F3: the lemma `counterexample_family`

The grader read the six lines by the assignment's command. Line 13 opens
`SimpleGraph` and line 15 declares the universe `u`. Line 1797 is a docstring.
The header line, line 1798 (solution file, under reserved terms; quoted as the
task permits), is:

```lean
theorem counterexample_family (M : ℕ) :
```

Lines 1799 and 1800, in words: there are a type `V` in universe `u` and a
simple graph `G` on it with `V` nonempty, `M` cast to `ℕ∞` at most
`G.chromaticNumber`, and every subgraph `H` with `5 ≤ H.coe.girth`
`6`-colorable. The header file opens `namespace Bounty` after importing the
problem file and `TaskSupport`; the footer closes it.

A proof of the lemma answers the Statement no at $r=5$, $k=7$: given $f$, take
$M=f$; every subgraph of girth at least $5$ is $6$-colorable, so has chromatic
number at most $6<7$. That holds in the same universe as `target.{u}`, and for
every $r\ge5$ and $k\ge7$. The Acceptance sentence describes the lemma exactly.

Claim sentence 2 says more. It constrains every four-cycle-free subgraph,
which includes subgraphs with triangles, while the lemma constrains only
subgraphs of girth at least $5$. It also says "finite"; that difference alone
is bridged by the de Bruijn–Erdős theorem, as in F2 and F4.

**The grader's own attack: how far apart are the two?** Sentence 2 implies the
lemma directly, since a subgraph of girth at least $5$ is four-cycle-free. The
lemma implies sentence 2 only with Rödl's theorem (the case $r=4$: large
chromatic number forces a triangle-free subgraph of large chromatic number) and
de Bruijn–Erdős. Take the lemma's graph with chromatic number at least Rödl's
bound for $M+1$. Pass to a finite subgraph, and inside it to a triangle-free
subgraph of chromatic number above $M$. Each four-cycle-free subgraph of that
graph is then a forest or has girth at least $5$, so it is $6$-colorable. So
the two are equivalent only through a substantial outside theorem that is
itself a case of Problem 108. The lemma's type does not say sentence 2, and a
proof of the lemma does not by itself verify it. The grader also checked that
the lemma is consistent with the page's other sentences: it leaves the cases
$r\ge5$, $2\le k\le6$ open, as the page says, and it does not conflict with
Rödl's theorem at $r=4$, since its triangle-free subgraphs may contain
four-cycles.

Finding: the difference the report exhibits is real. It lies between the
lemma's type and Claim sentence 2, in the class of subgraphs constrained. The
rest of F3 survives.

### F4: the Problem 944 target

The target is `P`, the type of `erdos_944` at
`FormalConjectures/ErdosProblems/944.lean`, line 45, with
`Erdos944.SimpleGraph.IsErdos944` at lines 36 to 37. The page's quotation,
`True ↔ ∀ k ≥ 4, ∀ r ≥ 1, ∃ V G, Erdos944.SimpleGraph.IsErdos944 G k r`, is
character for character the task record's pretty-printed type. The predicate
unfolds through
`FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean`
at `7d1a8c99…` (formal-conjectures, Apache License 2.0), lines 57 to 58:

```lean
def IsCriticalEdges (edges : Set (Sym2 V)) : Prop :=
  (G.deleteEdges edges).chromaticNumber < G.chromaticNumber
```

and line 81, `IsCritical k`: chromatic number equal to `k`, and for every
vertex the induced subgraph on the other vertices has smaller chromatic number
than the top subgraph. The report's readings of padded edge sets and of both
finiteness routes hold. The second route, through the junk value of `ncard`,
needs no choice: an infinite edge set is critical and has `ncard` $0$, so the
edge set is finite, and no vertex is isolated, so the graph is finite.

**The grader's own attack: is the edge clause vacuous?** If no edge set were
ever critical, the clause "every critical set has more than $r$ elements" would
hold for free and the predicate would reduce to vertex-criticality. It is not
vacuous. For a graph of chromatic number $k\ge4$, deleting all edges leaves
chromatic number at most $1$, so the full edge set is critical, and the clause
says that the smallest critical edge set has more than $r$ elements. The
wording says the same. The attack failed.

Finding: `P` is the Statement's question for finite graphs, and `True ↔ P`
states the affirmative answer, as the page says.

### F5: the Problem 1057 target

The target is `P`, the type of `erdos_1057` at
`FormalConjectures/ErdosProblems/1057.lean`, line 55, with
`carmichaelCounting` at lines 45 to 46 as patched; the patched line, from the
audit patch (conjectures-tasks, `78b72440…`), is:

```lean
  ({n : ℕ | _root_.IsCarmichael n ∧ (n : ℝ) ≤ x}.ncard : ℝ)
```

`IsCarmichael` is at
`FormalConjecturesForMathlib/NumberTheory/Carmichael.lean`, lines 36 to 37, at
the root namespace (formal-conjectures, Apache License 2.0):

```lean
def IsCarmichael (n : ℕ) : Prop :=
  ∀ b ≥ 1, n.Coprime b → n.FermatPsp b
```

With `Nat.FermatPsp n b` equal to `ProbablePrime n b ∧ ¬n.Prime ∧ 1 < n` and
the base $b=1$ coprime to every $n$, the predicate says that $n>1$ is composite
and $n\mid b^{n-1}-1$ for every base $b\ge1$ coprime to $n$. That is the usual
definition, and it is equivalent to Mathlib's `Nat.IsCarmichael`. The counted
set is bounded, so `ncard` is its size, and $n=0$ is excluded. With
$1\le C(x)\le x$ for $x\ge561$, $\log C(x)/\log x\to1$ is $C(x)=x^{1-o(1)}$.
The F5 task's own record names the root `IsCarmichael` of that file as the
constant used, which settles which name the patched line resolves to.

**The grader's own attacks.** (1) The declaration's docstring defines a
Carmichael number as a composite $n$ with $b^n\equiv b\pmod n$ for all $b\ge1$.
That differs from the coded definition in form. The two are equivalent for
composite $n$: both are equivalent to Korselt's criterion. A Fermat
pseudoprime to every coprime base is squarefree, since a base of order
$p(p-1)$ modulo $p^2$ would need $p\mid n-1$. So a reader who goes by the
docstring is not misled. (2) The limit is taken over real $x$, while $C$ is a
step function on the integers. For $N\le x<N+1$, $C(x)=C(N)$ and
$\log(N+1)/\log N\to1$, so the real limit and the integer limit agree. Both
attacks failed.

Finding: the target is the question with the affirmative answer, and the page
describes the statement, the definition and the patch rightly.

## Rulings on the report's findings and limits

- **D1 to D6 (shared derivation).** Sound, with two corrections of detail (see
  "Disagreements"). The open point in D5 is resolved under "Assignment
  defects", item 2.
- **F1-a (the target states only $\neg P$).** Sound. The density, the
  sublinear independence number and the literature answers are not stated by
  the target, and the kept text does not attribute them to it. They are part of
  the reading but outside what the fidelity claim covers; their support lies in
  the proof and the papers, which were not reviewed.
- **F1-b (polarity of "with its open answer fixed to true").** Sound as a
  wording note, not a misdescription. In the kept text "formal target" names
  the statement the disprove task attacks; the same sentence says the
  Formulation reads "that statement" as the Statement, and the Claim states
  falsity. No correction is required. Writing "the negation of" would remove
  the ambiguity.
- **F1-c (the interval sentence).** Sound as a finding. The report did not
  resolve it, and the grader does: the sentence is part of the reading F1
  covers, since section 2 of the assignment puts every consequence sentence of
  the kept text inside the review. As written it does not follow without an
  unstated existence of a limit, and the same gap affects the Formulation's
  $\theta=0$ sentence. The pass on F1 depends on the correction under "Grade".
- **F1-d ("edge density $3/2048$").** Sound and minor. The description's
  normalization by $n^2$ is the one the Claim's display uses. No correction
  needed.
- **F1 limitations** (whether the record proves the result at density
  $3/2048$; whether the papers say what the page attributes to them). Sound and
  within scope; the grade covers neither.
- **F2-a (the family sentences are not stated by the target).** Sound. The
  description's "finite graphs ... whose four-cycle-free subgraphs are
  $6$-colorable", the title's "at girth five and seven colors" and Claim
  sentences 2 and 3 are part of the reading. They are not claims about what
  the target says, and the F2 pass does not cover them. For the page: neither
  reviewed Lean statement warrants the four-cycle-free form (F3), so the page
  must not present it as what the Lean record states. The answer "no", the
  pair $r=5$, $k=7$ and "hence no $f(7,5)$ exists" are warranted at statement
  level by the target together with the lemma.
- **F2-b (finiteness justified at statement level).** Sound.
- **F2-c (the corpus manifest's revision).** Sound and immaterial: `girth` has
  the same definition at all three Mathlib revisions.
- **F2 limitations** (the proof, the record page, the corpus's own manifest).
  Sound.
- **F2's last sentence** ("the refutation holds under both readings").
  Correctly placed by the report. The proof's finiteness is outside review, and
  a statement-level reason exists.
- **F3 comparison and verdict.** Sound, with one disagreement on the object
  item. The Claim's sentence "a later expository note sharpens the bound to
  $3$" is literature, part of the reading and not covered.
- **F3 limitation** (whether the record's graphs are finite and
  triangle-free). Sound. That is the proof's content, and it is the only route
  besides Rödl's theorem by which sentence 2 could be supported.
- **F4-a (sentences about the proof and the literature).** Sound. "Every
  witness in the proof is a finite graph", "The proof also covers $r=0$" and
  "The case $k=4$ with $r\ge2$ is new" are part of the reading but not claims
  about the target. They are not covered, and the F4 verdict does not depend on
  them.
- **F5 page checks.** Each is sound. "The file's last change" cannot be checked
  within the read set; it is a citation detail, not part of what the statement
  means, and it is not covered.
- **F5 limitations** (proof-file statistics, the outside record, commit
  history). Sound and not covered. "Conjectures.io's record prints the target
  with the answer `True`" is consistent with the task generator's record of
  the type, which begins `True ↔`.
- **The report's assignment-defect disclosures.** Each is ruled on under
  "Assignment defects": all sound, none leaves a verdict unsupported.

## Disagreements with the report

1. **F1-c and the F1 verdict.** The report records F1-c as a finding and as a
   hit on two checklist items, then gives refutation-failed with F1-c only as a
   limitation. The grader holds that the interval sentence does not follow as
   written. It accepts refutation-failed for F1 only on the correction under
   "Grade", which puts the upper limit into the definition of $\theta$.
2. **F3, the object item.** The report marks "Model and convention changes:
   fail on the object" because the lemma's graph is on any type and sentence 2
   says finite. In F2 and F4 it treats the same difference, bridged by de
   Bruijn–Erdős, as a pass. The lemma implies its own finite form by that
   theorem, so this difference alone is no failure. The F3 refutation rests on
   the subgraph class alone. The verdict is unchanged.
3. **F3, model-class transport.** That named pattern concerns classifying
   axiom-system and certificate-class extensions. The girth-five against
   four-cycle-free gap belongs under "Quantifiers and scope" and "Consequences
   and composition", where the report also records it. No effect.
4. **D5, "only line numbers move".** At Mathlib `0df444a…` the binders of
   `Copy`, `IsContained` and `Free` carry other names. The definitions are the
   same. No effect.
5. **D5, the postpone library.** The report leaves open which option governs
   the F2 to F4 task tree. It is settled: the task records show `True ↔` and no
   answer annotation.
6. **F5, Strongest attack.** "Natural subtraction could make $b^{n-1}-1$ zero
   ... but only for $b=0$" is imprecise. $b=1$ also gives $0$, exactly and
   without truncation, and so does $n=1$, which `1 < n` excludes. The
   divisibility at $b=1$ is true in ordinary arithmetic too, so the attack's
   conclusion stands.

## Grade

- **F1: pass.** Verdict accepted: **refutation-failed**, on this condition.
  In `wiki/problems/extremal_graph_theory/E0579/_index.md`, Formulation
  paragraph, replace the sentence

  ```
  The two forms are
  the same statement (an elementary check made here: erdosproblems.com's claim
  says that for every $\delta$ some $c$ makes
  $\mathrm{RT}(n;K_{2,2,2};cn)<\delta n^2$ for large $n$, and
  $\theta(K_{2,2,2})=0$, with
  $\theta(H)=\lim_{\epsilon\to0}\lim_{n\to\infty}\mathrm{RT}(n,H,\epsilon n)/n^2$,
  says the same with $\epsilon$ for $c$).
  ```

  with

  ```
  The two forms are
  the same statement (an elementary check made here: erdosproblems.com's claim
  says that for every $\delta$ some $c$ makes
  $\mathrm{RT}(n;K_{2,2,2};cn)<\delta n^2$ for large $n$, and
  $\theta(K_{2,2,2})=0$, with
  $\theta(H)=\lim_{\epsilon\to0}\limsup_{n\to\infty}\mathrm{RT}(n,H,\epsilon n)/n^2$,
  says the same with $\epsilon$ for $c$).
  ```

  The only change is `\lim_{n\to\infty}` to `\limsup_{n\to\infty}`. With it,
  the Formulation's equivalence and the claim page's sentence "the
  Ramsey--Turán density $\theta(K_{2,2,2})$ lies in $[3/2048,1/8]$" both follow
  from their stated premises, and the claim page needs no change. The
  correction lies outside any `statement:` field. Made exactly as given, and
  disclosed on the owning page as the place where the current text differs
  from the reviewed text, it leaves this acceptance in force. Until it is made,
  this grade accepts no verdict for F1.

- **F2: pass.** Verdict accepted: **refutation-failed**.
- **F3: pass.** Verdict accepted: **refuted-as-stated**. The difference lies
  between the type of `counterexample_family` and the Claim section's second
  sentence. The type constrains the subgraphs of girth at least $5$ of a graph
  on some type. The sentence constrains every four-cycle-free subgraph of a
  finite graph. The lemma's type does say what the Acceptance sentence says,
  and a proof of it does answer the Statement no at $r=5$, $k=7$ and at every
  $r\ge5$, $k\ge7$.
- **F4: pass.** Verdict accepted: **refutation-failed**.
- **F5: pass.** Verdict accepted: **refutation-failed**.

## Accepted judgment

- **F1.** Once the correction above is made, the grade accepts the following.
  The Problem 579 task's target says exactly that the Statement is false, as
  the Formulation reads it. The problem page quotes the declaration the target
  negates. The reading's consequence sentences follow from their stated
  premises. The grade does not cover the density $3/2048$, the construction,
  or what the cited papers say.
- **F2.** The Problem 108 task's target says exactly that the answer to the
  Statement is no, with no junk value or convention doing the work. It does
  not cover the family the page describes. It does not say that the target is
  proved.
- **F3.** The lemma's type says what the Acceptance sentence says, and a proof
  of it would answer the Statement no at $r=5$, $k=7$ and at every $r\ge5$,
  $k\ge7$. It does not say what the Claim section's second sentence says. That
  sentence's four-cycle-free form needs either the construction's
  triangle-freeness, which was not reviewed, or Rödl's theorem, which no
  reviewed Lean statement supplies. The page should not present that form as
  what the Lean record states.
- **F4.** The Problem 944 task's target says that for every $k\ge4$ and
  $r\ge1$ there is a finite graph with chromatic number $k$, every vertex
  critical and no critical edge set of at most $r$ edges. That is the question
  answered yes, and the page's quotation and finiteness argument are right.
- **F5.** The Problem 1057 task's target says that $\log C(x)/\log x\to1$ for
  the Carmichael counting function, which is the question answered yes. The
  page describes the statement, the definition and the audit patch rightly.

This grade concerns statements only. It does not say that any theorem is
proved. It assesses no build, kernel check or axiom report, and it asserts no
tier.
