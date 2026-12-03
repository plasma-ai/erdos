---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_3/grade
title: "Grade: statement-fidelity review of Problems 196, 272, 18 and 859"
desc: |
  Pass for the report on each of the four claims, with the verdict
  refutation-failed accepted for each; for the Problem 859 target the
  acceptance is for the reading with one clause of the claim page's
  description corrected as given here. Three defects of the assignment are
  resolved.
created: 2026-11-29T06:48:12Z
updated: 2026-11-29T06:48:12Z
---

# Grade: statement-fidelity review of Problems 196, 272, 18 and 859

***

## Subject and independence

**Grader.** An independent grader in a fresh context, commissioned only through
its own grading task. The grader did not write the report, the claim pages, the
problem pages, the Lean files, the formal-conjectures statements or the frozen
extraction, and took no part in commissioning the review. The grader is a
Claude Opus 5.5 model instance, running in its own context, separate from the
reviewer's context and from the authors' working context. The reviewer is the
same model family; the two ran in separate fresh contexts, and the grader saw
nothing of the reviewer's work except the filed report.

**Date of examination.** 2026-11-29 (UTC).

**What was graded.**

- The report:
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_3/review.md`
- The assignment it answers:
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_3/assignment.md`
- The frozen extraction it read: `index.txt` and `01_e0196_claim.txt` to
  `08_e0859_problem.txt` in
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_3/extraction/`

**Reviewed subject.** The text of these eight pages as they stood at the corpus
commit of 2026-11-29T05:53:48Z:

- `wiki/problems/additive_combinatorics/E0196/claims/2026_09_09_kruer_kohlmeyer.md`
  (claim page of F1)
- `wiki/problems/additive_combinatorics/E0196/_index.md` (Problem 196)
- `wiki/problems/additive_combinatorics/E0272/claims/2026_09_09_jenw1n.md`
  (claim page of F2)
- `wiki/problems/additive_combinatorics/E0272/_index.md` (Problem 272)
- `wiki/problems/divisors/E0018/claims/2026_09_16_jenw1n.md` (claim page of F3)
- `wiki/problems/divisors/E0018/_index.md` (Problem 18)
- `wiki/problems/divisors/E0859/claims/2026_09_18_kruer_kohlmeyer.md` (claim
  page of F4)
- `wiki/problems/divisors/E0859/_index.md` (Problem 859)

**External revisions** (as the assignment names them):

- formal-conjectures, <https://github.com/google-deepmind/formal-conjectures>,
  commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa`, and commit
  `6fbb54f24ccc2e64dcfaffc28c58950e377110d2` for
  `FormalConjectures/ErdosProblems/859.lean` and the density file.
- The audit patch `tiers/tier-1/formal-conjectures-audit-fixes.patch` of
  <https://github.com/conjectures-io/conjectures-tasks> at commit
  `7af5c26410631a213de97a3d327a5fac8ad9ca14`; the tasks name the patched tree
  `8432eac998110a563e03df65a28c117e97c8c142`.
- The four task folders of conjectures-tasks at commit
  `275ef4824c41d41f97ac4e9fff95ca471de9341d`.
- `lean/TaskSupport.lean` of
  <https://github.com/conjectures-io/conjectures-validator> at commit
  `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- The replay environment: Lean `v4.34.1`, Mathlib
  `d13f23b723b8a846827a245b89c10fc7d3f11612`, Batteries
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`, and the corpus port diff
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_8432eac9.diff`.
  The task tree's own pins are Lean `v4.33.1` and Mathlib
  `0df444a360eaa60ab8c11dca51a86af692955474`.

**What the grader read.** The grading task; the report, the assignment and the
nine extraction files in full; `docs/verification.md` in full,
`docs/lean_authoring.md` "Statement fidelity and validation" and
`docs/anatomy.md` "Tiers", each printed by `git show` at the corpus commit; the
eight full pages at the corpus commit, for the extraction check only; the port
diff by its path. From formal-conjectures at `7d1a8c99…`: the four problem
files, `lean-toolchain`, `lake-manifest.json`, `lakefile.toml`,
`FormalConjecturesUtil/Answer.lean`, `FormalConjecturesUtil/Answer/Syntax.lean`,
`FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean`,
`FormalConjecturesForMathlib/Data/Set/Density.lean`,
`FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean` and
`FormalConjecturesForMathlib/NumberTheory/PracticalNumbers.lean`. From
`6fbb54f2…`: `859.lean` and the density file. The audit patch; the four
`Challenge.lean` and `manifest.json` files; `lean/TaskSupport.lean`. Mathlib at
both revisions: `Mathlib/Analysis/Asymptotics/Defs.lean`,
`Mathlib/Analysis/Asymptotics/AsymptoticEquivalent.lean`,
`Mathlib/NumberTheory/Divisors.lean`, `Mathlib/Order/Lattice/Nat.lean`,
`Mathlib/Data/Nat/Lattice.lean`. Lean core at `v4.34.1`:
`src/Lean/Elab/Extra.lean`, `src/Init/Notation.lean`, `src/Init/Core.lean`,
`src/Init/Prelude.lean`; `src/Lean/Elab/Extra.lean` at `v4.33.1`; and, to try
to settle a limitation of the report, `src/lake/Lake/Config/Package.lean` and
`src/lake/Lake/Config/Workspace.lean` at `v4.33.1` (they did not settle it, and
nothing below rests on them). All outside files were fetched without
credentials from the public repositories at the pinned revisions.

**Exclusions kept and exposure.** The grader read no other corpus page, card,
receipt, research note, evidence folder or review record, ran no git command
on the corpus other than `git show <commit>:<path>` for the three rule pages
and the eight pages, read no pull request or issue, read none of the records'
Lean files, made no web search and contacted no one. Exposures, disclosed:

1. Reading the eight full pages for the extraction check exposed the grader to
   their cut text: frontmatter (status, claim, authors, links), standing,
   acceptance, certification, replay-record and Current assessment text, names
   of people, and sentences saying that an independent graded review of each
   statement is pending. None of it is used in the grader's own finding or in
   any ruling below; every fact relied on is re-established from the Lean
   sources, the rule pages or the kept text.
2. The working environment placed two general agent-instruction files into the
   grader's context (the corpus repository's root file and the workspace's
   org-level file). They hold general rules and say nothing about these
   problems, records or reviews.
3. The grader once listed the report's own folder in the working tree, to
   confirm the path of this file before writing it. The listing showed only the
   report. The grading task forbade listing the working tree; nothing was read
   through the listing.

## The assignment

**The seven items of "Independence and the assignment".** All are present.

1. Refutation charge: section 1, with an explicit charge to attack every
   object, quantifier, hypothesis, convention, junk value and consequence
   sentence, and the statement that agreement is not the goal.
2. Claims, conventions and consumed rows: section 2 gives each claim with its
   Lean statement, reading, question and stated answer, says that no
   convention is added, and gives the consumed ledger list (none) as derived
   from the frozen bytes. The list is right: the extraction names no L-claim,
   and its links to other claim pages are attribution, not premises.
3. Exact subject: section 3.1 names the eight paths, the freeze time and the
   extraction by path; section 3.2 names every external revision.
4. Complete contract: sections 4.1 to 4.5 (see below).
5. Durable home and preservation: section 5.
6. Dependency standing: section 6, correctly empty.
7. Reproduction leg and second cycle: section 7, correctly inapplicable to a
   reading-only comparison.

**Exclusions.** The assignment supplies no author plans, advocacy, sibling
verdicts or acceptance text. It does say that a corpus replay exists and asks
the reviewer to assume that each record's file proves its target in the replay
environment. That is needed to fix the environment and is an assumption about
the proofs, not a verdict on the statements, so it does not breach the
exclusions.

**Sections 4.1 to 4.5 and 4.6.** The grader compared each copied section with
the rule pages at the commit, word by word after normalizing line breaks:
4.1 with "Report contract — void if any part is missing", 4.2 with "Audit
checklist — the canonical failure modes", 4.3 and 4.4 with the Erdos-specific
"Whole-claim report" and "Audit checklist", 4.5 with the first paragraph of
"Statement fidelity and validation", and both parts of 4.6 with the rule
text. Every copy is complete and unchanged.

**Neutrality and accuracy.** The descriptions of the subject are neutral: they
say what each page states and what is in and out of scope, without saying
which way any comparison comes out. Every checkable fact the assignment states
about the subject is right: the four target lines, the elaborator's file, the
patch's base, the pins of `7d1a8c99…`, the absence of a Formulation on
Problems 196 and 18, and the scope sentences for F2, F3 and F4. Two facts are
not checkable from the read set: that the task tree `8432eac9…` is `7d1a8c99…`
with the patch applied, and that the replay was built with the answer option
set to `always_true`. Neither is wrong as far as the read set shows (see
"Assignment defects").

## The extraction

For each of the eight files the grader matched every kept run of lines
against its page at the commit. Every kept run appears verbatim and in order,
every gap between runs is exactly where a marker stands, and the index is
accurate. Nothing was changed but the marked cuts.

**What the cuts removed.** On every page: the frontmatter fields other than
title and desc (name, status, claim, scope, evidence, authors, links, dates)
and the navigation links. On the claim pages: the words in each description on
who certified or accepted the proof; the proof accounts; the authorship
accounts; the Submission notes; and the dependence, acceptance, certification
and replay-record paragraphs. On the problem pages: each description's
standing sentence, and the Status, Source, References and Formalization
paragraphs and every later section (Current assessment, Progress, Known
Results, library links), keeping on Problem 196 only the Status sentences that
compare the formal statement with the wording.

**Cut text carrying claims about the subject.** Some cut text describes the
formal statements: the Formalization paragraphs of the Problem 272, 18 and 859
pages, the Problem 272 and 18 Current assessment paragraphs that restate the
formal statement and its reading, and the Problem 18 Current assessment's
account of how erdosproblems.com settled the fresh-set reading of $h$. The
rules keep Formalization, Current assessment and standing text out of a
reviewer's subject, and the review did not need these sentences: each claim
is defined by the claim page's reading, which travelled, and the one reading
question they bear on (the fresh-set $h$) the review settled by its own
argument. These sentences are therefore not covered by the review or by this
grade. No cut removed a sentence of a claim's reading as the assignment
defines it, except proof-account and authorship clauses, which are outside the
review.

**Kept text a reviewer should not have had.** None. The kept text holds no
standing, acceptance, certification or review-report sentence about these
claims. The nearest items are the F3 Claim's note that the file was submitted
under a handle to the bounty site, and the F4 page's sentence that the record
pins an unreachable commit and displays the statement in the cited file. Both
are provenance of the statement, not verdicts on it.

## Assignment defects

The report discloses three; the grader finds one more that it should have
recorded.

1. **No way to locate files under `FormalConjecturesForMathlib/`.** A real
   gap: section 3.3 allows any such file that a statement reaches but allows a
   path listing only for Mathlib. The reviewer fetched the public file-name
   listing of formal-conjectures at the pinned commit and disclosed it. The
   handling is sound: a list of file names at a pinned public commit carries no
   statement about who checked anything, and it led only to defining files the
   commission allows. It leaves no verdict unsupported.
2. **The answer option `always_true` cannot be confirmed.** A real but
   immaterial gap, and the report's resolution is correct. The grader
   confirmed that `FormalConjecturesUtil/Answer.lean` lines 66-69 register
   `google.answer` with default `.alwaysTrue`; that none of the four problem
   files or `Challenge.lean` files sets the option; and that the port diff
   deletes the `lakefile.toml` library `FormalConjecturesAnswerPostpone`, the
   only setting of another value, and sets nothing else. So the problem modules
   in the replay tree are built in the default mode whether or not the option
   was also passed explicitly.
3. **No consumed corpus claim.** Confirmed; the "none" list stands.
4. **Not disclosed: the identity of the tasks' tree.** The assignment states
   that the tree the tasks pin is `7d1a8c99…` with the audit patch applied. The
   read set cannot confirm this; the manifests name only the unresolvable id.
   The report relies on it without listing it as an assignment-supplied
   premise. This leaves no verdict unsupported, because the assignment fixes
   the replay tree (`7d1a8c99…`, patch and port) as the environment in which
   each claim is judged, and the report judges there. It does mean that
   neither the report nor this grade establishes what the bounty site's own
   build contains (see the rulings on the common limitation).

## Contract, part by part

**Whole report.**

- Subject block: present and complete. Role and independence facts, the model,
  the eight paths with the freeze time, the claims and convention, the external
  revisions, the date, and a statement that no computation was used.
- Independence section: present and complete. It records separation from
  authorship, the allowed and actually read material, that the subject was read
  only through the extraction (taken as the frozen text, which the grader
  confirmed it is), the exclusions kept, and the exposures. It also records two
  small departures: reading the section "Statement fidelity and data
  discipline" of `docs/lean_authoring.md` beyond the one section the
  assignment pointed to, and reading less of `docs/verification.md` than
  allowed. Both are rule text with no subject content.
- Assignment defects: disclosed and handled (above).

**Each claim, F1 to F4.** Every part is present under its own heading and does
what the contract asks.

- Restatement: each restates the target in ordinary mathematics with every
  quantifier and scope condition, and restates the reading beside it.
- Checklist: each gives an explicit verdict, with a reason where inapplicable,
  on all ten items of the Erdos audit checklist, all seven shared canonical
  failure modes and all twelve named patterns. The grader counted them for each
  claim. None is silent.
- Weakest steps: three for each claim, each rederived in the reviewer's own
  words and tied to the comparison. The grader checked every derivation (see
  the grader's own finding).
- Strongest attack: each names the attack, why it would matter, and the exact
  reason it fails, and lists further attacks.
- Premises: each records that no corpus claim is consumed, the external
  interfaces with file, lines, revision and reading depth, the assignment's
  explicit assumption, the extraction assumption, and that no batch order is
  needed.
- Verdict and limitations: each gives **refutation-failed** in full with its
  limitations; the summary repeats all four in full and leaves the grading to
  the grader.

## Independence and exposure ruling

The reviewer is independent: a fresh context, commissioned only through the
assignment, with no part in the subject and no grading of its own report.

- **The two agent-instruction files.** Immaterial. They carry general rules;
  nothing in the report could only have come from them, and no attack follows
  them.
- **The formal-conjectures file-name listing.** Immaterial. It carries file
  names at a pinned public commit and nothing about any check of these
  statements.
- **The commissioning message.** Immaterial. It carried operational facts only.
- **The extra rule-page section.** Immaterial. It is general rule text.

Content test: nothing in the report could only have come from excluded
material. In particular, the report's finding that the port removes the
`postpone` library comes from `lakefile.toml` and the port diff, both in the
read set; the grader reproduced it from those two files. The direction of each
attack (polarity of the answer marker, coercions, junk values, vacuity of the
negated existential, the type of $c_1$) follows from the statements and the
assignment's charge, and the strength of the charge is not diminished.

## The grader's own finding

### Shared facts

**What each target is.** Each `Challenge.lean` states, at line 6, a target in
namespace `Bounty` (conjectures-tasks; one line from each file):

```lean
theorem target : ¬ (fcTypeOfName% "Erdos196.erdos_196") := by
theorem target : fcTypeOfName% "Erdos272.erdos_272.variants.szabo_strong" := by
theorem target : fcTypeOfName% "Erdos18.erdos_18b" := by
theorem target : ¬ (fcTypeOfName% "Erdos859.erdos_859") := by
```

The manifests name the same source theorems and files, with an empty
`answer_policy`. The elaborator is declared in conjectures-validator
`lean/TaskSupport.lean` line 57 (one header line quoted):

```lean
unsafe def elaborateTypeOfName : TermElab := fun stx _expectedType => do
```

In words: it looks up the named constant and returns its stored type
unchanged (lines 8-10 and 59). It does not touch answer annotations; the
replacing elaborators in the same file are not used by these targets.

**The answer marker.** `answer(...)` is plain syntax
(`FormalConjecturesUtil/Answer/Syntax.lean`, no macro). Its elaborator,
`FormalConjecturesUtil/Answer.lean` at `7d1a8c99…` (Apache License 2.0),
lines 136-139:

```lean
    | .alwaysTrue =>
      -- If the answer is a `sorry` of type `Prop` then default to `True` in this setting
      if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
        return .const `True []
```

`↔` is `infix:20 " ↔ " => Iff` (Lean core `src/Init/Core.lean` line 197 at
`v4.34.1`), so the left argument is elaborated against `Iff`'s binder type
`Prop`, which is `Expr.sort .zero`. In the default mode the stored types of
`erdos_196` and `erdos_18b` are `True ↔ P`. No problem file or challenge file
sets the option, and in the replay tree no library sets another value (see
"Assignment defects", item 2).

**The patch and the port.** The audit patch changes only
`FormalConjectures/ErdosProblems/1095.lean`, `1101.lean`, `137.lean`,
`357.lean`, `913.lean`, `329.lean`, `891.lean` and
`FormalConjectures/Subsets/FC100OpenSet1.lean`, so the task tree's toolchain and
pins are those of `7d1a8c99…`. The port changes ten files under
`FormalConjecturesForMathlib/` and `FormalConjecturesUtil/` (proof repairs,
removed lemmas, `maxPrimeFac` replaced, and an import linter), none of which
defines anything the four statements reach, adds an instance or a notation,
or touches the four problem files; it also re-pins the toolchain and
dependencies and deletes the `postpone` library.

**Definitions across revisions.** `IsBigOWith`, `IsBigO` and `IsLittleO` have
the same bodies at both Mathlib revisions. `IsEquivalent` moved from
`Mathlib/Analysis/Asymptotics/Defs.lean` (old, over a
`SeminormedAddCommGroup`) to `AsymptoticEquivalent.lean` (new, over a
`NormedAddCommGroup`), with the same body `(u - v) =o[l] v`; for `ℝ` the two
are the same. `Nat.divisors` is the same text at both. The `InfSet ℕ` and
`SupSet ℕ` instances are the same (empty `sInf` is `0`; unbounded `sSup` is
`0`). Lean core `src/Lean/Elab/Extra.lean` is byte-identical at `v4.33.1` and
`v4.34.1`. The formal-conjectures definitions are untouched by patch and port.

**Coercions in operator trees.** In `src/Lean/Elab/Extra.lean` the analysis
takes the expected type as the initial maximal type and walks the base, not the
exponent, of `^` (`rightact%`). `applyCoe` coerces known leaves to the maximal
type and, for a leaf of unknown type, unifies it with the maximal type by
`isDefEqGuarded` unless the operator has several default instances. For
`HDiv`, `HSub` and `HMul` the only default instances are the homogeneous core
ones, and these outrank `instOfNatNat` (`@[default_instance 100]` in
`src/Init/Prelude.lean`) in any case. The grader relies on this for F2 and F4.

### F1: Problem 196

The declaration, `FormalConjectures/ErdosProblems/196.lean` line 28 at
`7d1a8c99…` (Apache License 2.0):

```lean
theorem erdos_196 : answer(sorry) ↔ ∀ (f : ℕ ≃ ℕ), HasMonotoneAP f 4 := by
```

With `HasMonotoneAP`, `List.IsAPOfLength` and `List.IsAPOfLengthWith` from
`FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean` (lines 246-247,
129-130, 51-52, as the report quotes them), the target is
`¬(True ↔ ∀ f : ℕ ≃ ℕ, HasMonotoneAP f 4)`, that is: some bijection of ℕ has
no list of four strictly increasing indices whose values are
$[a, a+d, a+2d, a+3d]$ or its reverse, with $a, d \in \mathbb{N}$. Since any
four naturals in arithmetic progression in a given order fit one of the two
forms, and the decreasing-index case is the increasing-index case read
backward, this is "some permutation of ℕ has no monotone four-term
progression", and shifting by one carries the statement between ℕ with and
without 0. The reading and the Problem 196 Status sentences say exactly this.

Checked from the report: the polarity (the marker becomes `True`, so the
negation is the answer no), both value directions, the length, the strict
index order, and the absence of junk values. All hold.

Own attack: whether anything in the replay could override the default answer
mode for this module, making the target `¬(sorry ↔ …)`, a different statement.
Neither `196.lean` nor the challenge file sets an option, the `postpone`
library is gone from the replay tree, and the elaborator's test for the
`True` branch is met exactly (`Iff`'s binder type is `Expr.sort .zero`, and
the syntax test compares `sorry` structurally). The attack fails.

Finding: the Lean statement says what the reading says, and is the question
with the answer no.

### F2: Problem 272

The definitions and the declaration, `FormalConjectures/ErdosProblems/272.lean`
lines 33-35, 39-40 and 77-78 at `7d1a8c99…` (Apache License 2.0):

```lean
def IsArithInterSet (N : ℕ) (A : Finset (Finset ℕ)) : Prop :=
  A ⊆ (Finset.Icc 1 N).powerset ∧
    (SetLike.coe A).Pairwise fun S T ↦ ∃ l > 0, (SetLike.coe (S ∩ T)).IsAPOfLength l
```

```lean
noncomputable def maxArithInterCard (N : ℕ) : ℕ :=
  sSup {#A | (A : _) (_ : IsArithInterSet N A)}
```

```lean
theorem erdos_272.variants.szabo_strong :
    (fun N ↦ (maxArithInterCard N - N ^ 2 / 2 : ℝ)) =O[atTop] fun N : ℕ ↦ (N : ℝ) := by
```

`maxArithInterCard N` is the largest size of a family of distinct subsets of
$\{1,\ldots,N\}$ whose distinct members meet in a set that is an arithmetic
progression of some length $l > 0$ (`Set.IsAPOfLengthWith`, AP/Basic lines
44-45): the set of sizes contains 0 and is bounded by $2^N$, so `sSup` is an
attained maximum. A finite intersection cannot have length `⊤`, a difference
0 forces a singleton, and every one- or two-element set qualifies, so the
predicate is "non-empty arithmetic progression". `N` is forced to `ℕ` by
`maxArithInterCard N`, and the ascription to `ℝ` coerces the leaves, so the
target is $|t(N) - N^2/2| \le C N$ for all large $N$ in real arithmetic. This is
the Claim's statement and its conventions. Since
$\binom N2 = N^2/2 - N/2$, it answers whether $t(N) = \binom N2 + O(N)$; it
gives no exact value, which is what the Statement (read with distinct sets, as
its Formulation says) asks for; and $N = O(N^{5/3}(\log N)^3)$, so it sharpens
that error term. The Claim and Covers paragraphs say exactly this and no more.

Checked from the report: real (not truncated) subtraction and division, the
two-sided big-O, the `Pairwise` exclusion of $S = T$, the progression
predicate, and the attained maximum. All hold.

Own attacks. First, natural division in `N ^ 2 / 2`: the divisor `2` is a
leaf of the tree and is unified with `ℝ`; and even a floor would change the
function by at most $1/2$, which an $O(N)$ bound absorbs, so the attack fails
twice over. Second, the empty set as a member: it meets every other member in
the empty set, which is no progression of length $l > 0$, so it can belong
only to a one-member family, exactly as in the Statement. No difference.

Finding: the Lean statement says what the reading says, and bears on the
Statement's question as the Claim and Covers paragraphs say and no further.

### F3: Problem 18

The definition and the declaration, `FormalConjectures/ErdosProblems/18.lean`
lines 37-39 and 229-230 at `7d1a8c99…` (Apache License 2.0):

```lean
noncomputable def practicalH (n : ℕ) : ℕ :=
  Finset.sup (Finset.Icc 1 n) fun m =>
    sInf {k | ∃ D : Finset ℕ, D ⊆ n.divisors ∧ D.card = k ∧ m ∈ subsetSums D}
```

```lean
theorem erdos_18b : answer(sorry) ↔
    ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, (practicalH n.factorial : ℝ) < (n : ℝ) ^ ε := by
```

with `subsetSums` from
`FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean` lines 29-30
(sums of finite subsets). The inner `sInf` is the least number of distinct
divisors summing to $m$ (a set $D$ works exactly when it contains such a
subset), with a new set for each $m$; the outer `sup` takes the worst $m \le n$.
Every factorial is practical (the report's induction is correct, and the same
file proves it at line 166), so no inner set is empty at $n!$ and there is no
junk `0`. Including $m = n!$ needs one divisor and never raises the maximum.
The marker becomes `True`, so the target is: for every real $\varepsilon > 0$,
$h(n!) < n^\varepsilon$ for all large $n$, which is equivalent to
$h(n!) < n^{o(1)}$ (the report's choice $g(n) = \log h(n!)/\log n + 1/n$ is
correct, using $h(n!) \ge 1$). This is the reading, and it is the second
question with the answer yes.

Checked from the report: the fresh-set reading, the absence of junk at $n!$,
the range $1 \le m \le n$, the real power, and the polarity. All hold.

Own attacks. First, the fixed-set reading of the Statement's $h$: under it,
one set of $k$ divisors must give every target below $n!$, so
$2^k \ge n! - 1$ and $h(n!) \gtrsim n \log n$, which also contradicts the bound
$h(n!) < n$ stated as `erdos_18_upper_bound` in the same file. So the fresh-set
reading, the one the Covers paragraph names, is the only one under which the
second question is a real question; the target uses it. Second, whether the
target bears on the first or third question: a bound $n^\varepsilon$ at
$m = n!$ is far above $(\log\log m)^{C}$ and $(\log n)^{C}$, so it settles
neither, while the third question would imply the second. "Says nothing about
the first … or the third" holds in the sense of settling neither.

Finding: the Lean statement says what the reading says, and is the second
question with the answer yes, and that question only.

### F4: Problem 859

The definition and the declaration, `FormalConjectures/ErdosProblems/859.lean`
lines 31 and 53-55 at `7d1a8c99…` (Apache License 2.0):

```lean
def DivisorSumSet (t : ℕ) := { n : ℕ | ∃ s ⊆ Nat.divisors n, t = ∑ i ∈ s, i }
```

```lean
theorem erdos_859 :
    ∃ c₁ > 0, ∃ c₂ > (0 : ℝ), ∃ d : ℕ → ℝ, (∀ t > 0, (DivisorSumSet t).HasDensity (d t)) ∧
      (fun (t : ℕ) ↦ d t) ~[atTop] (fun t ↦ c₁ / Real.log t ^ c₂) := by
```

At `6fbb54f2…` the file differs only by `module`, `public import` and
`@[expose] public section`, and the density file is byte-identical, so the
cited commit and the task's tree state the same proposition. `HasDensity` is
the limit of the proportion of members in $[0, b)$
(`FormalConjecturesForMathlib/Data/Set/Density.lean` lines 42-44, 91-93).

The type of $c_1$: `c₁ > 0` is elaborated under `withSynthesizeLight`, which
applies no default instance, so the numeral does not fix it; in
`c₁ / Real.log t ^ c₂`, elaborated against `ℝ`, `applyCoe` unifies the
unknown leaf with `ℝ` (and the homogeneous `HDiv` default instance would
outrank the `ℕ` numeral default in any case). So $c_1$ is real. The target is:
for all real $c_1, c_2 > 0$ and every $d : \mathbb{N} \to \mathbb{R}$, if
$d_t$ is the natural density of `DivisorSumSet t` for each $t \ge 1$, then
$d \not\sim c_1/(\log t)^{c_2}$. Each density exists (membership of $n > 0$
depends only on $n$ modulo $t!$; $0$ is a member only for $t = 0$) and is
positive ($t \mid n$ suffices), and limits are unique, so the negated
existential is not vacuous and is exactly the answer no. The quotation on the
claim page is the pretty-printed form of this type.

Checked from the report: the vacuity route, the existence and positivity of
$d_t$, the real type of $c_1$, the parse of `Real.log t ^ c₂`, the junk value
at $t = 1$, and the consequence sentence that the two estimates force
$c_2 = \delta$ and then $c_1 = 0$. All hold, and $\delta = 0.08607\ldots$.

Own attack: the Statement says "the density" without saying which. Since
`DivisorSumSet t` off $0$ is periodic with period $t!$, its natural,
logarithmic, upper and lower densities all coincide, so no reading of
"density" gives a different question. The attack fails.

A difference the grader rules on (see "Rulings"): the claim page's description
says the density is "asymptotic to no constant times a power of $\log t$". Read
as written, this excludes every constant and every real power. The target
excludes only $c_1 > 0$ with negative powers $-c_2 < 0$. The other cases need
$d_t \to 0$, which the target does not state and this review did not check
(it rests on the page's second estimate or on the literature). The Claim
section states the constants' signs exactly.

Finding: the Lean statement says what the title, the Claim section and "The
formal statement" say, and is the question with the answer no. It does not
say what the description says, read as written.

## Rulings on the report's findings and limits

- **Assignment defects 1 to 3.** As ruled under "Assignment defects": each is
  correctly identified and soundly handled, and none leaves a verdict
  unsupported.
- **Elaborator, marker, patch and port (Common analysis).** Confirmed in full.
- **Definitions the same at both Mathlib revisions.** Confirmed. The report
  omits that `IsEquivalent` changed its binder class from
  `SeminormedAddCommGroup` to `NormedAddCommGroup`; this is immaterial for
  `ℝ`.
- **Common limitation: the unported tree's `postpone` library.** Correct, and
  it does not affect any graded claim, since each is judged in the replay
  tree. What follows for the pages: where a page says that the statement at
  "the commit the bounty site pinned" has its answer "fixed to true" (F1, F3),
  this grade covers that sentence for the replay tree only. The grader notes,
  without relying on it, that the `alwaysTrue` branch of `Answer.lean` carries
  a comment about keeping the type identical between `Challenge` and
  `Solution` builds, which suggests the default mode is the one the task
  builds use. No page change is required.
- **F1, [DEGS77] sentence unchecked.** The sentence is in the Claim section,
  so it is text of the reading, but it reports literature and does not
  describe the formal statement. It is outside the fidelity claim; the grade
  does not cover it; no page change is required.
- **F1, the proof is not reviewed.** Correct, by the assignment.
- **F2, the explicit bounds $\binom N2+1 \le t(N) \le \binom N2+22051N$.**
  These are in the Claim section but describe the proof's route ("through the
  bounds"), and the same section states separately that the formal statement
  is $t(N) - N^2/2 = O(N)$. They are outside the fidelity claim and are not
  covered; no page change is required.
- **F2, attribution to Szabó, the erdosproblems.com example, the small-$N$
  values.** Outside the review, as the assignment says or as literature
  reports. Not covered; no page change is required.
- **F2, coercions established by reading the elaborator.** Accepted; the
  grader confirmed the reading from the same source.
- **F3, statements about the proof file (length, imports, handle).** Outside
  the review; not covered. The sentence that the bounty site published the
  second question as `Erdos18.erdos_18b` with its marker to be filled is
  confirmed by the task files and the declaration.
- **F3, verdict limited to the default answer mode.** Correct; see the common
  limitation.
- **F4, the two estimates and the proof account.** Outside the review by the
  assignment. Not covered.
- **F4, the commit date and the record's display.** Not checkable in the read
  set; the grader cannot check them either. Not covered.
- **F4, the type of $c_1$ by reading the elaborator.** Accepted; confirmed.
- **F4, the "minor wording point" in the description.** The report exhibits
  the difference correctly but treats it as a summary's looseness. The grader
  rules that the description is part of the reading the claim covers (the
  assignment defines the reading as title, description, Claim section and "The
  formal statement"), that read as written it asserts more than the target,
  and that the extra content rests on material outside the review. The claim
  therefore survives only with the description corrected to the target's
  scope; the correction is given under "Grade". The rest of F4's reading
  stands.

## Disagreements with the report

1. **F4 description.** The report treats "asymptotic to no constant times a
   power of $\log t$" as harmless looseness. The grader holds that it is a
   difference between the reading and the Lean statement, and requires a
   correction for the F4 pass.
2. **An unlisted premise.** The report relies on the assignment's statement
   that the tasks' tree is `7d1a8c99…` with the patch applied, which the read
   set cannot confirm, without recording it as an assignment-supplied premise.
   This changes no verdict.
3. **A small omission.** The report says `IsEquivalent` has the same body at
   both Mathlib revisions but does not mention its changed binder class. This
   changes nothing for `ℝ`.

The grader agrees with every other finding, derivation and attack in the
report.

## Grade

- **F1 (Problem 196).** Report: **pass**. Verdict accepted:
  **refutation-failed**.
- **F2 (Problem 272).** Report: **pass**. Verdict accepted:
  **refutation-failed**.
- **F3 (Problem 18).** Report: **pass**. Verdict accepted:
  **refutation-failed**.
- **F4 (Problem 859).** Report: **pass**. Verdict accepted:
  **refutation-failed**, for the reading with its description corrected as
  follows. This acceptance takes effect only when the correction is made and
  disclosed on the page as the place where the current text differs from the
  reviewed text.

  In `wiki/problems/divisors/E0859/claims/2026_09_18_kruer_kohlmeyer.md`,
  field `desc`, change the clause

  > that the density of integers whose distinct divisors can sum to $t$
  > exists for every $t$ but is asymptotic to no constant times a power of
  > $\log t$.

  to

  > that the density of integers whose distinct divisors can sum to $t$
  > exists for every $t$ but is asymptotic to no $c_1/(\log t)^{c_2}$ with
  > constants $c_1,c_2>0$.

  keeping the field's line breaks and two-space indentation.

## Accepted judgment

For each claim, this grade accepts one thing: in the corpus's replay
environment (formal-conjectures `7d1a8c99…` with the audit patch and the port,
on Lean `v4.34.1` with the replay's Mathlib and Batteries, in the default
answer mode), the Lean target says what the claim page's reading says, and it
is the problem's question with the stated answer.

- F1: the target is "some permutation of ℕ has no monotone four-term
  arithmetic progression", the answer no to Problem 196 as stated.
- F2: the target is $t(N) = N^2/2 + O(N)$ for the Statement's own $t(N)$ with
  distinct sets; it answers yes whether $t(N) = \binom N2 + O(N)$, and does not
  answer the Statement's question of the exact value.
- F3: the target is $h(n!) < n^{o(1)}$ under the fresh-set $h$, the answer yes
  to Problem 18's second question, and to no other.
- F4: the target is the answer no to Problem 859, given the existence of every
  density, which holds by an elementary argument; this acceptance requires the
  description correction above.

The grade does not cover: whether any record's file proves its target (taken
as an assumption), any build, kernel check or axiom report; the proof accounts,
explicit bounds and estimates on the pages; literature attributions and
reports; what the bounty site's own build or record contains; and the cut
sentences of the problem pages that describe the formal statements. It says
nothing about public acceptance of any result.
