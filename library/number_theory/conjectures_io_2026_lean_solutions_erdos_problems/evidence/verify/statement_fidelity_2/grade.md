---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_2/grade
title: "Grade: statement-fidelity review of Problems 14, 354 and 10"
desc: |
  Pass for the report on each of the four claims. The verdict accepted is
  refutation-failed for the two Problem 14 targets and the Problem 10 target,
  and refuted-as-stated for the Problem 354 target at one sentence of the
  claim page's description, whose correction it gives. Five defects of the
  assignment are resolved.
created: 2026-11-29T06:30:50Z
updated: 2026-11-29T06:30:50Z
---

# Grade: statement-fidelity review of Problems 14, 354 and 10

***

## Subject and independence

**Grader.** An independent grader, working in a fresh context and given only
its grading task. The grader did not write the report, the claim pages, the
problem pages, the extraction, the records' Lean files or the
formal-conjectures statements, did not prepare the assignment, and had not
seen the context in which any of them was written. It is distinct from the
reviewer and from the pages' authors. Model: Claude Opus 5.5. The report
discloses the same model for the reviewer; the two ran in separate, isolated
contexts, which is what the rules require.

**Date of examination.** 2026-11-29 (UTC).

**What was graded.**

- The report:
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_2/review.md`
- The assignment it answers:
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_2/assignment.md`
- The frozen extraction it read, the seven files `index.txt` and
  `01_e0014_claim.txt` to `06_e0010_problem.txt` of
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_2/extraction/`

**The reviewed subject.** These six pages as they stood at the freeze time
2026-11-29T05:35:28Z:

- `wiki/problems/additive_bases/E0014/claims/2026_09_14_jenw1n.md` (claim page
  of F1 and F2)
- `wiki/problems/additive_bases/E0014/_index.md` (Problem 14)
- `wiki/problems/additive_bases/E0354/claims/2026_09_11_jenw1n.md` (claim page
  of F3)
- `wiki/problems/additive_bases/E0354/_index.md` (Problem 354)
- `wiki/problems/additive_bases/E0010/claims/2026_08_06_5gegry_uluscv.md`
  (claim page of F4)
- `wiki/problems/additive_bases/E0010/_index.md` (Problem 10)

**External revisions**, as the assignment names them:

- formal-conjectures (<https://github.com/google-deepmind/formal-conjectures>)
  at `7d1a8c9912747679d0093f6d1216420c33ee5ffa` (toolchain
  `leanprover/lean4:v4.33.1`, Mathlib
  `0df444a360eaa60ab8c11dca51a86af692955474`, Batteries
  `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d`) and at
  `f7349f32ba6df6e7b7baf77467a3c6c7777a634d` (toolchain
  `leanprover/lean4:v4.27.0`, Mathlib
  `a3a10db0e9d66acbebf76c5e6a135066525ac900`, Batteries
  `b25b36a7caf8e237e7d1e6121543078a06777c8a`).
- The audit patch `tiers/tier-1/formal-conjectures-audit-fixes.patch` of
  <https://github.com/conjectures-io/conjectures-tasks> at
  `7af5c26410631a213de97a3d327a5fac8ad9ca14` and at
  `2cd3426e862148153a0430f34f96008f3a3c1928`.
- The task folders of conjectures-tasks
  `pool/tier-1/erdos-14-parts-i-formalized`,
  `pool/tier-1/erdos-14-parts-ii-counterexample` and
  `pool/tier-1/erdos-354-parts-i-formalized` at
  `275ef4824c41d41f97ac4e9fff95ca471de9341d`, and
  `pool/tier-2/erdos-10-variants-grechuk-formalized` at
  `d3801a0b5555de45169a3e7118cdf6af04aa4ed5`.
- `lean/TaskSupport.lean` of
  <https://github.com/conjectures-io/conjectures-validator> at
  `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- The replay environment: `leanprover/lean4:v4.34.1` (Lean core at tag
  `v4.34.1`), Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`, Batteries
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`, the option
  `weak.google.answer = "always_true"`, and formal-conjectures at
  `7d1a8c9912747679d0093f6d1216420c33ee5ffa` with the audit patch of
  `7af5c26410631a213de97a3d327a5fac8ad9ca14` and the corpus's port diff
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_8432eac9.diff`.

**What the grader read.** The grading task; the report, the assignment and
the seven extraction files; `docs/verification.md` in full,
`docs/lean_authoring.md` section "Statement fidelity and validation" and
`docs/anatomy.md` section "Tiers", at the commit of the freeze time; the six
full pages at that commit, for the extraction check only; the port diff, by
its path. From formal-conjectures at both commits: the three problem files,
`lean-toolchain`, `lake-manifest.json`, `lakefile.toml`,
`FormalConjecturesUtil/Answer.lean`, `FormalConjecturesUtil/Answer/Syntax.lean`,
`FormalConjecturesForMathlib/Analysis/Asymptotics/Basic.lean`,
`FormalConjecturesForMathlib/Combinatorics/Basic.lean`,
`FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean`, and the
root files `FormalConjecturesUtil.lean` and `FormalConjecturesForMathlib.lean`
(their import lists, to resolve the report's first assignment defect). Both
audit patches; the four `Challenge.lean` and four `manifest.json` files;
`lean/TaskSupport.lean`. Mathlib at `d13f23b7…`:
`Mathlib/Analysis/Asymptotics/Defs.lean`,
`Mathlib/CategoryTheory/Category/Basic.lean`, `Mathlib/Data/Set/Card.lean`,
`Mathlib/Algebra/Group/Even.lean`, `Mathlib/NumberTheory/Real/Irrational.lean`,
`Mathlib/Data/Finite/Defs.lean`, `Mathlib/Basic/Finite/Defs.lean` and
`Mathlib/Order/SetNotation.lean` (the last unused); and at both `d13f23b7…`
and `a3a10db0…`, `Mathlib/Data/Nat/Prime/Defs.lean`,
`Mathlib/Algebra/Group/Even.lean`, `Mathlib/Data/Finite/Defs.lean` and
`Mathlib/Data/Multiset/Defs.lean`. Batteries
`Batteries/Util/ExtendedBinder.lean` at `f2effa3d…`. Lean core
`src/Init/Core.lean` and `src/Init/BinderPredicates.lean` at `v4.34.1`. All
outside files were fetched without credentials. The grader read none of the
reviewer's scratch files, no other corpus page, record or history, and nothing
from Conjectures.io, erdosproblems.com or the literature, and made no web
search.

**The grader's own exposures.**

1. Reading the six full pages for the extraction check exposed the grader to
   their cut text: page metadata (authors, status and claim values, links,
   dates), the claim pages' Submission note, record, Acceptance,
   certification, Claimant, Argument, Depends-on and Replay-record
   paragraphs, and the problem pages' Status, Source, References,
   Formalization, Current assessment, Known results and later sections. That
   text names people, the bounty site's and the corpus's acceptance and review
   status, sibling claims on Problem 354 and their review status, and
   formal-conjectures pull requests and issues. None of it is used in the
   grader's own finding below. The two places where this grade states what
   cut text holds (the extraction check, and the resolution of assignment
   defects 3 and 4) say so where they do it.
2. The tool environment loaded two agent-instruction files into the grader's
   context without the grader opening them: an organization-wide one and the
   corpus repository's root one. The second is the file the report's exposure
   describes. Neither holds text about Problems 14, 354 or 10, these claims or
   their records.
3. To size the graded files, the grader listed the two folders that hold the
   extraction and the report. The listings showed only the seven extraction
   files and the report itself.

## The assignment

**The seven items** of `docs/verification.md` "Independence and the
assignment":

1. *Refutation charge*: present (section 1). It charges the reviewer to show
   a difference in objects, quantifiers, hypotheses, conventions, constants,
   exceptional cases or conclusion, a wrongly described definition, a
   consequence sentence that does not follow, or a junk or degenerate value,
   and it extends the charge to the problem pages' kept sentences about the
   formal statement.
2. *Claim statements, conventions and consumed rows*: present (section 2).
   Each of the four claims is defined by its Lean statement, its reading, its
   question and its stated answer. The conventions are those of the
   extraction plus Lean and the pinned libraries. "Consumed ledger rows: none"
   is correct: the extraction names no L-claim. The F1 and F2 reading does
   cite an external literature result (Erdős and Freud's Proposition 2),
   which is not a ledger row; see assignment defect 4.
3. *Exact subject*: present (sections 3.1 and 3.2): six paths, the freeze
   time, a frozen extraction under `evidence/assets/` named by path, built by
   a preparer, and the external revisions.
4. *Complete checklist and contract*: present. Sections 4.1 to 4.5 were
   compared mechanically with the rule pages at the commit of the freeze time.
   Each is byte-identical to its source: 4.1 to "Report contract — void if any
   part is missing", 4.2 to "Audit checklist — the canonical failure modes",
   4.3 to "Whole-claim report", 4.4 to the Erdos "Audit checklist", and 4.5 to
   the first paragraph of `docs/lean_authoring.md` "Statement fidelity and
   validation". The three quotations in 4.6 are verbatim.
5. *Durable home*: present (section 5), with instructions to keep reasoning,
   code and inputs with the report.
6. *Dependency standing*: present (section 6); none to check.
7. *Batch leg and second cycle*: present (section 7). No computation is relied
   on, so no reproduction leg is required. The assignment supplies no earlier
   review's attacks and asks for no disjointness. Whether an earlier review of
   these four targets exists is outside the grader's read set; this grade
   relies on none.

**Exclusions.** The assignment supplies no author's plans, motivation,
argument for the claims, or sibling verdicts. Its account of the replay is
operational and is needed to state the explicit assumptions. Its sentences that
direct attacks ("that both answers follow from the uniform bound as the page
states it, that neither answer implies the other") name surfaces to attack and
assert nothing about them.

**Neutrality and facts.** The descriptions of the subject are neutral. The
assignment's factual statements about the subject were checked against the
pinned sources: the shape of `Challenge.lean`, the namespace `Bounty`, the
elaborator `fcTypeOfName%` in `lean/TaskSupport.lean`, the negation for F2,
the declaration files, the toolchain and dependency pins of both
formal-conjectures commits, the location of the answer marker, the existence
of two distinct task trees (the manifests' `repository_commit` fields differ
between F1 to F3 and F4), and the task folder paths. All are correct. Two
statements are not fully right:

- Section 3.2 says the definitions the statements reach are under
  `FormalConjecturesForMathlib/` and `FormalConjecturesUtil/`. They also lie in
  the problem files themselves (`nonUniqueSumCount`, `FloorMultiples`,
  `sumPrimeAndTwoPows` and others) and in Mathlib, which the assignment states
  elsewhere, and the import chain runs through two root files outside both
  folders (assignment defect 1).
- Section 3.2 states as fact that the trees the tasks name by unresolvable ids
  are formal-conjectures commits with the audit patch applied. No public
  source in the read set can confirm this; it should have been an explicit
  assumption (assignment defect 5).

## The extraction

Each extraction file was aligned with its page at the commit of the freeze
time: the text between markers was located, in order, as an exact substring
of the page, and the text between consecutive located spans was taken as the
removed text. For all six files every kept span is the page's text unchanged
and in order, and every removed span sits at a marker. The only additions are
the marker lines and, where a cut begins or ends inside a line, the line break
before or after the marker, as `index.txt` says.

**What the cuts removed.** In each file: the frontmatter fields other than
`title` and `desc` (page name, authors, status, claim value, scope, evidence,
dates and links), and the closing sentence of each `desc` that reports
certification, acceptance or standing. In the claim page of F1 and F2: the
closing words of the Claim's last sentence (that the kernel replayed the
uniform-bound lemma with the target), the Submission note, the records,
Acceptance and Formalization paragraphs, and the Depends-on and Replay-record
paragraphs. In the claim page of F3: the Claim's account of the proof and its
pointers to a result page and a source card, and the Claimant, Acceptance,
certification, Depends-on and Replay-record paragraphs. In the claim page of
F4: the title's words "certified at Conjectures.io", and the Argument,
Claimant, Acceptance, certification, Depends-on and Replay-record paragraphs.
In each problem page: the navigation links, and the Status, Source,
References and Formalization paragraphs and every later section. In the
Problem 14 Formulation: a phrase naming the accepted proofs and the bounty
site's review note as readers of the statement.

**Cut text the review needed.** The cuts follow item 3 of "Independence and
the assignment". Two of them removed the referent of a kept sentence:

- The F4 Claim says the partial no is what "the claim value records". The
  claim value is a frontmatter field, which the metadata cut removed. The
  reviewer could not check the sentence and said so (assignment defect 3).
- The Problem 14 Formulation ends "(p. 204; see the References)". The
  References paragraph, which gives the bibliographic identity of [ErFr91],
  was cut. Its content is bibliographic and the paper itself was excluded, so
  the loss changes nothing the reviewer could check (assignment defect 4).

No other cut text carries a claim about what the Lean statements say or about
the question that the review needed. The cut Status and Formalization
paragraphs of the problem pages restate the formal statements, but they are
not part of any claim's reading or question as section 2 defines them.

**Kept text a reviewer should not have had.** None. The kept text holds no
acceptance, certification, standing or review-report sentence. Three kept
items touch the edge of the cut. The F1 and F2 Reading's "The problem's claim
is `answered`" names a metadata value, but it is the claim page's own
statement of what it claims and carries no standing. The words "replayed" and
"the replay" are covered by the assignment's assumption A2. The claimant
handles in the descriptions carry no verification content. The grader
records the exposure the full pages gave it above and uses none of it below.

## Assignment defects

1. **Root import files** (disclosed by the report). The problem files import
   `FormalConjecturesUtil`, whose root file `FormalConjecturesUtil.lean`
   (lines 18 to 20) imports `Mathlib`, `FormalConjecturesForMathlib` and
   `FormalConjecturesUtil.Answer`; the root file
   `FormalConjecturesForMathlib.lean` imports the asymptotics, combinatorics
   and additive-completeness modules (lines 32, 48 and 141 at `7d1a8c99…`).
   Neither root file is under the folders section 3.3 item 3 names. *Ruling:*
   a defect. The read set needed these files to trace where `≫`,
   `allUniqueSums` and `IsAddCompleteNatSeq'` come from, and to see that all
   of Mathlib is in scope. The reviewer's handling was sound: it read them for
   their import lists only and disclosed it. They are public source of the
   pinned repository and hold no text about the subject. No verdict is left
   unsupported.
2. **No consumed corpus claim** (stated by the report). *Ruling:* not a
   defect; confirmed. The extraction names no L-claim.
3. **The referent of "which the claim value records" was cut** (not disclosed
   as a defect; the report lists it as a limitation of F4). *Ruling:* a
   defect of the extraction: a kept sentence of F4's reading points at a field
   the cut removed. The reviewer's handling, recording the sentence as
   unchecked, was sound. The sentence states a fact about the page's
   metadata, not about what the Lean statement says or about the question. The
   mathematical content it attaches to, "the answer no for every $k\le3$", is
   checked in its own right. So no verdict is left unsupported. The grader saw
   the field's value during the extraction check and does not rely on it.
4. **The Erdős–Freud sentences rest on an excluded source** (not disclosed as
   a defect; the report lists it as a limitation of F1 and F2). The F1 and F2
   reading includes the Reading paragraph, which describes [ErFr91]
   Proposition 2 and the Remark after it, and says that the uniform bound
   proves the Remark for $n\ge2\cdot10^{24}$ and leaves open only the best
   constant. Section 3.4 excludes papers, and section 2 neither supplies the
   source nor puts these sentences outside the claim. *Ruling:* a defect. The
   assignment should have said whether these sentences are inside the claim
   and, if so, how they were to be checked. The reviewer's handling was sound
   under "Premises and source boundaries": it recorded the reading depth as
   unread and checked the sentences only against the problem page's own
   account, which quotes the Remark. No F1 or F2 verdict is left unsupported,
   because these sentences say nothing about what the Lean statements say or
   about the question; they rest on the internal lemma `uniform_sqrt_bound`
   and on the paper. The grader could not resolve them further: the paper is
   outside every allowed source. They stand outside this grade's acceptance.
5. **The unresolvable tree ids are stated as fact** (not disclosed). Section
   3.2 says the trees the tasks name `8432eac9…` and `379fc029…` are
   formal-conjectures at `7d1a8c99…` and `f7349f32…` with the audit patch
   applied. The manifests confirm only that the tasks name those ids.
   *Ruling:* a minor defect. The statement should have been an explicit
   assumption. It does not touch any verdict, because the assignment directs
   that each statement be judged in the replay environment, which it defines
   directly as the public commit with the patch and the port. Only the F4
   finding that the declaration is the same "in the task's tree" is
   conditional on it, and the report's F4 verdict does not depend on that
   finding.

## Contract, part by part

**The review as a whole.**

- *Subject block*: present and complete: role and independence facts, the
  disclosed model, the six paths and the freeze time, the extraction by path,
  the claim scope table, the conventions, the external revisions, the date of
  examination, and a statement that no computation was used.
- *Independence section*: present and complete: separation from authorship,
  allowed material, material actually read (including the reads beyond the
  letter of the read set, each disclosed), that the subject was read only
  through the frozen extraction, exclusions kept, and the exposure.
- *Batch form*: one Subject and independence part, and the mathematical parts
  given separately for each claim, as section 4 asks.
- *Shared ground* (S1 to S4): present. Each fact was checked against the
  sources and is correct; see the grader's own finding.
- *Identity and quotation rules*: the report names no corpus commit, tree or
  blob id and no per-file hash, identifies the reviewer by role, names its
  Lean licenses, and quotes from conjectures-tasks only the four target lines
  and from conjectures-validator only one header line.

**F1 to F4, each part.**

- *Restatement*: present for each claim. Each unfolds the target's type in
  the replay to ordinary mathematics with every quantifier (F1: every $A$,
  every real $\epsilon>0$, constant and threshold depending on both; F2: the
  negated existential; F3: both positivity hypotheses, the irrationality
  hypothesis, eventual over ℤ; F4: infinitude, the even naturals, at most
  three powers with exponent 0 and repeats), and restates the reading and the
  question.
- *Checklist*: present for each claim. All ten Erdos items carry an explicit
  verdict, with a reason for each inapplicable one. The shared table gives a
  verdict, per claim, on all seven canonical failure modes and all twelve
  named patterns, with reasons, and addresses the two neighbouring
  disciplines.
- *Weakest steps*: present for each claim, three each, rederived in the
  reviewer's own words with their composition. F1's derivation of the uniform
  bound from the finite obstruction and F2's two non-implication examples
  were rechecked and are right.
- *Strongest attack*: present for each claim. F1, F2 and F4 explain why their
  attacks failed; F3 exhibits a defect with an exact witness.
- *Premises*: present for each claim: no consumed corpus claim; the external
  interfaces with reading depth for each; the explicit assumptions A1 and A2
  of the assignment plus the reviewer's A3 and A4; batch order not needed.
- *Verdict and limitations*: present for each claim, in the rules' words
  written in full, with limitations.

**Gaps that do not void.** The F1 "Consequences and composition" item says
that each consequence sentence is checked under Weakest steps, but two
sentences of the F1 and F2 reading are not taken up there: "the two records
are one theorem read two ways" and "The problem's claim is `answered`: two
questions, one answer each, in opposite directions". The content of both is
covered by checks the report does make (both answers from one bound; F1
answered yes and F2 answered no), and the grader rules on both below. The
checklist verdicts are not silent, and no attack is missing on any sentence
that says what a Lean statement says. The report therefore meets the contract
for each claim.

## Independence and exposure ruling

**The reviewer's independence.** The report records a fresh, isolated
context, the assignment as the only input, no part in writing any of the
subject, and the model. Nothing in the report draws on material outside the
assignment's read set, apart from the disclosed reads ruled on below. The
grader rules the reviewer independent.

**Each disclosed exposure, by the content test.**

1. *The corpus repository's root agent-instructions file.* The grader received
   the same file and confirms that it holds repository-wide working rules and
   no text about Problems 14, 354 or 10, these claims or their records.
   Nothing in the report could only have come from it, and no attack's
   direction or the strength of the charge follows it. *Immaterial.*
2. *formal-conjectures category attributes and the patches' category
   changes*, seen in allowed files. These record the catalog's own view of
   whether problems are open or solved. The report draws no conclusion from
   them, and no finding's direction follows them. *Immaterial.*
3. *The first ten lines of `docs/lean_authoring.md` "Statement fidelity and
   data discipline"*, seen through an overlapping print range. The assignment
   notes that each allowed command prints the whole page and that the other
   sections hold no text about the subject. *Immaterial.*
4. *The two root import files*, ruled under assignment defect 1. They are
   allowed-repository source with import lists only. *Immaterial.*

No exposure is material. The review stands as an independent review.

## The grader's own finding

Lean quoted below from formal-conjectures, Mathlib, Batteries and Lean core
is under the Apache License 2.0. From conjectures-tasks and
conjectures-validator only target lines and one header line are quoted.

### Shared facts

**What `fcTypeOfName%` produces.** Each task's `Challenge.lean` imports the
problem module and `TaskSupport`, opens namespace `Bounty`, and states one
target (conjectures-tasks, line 6 of each file):

```lean
theorem target : fcTypeOfName% "Erdos14.erdos_14.parts.i" := by
theorem target : ¬ (fcTypeOfName% "Erdos14.erdos_14.parts.ii") := by
theorem target : fcTypeOfName% "Erdos354.erdos_354.parts.i" := by
theorem target : fcTypeOfName% "Erdos10.erdos_10.variants.grechuk" := by
```

In conjectures-validator `lean/TaskSupport.lean`, the elaborator with header
line

```lean
unsafe def elaborateTypeOfName : TermElab := fun stx _expectedType => do
```

(line 57) matches the syntax `fcTypeOfName% "<name>"` and returns the result
of `constantType` (lines 8 to 10), which looks the name up with
`getConstInfo` and returns its stored type unchanged. It never calls
`replaceAnswer`, which belongs to the other two syntaxes of the file. So each
target's type is the declaration's stored type, negated for F2. The
manifests agree: F1 and F3 are `formalized` tasks, F2 a `counterexample`
task, all `DIRECT_PROP` with an empty answer policy.

**What the answer marker becomes.** formal-conjectures
`FormalConjecturesUtil/Answer.lean` registers the option `google.answer` with
default `alwaysTrue` (lines 66 to 67). Its elaborator `answerElab` (from line
113), in that setting (lines 136 to 139), is:

```lean
    | .alwaysTrue =>
      -- If the answer is a `sorry` of type `Prop` then default to `True` in this setting
      if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
        return .const `True []
```

`↔` is `infix:20 " ↔ " => Iff` (Lean core `src/Init/Core.lean` line 197 at
`v4.34.1`), so `answer(sorry)` is elaborated as the first argument of `Iff`
with expected type `Prop` and becomes the bare constant `True`, with no
annotation. The replay's option value equals the default. The task tree's
`lakefile.toml` (lines 64 to 77 at `7d1a8c99…`) declares a second library,
`FormalConjecturesAnswerPostpone`, over the same modules with
`weak.google.answer = "postpone"`; the port diff deletes it. So in the replay
the declarations of F1 to F3 have types `True ↔ P`.

**The audit patch and the port.** Both audit patches change only problem
files 1095, 1101, 137, 357, 913, 329 and 891 (at `2cd3426e…` also 477 and
539) and `FormalConjectures/Subsets/FC100OpenSet1.lean`. None of these is in
the import closure of the three problem files, which import only
`FormalConjecturesUtil`. Neither patch touches `lean-toolchain` or
`lake-manifest.json`. The port diff changes nine
`FormalConjecturesForMathlib/` files and one linter, by proof repairs, import
changes and removals of lemmas and of `maxPrimeFac` (now taken from Mathlib);
it adds or removes no notation, instance or definition that the four
statements reach. It rewrites `lean-toolchain` to `v4.34.1` and the manifest to
Mathlib `d13f23b7…`, Batteries `f2effa3d…` and new revisions of seven tooling
packages.

**Definitions reached**, at `7d1a8c99…`:

```lean
def allUniqueSums (A : Set α) : Set α :=
  { n | ∃ p : α × α, p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 + p.2 = n ∧
      ∀ a₁ ∈ A, ∀ a₂ ∈ A, a₁ + a₂ = n → (a₁ = p.1 ∧ a₂ = p.2) ∨ (a₁ = p.2 ∧ a₂ = p.1) }
```

(`FormalConjecturesForMathlib/Combinatorics/Basic.lean` lines 49 to 51)

```lean
notation f " ≫ " g => Asymptotics.IsBigO Filter.atTop (g : ℕ → ℝ) (f : ℕ → ℝ)
```

(`FormalConjecturesForMathlib/Analysis/Asymptotics/Basic.lean` line 24)

```lean
def subseqSums' (A : ℕ → M) : Set M :=
  {n | ∃ B : Finset ℕ, n = ∑ i ∈ B, A i}
def IsAddCompleteNatSeq' (A : ℕ → M) : Prop :=
  ∀ᶠ k in Filter.atTop, k ∈ subseqSums' A
```

(`FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean` lines 38
to 39 and 96 to 97). These three files differ between the two
formal-conjectures commits only in a proof line and an `open` line, which
change no definition. In Mathlib at `d13f23b7…`, `IsBigOWith`, `IsBigO` and
`IsLittleO` are `irreducible_def`s with bodies `∀ᶠ x in l, ‖f x‖ ≤ c * ‖g x‖`,
`∃ c : ℝ, IsBigOWith c l f g` and `∀ ⦃c : ℝ⦄, 0 < c → IsBigOWith c l f g`
(`Mathlib/Analysis/Asymptotics/Defs.lean` lines 73 to 74, 85 to 86 and 169 to
170); `Set.ncard s := ENat.toNat s.encard` (`Mathlib/Data/Set/Card.lean` line
613); `Irrational x := x ∉ Set.range ((↑) : ℚ → ℝ)`; `Even` is the additive
form of `IsSquare a := ∃ r, a = r * r`; and `Set.Infinite` is
`Mathlib/Basic/Finite/Defs.lean` line 205, the old path being a deprecated
module stub. Mathlib's category-theory `≫` is
`scoped infixr:80 " ≫ " => CategoryStruct.comp`
(`Mathlib/CategoryTheory/Category/Basic.lean` line 139). Batteries
`Batteries/Util/ExtendedBinder.lean` lines 48 to 49 and 55 expand
`∀ᵉ (x p) (y q), b` to `∀ x p, ∀ y q, b`, and Lean core
`src/Init/BinderPredicates.lean` turns `∀ x > y, p` into
`∀ x, x > y → p`.

### F1

The declaration (`FormalConjectures/ErdosProblems/14.lean` lines 36 to 40 and
51 to 52, which open `Asymptotics` and `Filter` at line 28):

```lean
noncomputable def nonUniqueSumCount (A : Set ℕ) (N : ℕ) : ℝ :=
  ((Set.Icc 1 N) \ (allUniqueSums A)).ncard

noncomputable def almostSquareRoot (ε : ℝ) (N : ℕ) : ℝ :=
  N ^ (1/2 - ε)

theorem erdos_14.parts.i :
    answer(sorry) ↔ ∀ A, ∀ ε > 0, nonUniqueSumCount A ≫ almostSquareRoot ε := by sorry
```

In the replay the target is `True ↔ Q`, with Q: for every $A\subseteq
\{0,1,2,\ldots\}$ and every real $\epsilon>0$ there are $c$ and $N_0$ with
$N^{1/2-\epsilon}\le c\,E_A(N)$ for $N\ge N_0$, where $E_A(N)$ counts the
$n\in\{1,\ldots,N\}$ without exactly one unordered representation
$n=a_1+a_2$, $a_1,a_2\in A$, $a_1=a_2$ allowed. The exponent is real because
$\epsilon$ is. This is the reading of the claim page and the first question as
the Formulation reads it, answered yes; the larger range of $A$ only
strengthens a universal statement.

*The grader's own attack: a competing `≫`.* The file imports all of Mathlib
and opens `Asymptotics` and `Filter`, so any other `≫` notation active there
would compete with formal-conjectures' notation. If two notations share a
token, Lean elaborates each alternative and accepts the term only if exactly
one succeeds. The formal-conjectures alternative elaborates here, so any other
alternative that also elaborated would make the declaration ambiguous and
fail to compile; and the category-theory `≫` is scoped and not opened, and
could not take functions `ℕ → ℝ` as morphisms. Given that the declaration
compiled in the replay (assumption A1), its stored type uses the
formal-conjectures meaning: `≫` is `IsBigO atTop` with the right-hand function
inside the big-O, in the direction the first question asks. The attack fails.

A second attack of the grader's own, on degenerate sets: for $A$ empty or
finite, $E_A(N)=N-O(1)$, and both the Lean statement and the question hold
for it without any junk value; `Set.ncard` is applied only to subsets of
$\{1,\ldots,N\}$, which are finite. No difference.

The grader agrees: **refutation-failed**.

### F2

The declaration (`14.lean` lines 42 to 43 and 58 to 60):

```lean
noncomputable def squareRoot (N : ℕ) : ℝ :=
  Real.sqrt N

theorem erdos_14.parts.ii :
    answer(sorry) ↔ ∃ (A : Set ℕ), IsLittleO atTop (nonUniqueSumCount A) squareRoot := by
  sorry
```

The target is `¬ (True ↔ R)`, equivalent to `¬ R`: no
$A\subseteq\{0,1,2,\ldots\}$ has $E_A(N)=o(N^{1/2})$. `IsLittleO l f g` puts
$f=E_A$ inside the little-o of $g=\sqrt N$, as the question's
$|\{1,\ldots,N\}\setminus B|=o(N^{1/2})$ asks. This is the reading and the
second question answered no; the larger range of $A$ strengthens the
negated existential.

*The grader's own attack: the answer setting of the task's own tree.* If the
module were built under `postpone`, the marker would be an annotated postponed
`sorry`, and `¬ (sorry ↔ R)` would not express the answer no. In the task's
own tree, two libraries glob the same modules with different answer settings,
and which applies there is not settled by reading. In the replay, which the
claim concerns, the postponing library is deleted and the default is
`alwaysTrue`, so the marker is `True`. The attack fails for the claim. The
question of the task's own tree is outside the claim, as the report also says.

The grader agrees: **refutation-failed**.

### F3

The declaration (`FormalConjectures/ErdosProblems/354.lean` lines 27, 30 to
34 and 40 to 41; the same at both commits):

```lean
noncomputable def FloorMultiples (a γ : ℝ) (n : ℕ) : ℤ := ⌊γ ^ n * a⌋

noncomputable def FloorMultiples.interleave (a b γ : ℝ) (n : ℕ) : ℤ :=
  if n % 2 = 0 then
    FloorMultiples a γ (n / 2)
  else
    FloorMultiples b γ (n / 2)

theorem erdos_354.parts.i : answer(sorry) ↔ ∀ᵉ (α > 0) (β > 0), Irrational (α / β) →
    IsAddCompleteNatSeq' (FloorMultiples.interleave α β 2) := by
```

The target is `True ↔ C`, with C: for all reals $\alpha>0$, $\beta>0$ with
$\alpha/\beta$ irrational, every sufficiently large integer is a sum over a
finite index set of the sequence $x_{2s}=\lfloor2^s\alpha\rfloor$,
$x_{2t+1}=\lfloor2^t\beta\rfloor$. The power `γ ^ n` is the monoid power of
the real 2 by a natural exponent, so $x_{2s}$ is exactly
$\lfloor2^s\alpha\rfloor$. The page's quoted Lean expands to the same term.
The Claim section, the account of the definitions and the Covers paragraph
say what this says, and it is the first question in its "That is" reading,
answered yes, and only that question.

The description says the proof "shows that the doubling floors of two reals
with irrational ratio form a complete sequence". The grader rechecked the
report's witness: $\alpha=-1$, $\beta=-\sqrt2$ have irrational ratio
$1/\sqrt2$; every term $\lfloor-2^s\rfloor=-2^s$ and
$\lfloor-2^t\sqrt2\rfloor$ is negative, so every finite sum is at most 0 and
no positive integer is a sum. The description's proposition is false and the
Lean statement, which assumes $\alpha,\beta>0$, does not say it.

*The grader's own attack: can context supply the hypothesis?* The description
ends "answering the first question", whose Statement takes
$\alpha,\beta\in\mathbb R_{>0}$. But the sentence asserts that the proof shows
the unrestricted proposition and, separately, that this answers the question;
nothing on the page declares that "reals" means positive reals. The test the
grader applies is whether a sentence of the reading asserts more than the Lean
statement warrants. This one does. The attack on the report's finding fails;
the finding stands.

A second attack of the grader's own, on the threshold: the eventual filter is
over ℤ, the question's over ℕ. An integer threshold $K$ and the natural
threshold $\max(K,0)$ give the same condition, and both sides only ask for
some threshold. No difference.

The grader agrees: **refuted-as-stated**, the difference lying in the
description alone.

### F4

The declaration (`FormalConjectures/ErdosProblems/10.lean` lines 31 to 33 and
92 to 93; the file is byte-identical at both commits):

```lean
abbrev sumPrimeAndTwoPows (k : ℕ) : Set ℕ :=
  { p + (pows.map (2 ^ ·)).sum | (p : ℕ) (pows : Multiset ℕ) (_ : p.Prime)
    (_ : pows.card ≤ k)}

theorem erdos_10.variants.grechuk :
    Set.Infinite <| {n : ℕ | Even n} \ sumPrimeAndTwoPows 3 := by
```

The target has no answer marker. It says that infinitely many even natural
numbers are not $p+2^{e_1}+\cdots+2^{e_j}$ with $p$ prime, $j\le3$, exponents
$e_i\ge0$ and repeats allowed. This is the Claim's $S_3$ statement, and the
quoted `({n | Even n} \ Erdos10.sumPrimeAndTwoPows 3).Infinite` is the same
term. The bearing is right: for $k\le3$, $S_k\subseteq S_3$; an infinite set
of naturals is unbounded; so for each $k\le3$ arbitrarily large integers lie
outside $S_k$, and no $k\le3$ answers the question yes. Nothing is said for
$k\ge4$. Since formal-conjectures' convention is the widest natural one, an
exception in Lean is an exception under any narrower reading, as Covers says.
`10.lean` is byte-identical at both commits, and neither patch nor the port
touches it. The grader compared `Nat.Prime`, `IsSquare` (hence `Even`),
`Set.Infinite` and `Multiset.card` at Mathlib `a3a10db0…` and `d13f23b7…` and
found the same definitions; `Multiset.map` and `Multiset.sum` it takes from
the report's comparison. So the declaration is the same in both trees,
conditional on assignment defect 5 for the task's own tree.

*The grader's own attack: a wider notion of "prime".* If the question's
"prime" admitted negative primes $-p$, a Lean exception could become
representable, and the Lean statement would then not bear on the question as
the page says. No natural reading of "the sum of a prime and at most $k$
powers of 2" admits negative primes, and the page's Claim defines $S_k$ over
natural numbers with a prime summand. The attack fails.

*On "even integers"* in the description and Covers: read over all of ℤ, the
description says less than the Lean statement, since negative even integers
are trivially outside $S_3$; read over the positive integers, as the
problem's own Statement uses "integer", it says exactly what the Lean
statement says. On neither reading does the sentence assert more than the
Lean statement warrants. This is the reason it differs from F3's description,
which asserts more.

The grader agrees: **refutation-failed**.

## Rulings on the report's findings and limits

**Findings.**

1. *F3, refuted-as-stated (the description drops $\alpha,\beta>0$).* Upheld.
   The witness is exact and the rest of F3 is faithful.
2. *F4 wording ("even integers").* Upheld as a wording finding that is not a
   difference. The grader's basis is the entailment test stated under F4,
   rather than the report's appeal to the page's convention; the outcome is
   the same. The repair the report suggests is optional.
3. *F1 and F2 wording.* Its first part ("Neither answer implies the other" is
   true only as a statement about the forms of the two answers) is
   overruled as a call for change: in ordinary mathematical usage the sentence
   means that neither statement can be deduced from the other alone, which
   the report's own two examples prove; it needs no rewording. Its second
   part (the best-constant sentence belongs to the Erdős–Freud finite
   setting) is upheld as a reading of that sentence. That sentence rests on
   the internal lemma and on the unread paper, not on the targets, and this
   grade does not accept it as checked (assignment defect 4).
4. *Outside the four claims.* Upheld as facts and not judged here: at
   `f7349f32…` `erdos_354.parts.ii` passes the literal `2` where it should
   pass `γ`; `Erdos10.erdos_10` asks for every integer at least 2 (it equates
   `sumPrimeAndTwoPows k` with `Set.univ \ {0, 1}`); and the task trees'
   unported `lakefile.toml` has two libraries with different answer settings
   over the same modules.

**Limitations.**

- *The `True` instantiation and the binder expansion are established from
  source, not by elaboration* (F1 to F3). Accepted. The grader reached the
  same result from the same sources and adds the overloading argument for
  `≫`. A review that builds nothing cannot do more, and the assignment forbids
  building.
- *The Erdős–Freud sentences are checked only against the problem page*
  (F1, F2). Accepted; resolved under assignment defect 4.
- *The attribution of the F4 variant to the erdosproblems.com commentary, and
  the claim value, were not checkable* (F4). Accepted; the claim value is
  resolved under assignment defect 3. The attribution is a provenance
  sentence; see below.
- *Assumptions A1 to A4.* A1 and A2 are the assignment's. A3 restates the
  first limitation. A4, that the records' lemmas are taken as the page states
  them, is within the assignment's scoping of the lemmas.

**Sentences of the reading left outside a verdict.**

- *"the two records are one theorem read two ways"* (F1 and F2 Claim). Part
  of the reading. Its mathematical content, that both answers follow from one
  bound, is checked in the report's weakest steps; the rest describes the
  records' proofs, which the assignment puts outside the review. It is
  consistent with "Neither answer implies the other". Nothing follows for the
  claims; the page needs no change.
- *"The problem's claim is `answered`: two questions, one answer each, in
  opposite directions"* (F1 and F2 Reading). Part of the reading. Its content
  is F1's yes and F2's no, both accepted here. The meaning of the metadata
  word `answered` is a corpus convention outside statement fidelity. Nothing
  follows for the claims; the page needs no change.
- *The descriptions of the finite obstruction's proof and of the records'
  lemmas* (F1 and F2 Claim). Outside the review by the assignment's own
  scope. Not accepted by this grade.
- *The Erdős–Freud sentences* (F1 and F2 Reading). Part of the reading, but
  not statements about the Lean targets or the question. Not accepted by this
  grade (assignment defect 4).
- *"leaves the rational-ratio cases of Hegyvári's conjecture untouched"* (F3
  Covers). Part of the reading. What it says of the target, that no
  rational-ratio case is addressed, is true, since the target assumes an
  irrational ratio. Whether Hegyvári conjectured those cases is a literature
  fact outside the read set and not accepted here.
- *"the formal target the bounty site Conjectures.io published for the
  parenthetical remark of the erdosproblems.com commentary on Problem 10,
  credited there to Bogdan Grechuk"* (F4 Claim). Part of the reading as a
  provenance clause. That Conjectures.io's task targets this declaration is
  confirmed by the task folder. The attribution to erdosproblems.com is not
  checkable from allowed sources; the formal-conjectures docstring credits
  Grechuk and ends in a closing parenthesis, which is consistent with it. It
  carries no content about what the Lean statement says. Not accepted by this
  grade; nothing follows for the claim.
- *"which the claim value records"* (F4 Claim). Resolved under assignment
  defect 3; not accepted by this grade.

## Disagreements with the report

1. "Neither answer implies the other" needs no rewording (finding 3, first
   part).
2. The report bases the F3 and F4 distinction on whether a convention of the
   page supplies the missing condition. The grader bases it on whether the
   sentence asserts more than the Lean statement warrants. The outcomes agree.
3. The report's list of assignment defects omits three the grader finds:
   the cut referent of "the claim value" (defect 3), the excluded Erdős–Freud
   source (defect 4), and the tree identities stated as fact (defect 5). The
   report records the first two as limitations, which is their substance; the
   disagreement is in classification. The third it does not mention, and it
   treats the identities as fact in its F4 "Two trees" step.
4. The F1 "Consequences and composition" item says every consequence
   sentence is checked under Weakest steps; two sentences of the reading are
   not ("one theorem read two ways"; "The problem's claim is `answered`"). The
   grader rules on both above and finds no ground to void.

## Grade

| Claim | Report | Verdict accepted       |
| ----- | ------ | ---------------------- |
| F1    | pass   | **refutation-failed**  |
| F2    | pass   | **refutation-failed**  |
| F3    | pass   | **refuted-as-stated**  |
| F4    | pass   | **refutation-failed**  |

No pass depends on a correction to a page.

The F3 verdict calls for one correction, which the authorized integrator
makes. In `wiki/problems/additive_bases/E0354/claims/2026_09_11_jenw1n.md`,
in the `desc` field, the sentence

> A Lean 4 proof credited to the solver handle JenW1N shows that the doubling
> floors of two reals with irrational ratio form a complete sequence,
> answering the first question.

becomes

> A Lean 4 proof credited to the solver handle JenW1N shows that the doubling
> floors of two positive reals with irrational ratio form a complete sequence,
> answering the first question.

This grade's judgment on the rest of F3 does not depend on that correction:
the title, the Claim section, its quoted Lean and its account of the
definitions, and the Covers paragraph say what the Lean statement says. The
correction does not turn the verdict on the frozen page into
refutation-failed; a reading with the corrected description is a new text.

An optional correction, not required by any verdict: in
`wiki/problems/additive_bases/E0010/claims/2026_08_06_5gegry_uluscv.md`, in
the `desc` field, "infinitely many even integers" may become "infinitely many
even natural numbers".

This grade asserts no tier.

## Accepted judgment

For **F1**, the grade accepts that the target of the task on Problem 14's
first question, in the replay environment, is `True ↔ Q`, where Q says that
for every set $A$ of natural numbers (0 allowed) and every $\epsilon>0$, the
number of $n\le N$ without exactly one unordered representation as a sum of
two elements of $A$ is eventually at least a positive multiple of
$N^{1/2-\epsilon}$; that this is what the claim page says of the first target;
and that a proof of it answers the first question of the Statement, as the
Formulation reads it, yes.

For **F2**, the grade accepts that the target of the task on the second
question is the negation of `True ↔ R`, which says that no set $A$ of natural
numbers has that count $o(N^{1/2})$; that this is what the page says of the
second target; and that a proof of it answers the second question no.

For **F3**, the grade accepts that the claim, as frozen, fails at one
sentence: the description states the result for any two reals with irrational
ratio, which is false, while the Lean statement assumes both reals positive.
It also accepts that the rest of the page's reading is faithful: the target is
`True ↔` "for all positive reals $\alpha,\beta$ with irrational ratio, every
large integer is a sum of distinct-index terms of the interleaved sequence
$\lfloor2^s\alpha\rfloor$, $\lfloor2^t\beta\rfloor$", which is the first
question of Problem 354 answered yes, and only that question.

For **F4**, the grade accepts that the target says that infinitely many even
natural numbers are not a prime plus at most three powers of 2 (exponent 0 and
repeated powers allowed); that this is the result the Claim section states;
and that it bears on Problem 10's question as the page says: no $k\le3$
works, and nothing is decided for larger $k$.

What the grade does not cover. It concerns statements only. It does not say
that any theorem is proved, and it assesses no build, no kernel check and no
axiom report; it takes as given, as the assignment does, that each record
proves its target in the replay environment. It does not accept the claim
pages' descriptions of the records' internal lemmas or proofs, their sentences
about Erdős and Freud's paper, the attribution of the Problem 10 variant to
erdosproblems.com, the claim value of the Problem 10 claim page, or the
literature fact about Hegyvári's conjecture. It judges the task trees only as
far as the replay environment defines them. It covers the pages' text as it
stood at 2026-11-29T05:35:28Z.
