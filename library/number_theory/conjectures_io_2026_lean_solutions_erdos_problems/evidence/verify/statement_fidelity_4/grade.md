---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_4/grade
title: "Grade: statement-fidelity review of Problems 96, 653, 416 and 1062"
desc: |
  Pass for the report on each of the four claims, with the verdict
  refutation-failed accepted for each; for the Problem 1062 target the
  acceptance is conditional on two corrections to the claim page's Scope
  paragraph, given here. Six defects of the assignment and the extraction are
  resolved.
created: 2026-11-29T07:05:43Z
updated: 2026-11-29T07:05:43Z
---

# Grade: statement-fidelity review of Problems 96, 653, 416 and 1062

***

## Subject and independence

**Grader.** An independent grader working in a fresh context, given only its
own grading task. The grader did not write the report, the claim pages, the
problem pages, the Lean files or the formal-conjectures statements, did not
prepare the extraction, and has not seen the context in which any of them was
written. Model: Claude Opus 5.5. The grader is distinct from the reviewer and
from the pages' authors.

**Date of examination.** 2026-11-29 (UTC).

**What was graded.**

- The report:
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_4/review.md`
- The assignment it answers:
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_4/assignment.md`
- The frozen extraction it read: `index.txt` and `01_e0096_claim.txt` to
  `08_e1062_problem.txt` in
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_4/extraction/`

**The reviewed subject.** The text of these eight pages as they stood at the
corpus commit of 2026-11-29T05:53:48Z, read by the reviewer through the
extraction above:

- `wiki/problems/distance_problems/E0096/claims/2026_09_10_kruer_kohlmeyer.md`
  and `wiki/problems/distance_problems/E0096/_index.md` (F1)
- `wiki/problems/distance_problems/E0653/claims/2026_09_15_gus.md` and
  `wiki/problems/distance_problems/E0653/_index.md` (F2)
- `wiki/problems/arithmetic_functions/E0416/claims/2026_09_14_kruer_kohlmeyer.md`
  and `wiki/problems/arithmetic_functions/E0416/_index.md` (F3)
- `wiki/problems/integer_sequences/E1062/claims/2026_09_21_jenw1n.md` and
  `wiki/problems/integer_sequences/E1062/_index.md` (F4)

**Rules applied.** `docs/verification.md` in full, `docs/lean_authoring.md`
section "Statement fidelity and validation" (first paragraph), and
`docs/anatomy.md` section "Tiers", each read at the commit of
2026-11-29T05:53:48Z.

**External revisions**, as the assignment names them:

- formal-conjectures (<https://github.com/google-deepmind/formal-conjectures>)
  at `7d1a8c9912747679d0093f6d1216420c33ee5ffa`, and at
  `6fbb54f24ccc2e64dcfaffc28c58950e377110d2` for the comparisons below.
- conjectures-tasks (<https://github.com/conjectures-io/conjectures-tasks>):
  the audit patch `tiers/tier-1/formal-conjectures-audit-fixes.patch` at
  `7af5c26410631a213de97a3d327a5fac8ad9ca14`;
  `pool/tier-1/erdos-96-counterexample` at
  `c47124e63e99200e48ffde0c00d4754a8cc15f2a`; and
  `pool/tier-1/erdos-653-formalized`,
  `pool/tier-1/erdos-416-parts-i-formalized` and
  `pool/tier-1/erdos-1062-parts-ii-formalized` at
  `275ef4824c41d41f97ac4e9fff95ca471de9341d` (each `Challenge.lean` and
  `manifest.json`).
- conjectures-validator
  (<https://github.com/conjectures-io/conjectures-validator>):
  `lean/TaskSupport.lean` at `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- Mathlib (<https://github.com/leanprover-community/mathlib4>) at
  `d13f23b723b8a846827a245b89c10fc7d3f11612` (replay) and
  `0df444a360eaa60ab8c11dca51a86af692955474` (tasks' tree).
- Lean (<https://github.com/leanprover/lean4>) at the tags `v4.34.1` and
  `v4.33.1`, including Lake's source under `src/lake/` at `v4.33.1`, read to
  resolve the report's second assignment defect.
- The corpus's port diff
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_8432eac9.diff`,
  read in full from the working tree.

**What the grader read.** The grading task; the report, the assignment and the
nine extraction files in full; the three rule pages; the eight full pages at
the commit, for the extraction check only; the port diff; and, from the public
repositories at the revisions above, the four problem files, `lean-toolchain`,
`lake-manifest.json`, `lakefile.toml`, `FormalConjecturesUtil/Answer.lean`,
`FormalConjecturesForMathlib/Geometry/Metric.lean` and
`FormalConjecturesForMathlib/Geometry/2d.lean` at `7d1a8c99…`; `96.lean`,
`653.lean`, `Answer.lean`, `Metric.lean` and `2d.lean` at `6fbb54f2…`; the
audit patch, the four `Challenge.lean` and four `manifest.json` files; the
validator's `lean/TaskSupport.lean`; at both Mathlib revisions
`Analysis/Asymptotics/Defs.lean`, `Order/Lattice/Nat.lean`,
`Data/Nat/Find.lean`, `Data/Nat/Totient.lean`,
`NumberTheory/Real/Irrational.lean`, `Analysis/Convex/Hull.lean`,
`Analysis/InnerProductSpace/PiL2.lean` and `Data/Finset/Sym.lean`, at the
lines cited below; `src/Init/Core.lean` at both Lean tags (for `Iff`); and
Lake's `Config/Module.lean`, `Config/LeanLib.lean`,
`Config/LeanLibConfig.lean`, `Config/ConfigTarget.lean`,
`Config/Package.lean` and `Config/Workspace.lean` at `v4.33.1`. All public
files were fetched without credentials. No Lean was built, no git command
wrote anything, and nothing was posted.

**The grader's exposures.** (1) Reading the eight full pages for the
extraction check exposed the grader to their frontmatter (status, claim and
scope fields), their standing, acceptance, certification and replay-record
text, and quotations of forum posts. (2) Two agent-instruction files, the
organization-level one and the one at the root of the corpus working tree,
were loaded into the grader's context by the environment; they state
repository-wide rules and say nothing about these claims. (3) While checking
that the output file did not yet exist, the grader listed the folder
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_4/`,
which held only `review.md`; the task forbids listing the working tree, and
this listing showed nothing else. No finding below uses any standing,
acceptance or certification text from (1); the extraction check reports what
the cuts removed, as that check requires.

## The assignment

**The seven items.** Item 1, the refutation charge, is section 1, and it names
the attack surfaces of a statement-fidelity review: objects, quantifiers,
hypotheses, conventions, constants, exceptional cases, conclusions,
consequence sentences and junk or degenerate values. Item 2 is section 2: the
four claims, their readings and questions by extraction file, the stated
answers, the conventions (none added), two explicit assumptions, and the
consumed ledger rows, "none", derived from the extraction's bytes. The
grader agrees that no corpus claim is consumed: the extraction names no
L-number, and its library links (a source card on F3's page, a reference card
in the Formulation of Problem 416) are attribution and terminology, not
premises of a statement comparison. Item 3 is section 3.1: the eight paths,
the freeze time, the cut date, the extraction's path, and a preparer distinct
from the reviewer (named by role in `index.txt`). Item 4 is section 4. Item 5
is section 5. Item 6 is section 6. Item 7 is section 7: no computation, so no
reproduction leg, and no second cycle.

**Exclusions.** The assignment supplies no private plans, motivation, advocacy
or sibling verdicts. It does tell the reviewer that a corpus kernel replay
exists and what environment it used; that is needed to fix which Lean
statement is under review, and explicit assumption 2 neutralizes the
acceptance words that the kept text carries.

**Sections 4.1 to 4.6 against the rule pages.** The grader compared each
copied section line by line with the rule pages at the commit. Section 4.1
equals `docs/verification.md` "Report contract — void if any part is missing"
in full; 4.2 equals "Audit checklist — the canonical failure modes" in full,
including the closing paragraph; 4.3 and 4.4 equal the Erdos-specific
"Whole-claim report" and "Audit checklist" in full; 4.5 equals the first
paragraph of `docs/lean_authoring.md` "Statement fidelity and validation"; and
the three passages of 4.6 equal their sources in "Grading and claim standing"
and "Durable reports and current standing". Every line is identical; nothing
is missing or changed.

**Neutrality.** The descriptions of the subject are neutral with one
exception. Section 2 summarizes F4's Scope paragraph as saying "that the
target settles the second exactly and answers the first only in an asymptotic
form" and adds "The claim under F4 includes both sentences". The paragraph
opens with a third claim, "Full for the erdosproblems.com wording", which the
summary leaves out. The table of section 2 still puts the whole Scope
paragraph in F4's reading, and the reviewer attacked the omitted sentence, so
the narrowing did not steer the review; it is recorded under "Assignment
defects".

**Facts stated about the subject.** The grader found none that is wrong. The
tasks' files declare `Bounty.target` with `fcTypeOfName%`, negated for F1;
the four manifests name `repository_commit`
`8432eac998110a563e03df65a28c117e97c8c142`; formal-conjectures at `7d1a8c99…`
pins `leanprover/lean4:v4.33.1`, Mathlib `0df444a3…` and Batteries
`4488d40d…`; the audit patch touches none of the files the statements reach;
and the port diff writes Mathlib `d13f23b7…`, Batteries `f2effa3d…` and
`v4.34.1`. One statement is accurate but misplaces the cause. Section 2 says
the replay was "built with the option `weak.google.answer` set to
`"always_true"`". The port diff sets no such option. What fixes the answer
marker in the replay is that the port deletes the library
`FormalConjecturesAnswerPostpone` from `lakefile.toml`, so the problem modules
build with the option's registered default, `alwaysTrue`. The effect is the
same.

## The extraction

**Method.** For each of the eight files the grader split the text at the cut
markers and searched the full page at the commit for each kept segment, in
order. Every kept segment occurs verbatim and in order in its page. So each
file is its page's text with nothing changed except the marked removals, and
nothing was added except the marker lines, as `index.txt` says.

**What the cuts removed.** On the four claim pages: frontmatter (name,
authors, status, claim and scope fields, links, dates), the words of titles
and descriptions on certification, the accounts of the proofs and
constructions, authorship and Claimant paragraphs, forum Submission notes,
Acceptance and certification paragraphs, Depends-on and Formalization
paragraphs, replay-record links, and, on F1's page, a paragraph on a
consequence for Problem 97 that another claim page carries. On the four
problem pages: frontmatter, navigation, and everything after the Statement
and Formulation: the Status, Source, References and Formalization paragraphs,
the Current assessment, and for Problem 1062 a section "The accepted proof";
and in Problem 416's Formulation, one sentence on the standing of a claim on
the second question. Each marker's stated reason fits what it removed, with
the exceptions below.

**Cut text that carried a claim about the subject.**

1. F1's "Formal statement" section lost, inside a cut marked as
   verification-record text, the sentence "the statement file at the
   formal-conjectures commit of 2026-09-18 reads the same". That is a claim
   about the formal statement, not about verification. It was outside F1's
   claim as section 2 defines it (the reading is the section "as the
   extraction file gives" it), so no verdict needed it. The grader checked it:
   `FormalConjectures/ErdosProblems/96.lean` at `6fbb54f2…` differs from
   `7d1a8c99…` only by the module-system lines (`module`, `public import`,
   `@[expose] public section`), and `unitDistNum`, `ConvexIndep`, the `ℝ²`
   notation and `Answer.lean` are unchanged there. The sentence is true.
2. The four problem pages' Formalization paragraphs describe the formal
   statements (for Problem 653, the self-distance in the count and the change
   of 2 September 2026). They fall outside the four claims as defined, which
   take the question from the Statement and Formulation only, so no verdict
   needed them. They are not covered by this grade.
3. Problem 1062's section "The accepted proof" is a mathematical section,
   which `docs/verification.md` item 3 lets a problem page's cut carry. Its
   removal left the claim page's sentence "The problem page states the
   formula, the series and the proof's four steps in full" without its
   referent in the extraction. The assignment puts the formula and the series
   outside the review, so no verdict needed the section; the sentence stays
   unreviewed.
4. F4's cut Acceptance paragraph said that `ForkFree` with `Nat.findGreatest`
   defines exactly the Statement's $f(n)$. The reviewer established that
   independently, so its absence cost nothing.

None of the cut text was needed for a verdict the report gives.

**Kept text a reviewer should not have had.** Some kept sentences carry
verification or acceptance words: F2's "the proof file proves this equality"
and "in the replay"; F4's "The accepted formal statement" and "The replayed
target"; F3's naming of the record's authors and its link to a library card.
Explicit assumption 2 tells the reviewer to read "replay", "replayed" and
"accepted" as adding nothing, and the report treats them so. They are minor,
neutralized, and the report draws nothing from them. No kept text reports a
verifier's ruling on the statements.

## Assignment defects

**Disclosed by the report.**

1. *No route to locate formal-conjectures files.* Section 3.3 gave a tree
   listing for Mathlib only, so the reviewer read the root modules
   `FormalConjecturesUtil.lean` and `FormalConjecturesForMathlib.lean`, which
   lie outside the two folders that section 3.3 names, and fetched
   `Geometry/Euclidean.lean`, which no statement reaches. Ruling: a real
   defect of the assignment. The handling was sound: the files are public
   source at the pinned commit, they hold import lists and one notation file,
   and none carries text about the subject or about who checked it. No verdict
   is left unsupported.
2. *The answer option in the tasks' own tree is not settled by the allowed
   material.* Ruling: a real gap, and the report's handling (judge in the
   replay tree, as section 3.2 directs, and record the limitation) was sound.
   The grader resolved it further. At `v4.33.1`, Lake finds a module's library
   with `Package.findModule?`, `src/lake/Lake/Config/Module.lean` lines 58–59
   (Lean 4, Apache License 2.0):

   ```lean
   public def Package.findModule? (mod : Name) (self : Package) : Option Module :=
     self.leanLibs.findSomeRev? (·.findModule? mod)
   ```

   `leanLibs` lists the libraries in declaration order
   (`Config/LeanLib.lean` line 20 and `Package.configTargets` in
   `Config/ConfigTarget.lean`), and `findSomeRev?` searches from the end. So
   in the unported `lakefile.toml`, where `FormalConjecturesAnswerPostpone`
   (lines 64–77) is declared after `FormalConjectures` with the same glob, a
   problem module that the challenge imports resolves to the postpone library,
   whose options include (formal-conjectures, Apache License 2.0):

   ```toml
   weak.google.answer = "postpone"
   ```

   Unless the task's build overrides that option, `answer(sorry)` there
   elaborates to an annotated `sorry`, not `True`. The grader did not trace
   the build path a task uses or any command-line override, so this is a
   strong indication, not a proof. It does not touch the verdicts, which the
   assignment fixes in the replay environment, where the postpone library is
   deleted. It does bear on the pages' sentences that credit the *task* with
   an answer set to true (see "Rulings on the report's findings and limits").
   The manifests' `answer_policy: {}` and `classification: DIRECT_PROP` are
   consistent with a task type that has no answer slot, but they do not
   settle the question either.

The report's statement that no consumed ledger row was omitted is correct.

**Not disclosed by the report.**

3. *The extraction's cut of problem pages is narrower than item 3 allows*: it
   removed Problem 1062's mathematical section and all four Formalization
   paragraphs (see "The extraction", points 2 and 3). The reviewer could not
   see the content of these cuts. It did note that the F4 sentence about the
   problem page refers to cut text. Ruling: a defect of the extraction;
   immaterial to the four verdicts as defined.
4. *A cut inside F1's "Formal statement" section removed a formal-statement
   sentence under a verification-record reason* (see "The extraction",
   point 1). Ruling: a defect of the marker's reason; the sentence was outside
   the claim and the grader found it true.
5. *Section 2's summary of the F4 Scope paragraph omits its first sentence.*
   Ruling: a defect of neutrality, cured by the table's definition of the
   reading and by the reviewer's own attack on that sentence.
6. *Section 3.3 did not clearly allow Lake's source*, which item 2 needs.
   Lake is in the Lean repository, but section 3.3 allows "Lean's core
   library". Ruling: part of defect 2; resolved by the grader as above.

## Contract, part by part

**The review as a whole.**

- *Subject block.* Present and complete: reviewer by role and independence
  facts, model disclosed, UTC date, the eight paths with the freeze time, the
  extraction by path, claim scope and conventions, external revisions as the
  assignment names them, and a statement that no code or computation is used.
  No corpus commit id or per-file hash is named.
- *Independence section.* Present and complete: separation from authorship,
  material allowed and material actually read (with line ranges where read
  partly), that the frozen subject was read only through the extraction, the
  git commands run, and the one exposure. It records facts, not a transcript.
- *Shared definitions.* "How each target's type is fixed" unfolds the
  elaborator, the answer marker, the patch, the port and every definition the
  statements reach, with file, line and revision at both Mathlib revisions.
  Every line reference the grader checked is right (Answer.lean 66–69, 117,
  136–139; TaskSupport 8–10, 54–60; Metric 31, 51–52; 2d 31, 77–78, 217–218;
  lakefile 50–77; Mathlib Asymptotics 73/85/169 and 91/103/187, Find 165/169,
  Totient 39, 45 and 38, 44, Irrational 37, Hull 46, PiL2 114/113, Sym 41,
  `SupSet ℕ` 33–34; Core `Iff` 188).
- *Lean quotations and licenses.* Each formal-conjectures and Mathlib
  quotation is exact and names the Apache License 2.0; from conjectures-tasks
  the report quotes one target line and states the rest in words; from the
  validator it quotes nothing.
- *Premises common to all four claims.* Present: no consumed corpus claim,
  the two explicit assumptions, what was taken from the assignment unchecked,
  and the external interfaces with reading depth.

**Each claim (F1 to F4).** For each claim the report has, under its own
heading:

- *Restatement*: present; quotes the declaration and the definitions it
  reaches, gives the replay form, and restates it in words with every
  quantifier and boundary case (n = 0, x < 1, junk values).
- *Checklist*: present; an explicit verdict with a reason on all ten Erdos
  items, all seven shared canonical failure modes and all twelve named
  patterns. No item is silent. The two neighbouring disciplines do not apply
  to a statement comparison, and the report rightly does not count them.
- *Weakest steps*: present; three rederived steps per claim in the
  reviewer's own words, each tied to the surrounding argument.
- *Strongest attack*: present; one or two real attacks per claim, each
  explained with the reason it failed.
- *Premises*: present; no consumed claim, interfaces with reading depth, and
  a pointer to the common assumptions. The batch order is recorded as not
  needed, which is right since no claim of the batch cites another.
- *Verdict and limitations*: present; the verdict is written in full
  (**refutation-failed**) with its limitations.

The fidelity form of section 4.5 is met: the report names the source
versions and the modules read, unfolds the definitions, compares objects,
quantifiers, hypotheses, conventions, constants, exceptional cases and
conclusions, and keeps partial coverage (F3, F4) explicit. Every contract
part is present and does what the contract asks.

## Independence and exposure ruling

The reviewer is independent on the record: a fresh context given only the
assignment, no part in writing the subject, and no reading of the pages
themselves or of any record about who checked the statements.

The one disclosed exposure is the two agent-instruction files that the
environment loaded. By the content test, nothing in the report could only
have come from them: every fact the report uses traces to the extraction, the
rule pages or the pinned public sources (its one outside name, Ford, comes
from `erdos_416.variants.Ford` in the allowed `416.lean`; Lebensold and Davis
come from the kept text). No attack's direction and no verdict's strength
follows them, since they say nothing about these claims. Ruling: the exposure
is immaterial.

The reviewer's reading of two root modules and `Geometry/Euclidean.lean`
outside the letter of section 3.3 (defect 1) is public source of the pinned
commit with no text about the subject. Ruling: immaterial.

## The grader's own finding

### Shared facts

- *The elaborator.* `constantType` in the validator's `lean/TaskSupport.lean`
  (lines 8–10) returns the named constant's stored type, and the
  `fcTypeOfName%` elaborator (lines 54–60) returns it unchanged. Each target
  is that stored type, negated for F1 (`Challenge.lean` line 6 of each task).
- *The answer marker.* In `Answer.lean` at `7d1a8c99…` (Apache License 2.0)
  the option `google.answer` defaults to `.alwaysTrue` (lines 66–69). In that
  mode `answer(sorry)` with expected type `Prop` returns `.const `True []`
  with no annotation (lines 136–139). The marker in `erdos_96`, `erdos_653`
  and `erdos_1062.parts.ii` is an argument of `Iff`, whose binders are `Prop`
  (`structure Iff (a b : Prop) : Prop`, `src/Init/Core.lean` line 188 at both
  tags). `erdos_416.parts.i` has no marker. Like the reviewer, the grader did
  not trace Lean's syntax equality in `a == (← `(term| sorry))`; explicit
  assumption 1 excludes the alternative, since a `sorry` left in the type
  could not be discharged.
- *The patch.* It touches only `1095.lean`, `1101.lean`, `137.lean`,
  `357.lean`, `913.lean`, `329.lean`, `891.lean` and
  `Subsets/FC100OpenSet1.lean`.
- *The port.* Of the files it changes, the statements reach only
  `Data/Sym/Sym2.lean`, where it deletes two simp lemmas. The only definition
  it deletes is `maxPrimeFac`, which no statement reaches. It moves the pins,
  and it deletes the postpone library from `lakefile.toml`, which is what
  makes the answer marker `True` in the replay (see defect 2).
- *Mathlib and core.* The definitions the statements reach have identical
  text at `d13f23b7…` and `0df444a3…`: `IsBigOWith`, `IsBigO`, `IsLittleO`,
  `sSup` on `ℕ` (least upper bound if bounded, else `0`), `Nat.findGreatest`,
  `Nat.totient` and `totient_zero`, `Irrational`, `convexHull`,
  `EuclideanSpace` as `PiLp 2`, and `Finset.sym2`.

### F1: Problem 96

The target in the replay is `¬ (True ↔ U =O[atTop] (fun n => (n : ℝ)))`,
with `U n` the cast of `maxConvexUnitDistances n`, `sSup` of the unit-pair
counts `unitDistNum` over `n`-element `Finset`s of `ℝ²` with `ConvexIndep`.
This is equivalent to "`U(n)` is not `O(n)`". The grader confirms the
report's account: `ConvexIndep` (`2d.lean` lines 77–78) is "no point in the
convex hull of the others"; `unitDistNum` (`Metric.lean` line 31) counts the
elements of `s.sym2` at distance 1, and a diagonal element has distance 0, so
it counts unordered pairs of distinct points; the set under `sSup` is bounded
by `n.choose 2` and nonempty, so `U(n)` is a true maximum; and `dist` on
`EuclideanSpace ℝ (Fin 2)` is Euclidean. The claim page's Formal statement
and its gloss are right, and "so the negation the file proves is the answer
no to the problem's Statement" follows. The Claim section's consequence chain
(Theorem 1.1 as restated gives, for every real $C$ and threshold, a convex set
with more than $C$ unit pairs per point, hence not $O(n)$) is valid, taking
$d>\max(2,4C)$ with $N_d$ above the threshold.

*Attacks the report did not make.* (a) That the later statement differs: the
grader compared `96.lean` and its definitions at `6fbb54f2…`; the statement
and every definition it reaches are unchanged, so the cut sentence that it
"reads the same" is true. (b) That the target is trivially provable by a junk
value: it would need `U` to be unbounded per point for a degenerate reason;
`U(n)` is a bounded maximum over sets of distinct points counting each
unordered pair once, so no junk value inflates it, and the target says
exactly that the maximum is superlinear. (c) That `¬(True ↔ P)` is not `¬P`
for the `=O` used: `IsBigO` is `∃ c, ∀ᶠ n, ‖U n‖ ≤ c‖n‖`, and on `ℕ` with
nonnegative values its negation is "for every `c`, `U(n) > c·n` infinitely
often", which is "not $O(n)$". All three fail.

Finding: the target says what the reading says and is the answer no to the
Statement. Verdict: **refutation-failed**.

### F2: Problem 653

The target in the replay is `True ↔ ∃ o : ℕ → ℝ, o =o[atTop] 1 ∧ ∀ᶠ n in
atTop, (1 - o n) * n ≤ maximalDistinctDistancesFrom n`. The grader confirms:
`maximalDistinctDistancesFrom n` (`2d.lean` lines 217–218) is `sSup` of the
number of distinct values of `distinctDistancesFrom X` over `X`, over
`n`-element `X`; `distinctDistancesFrom X x` (`Metric.lean` lines 51–52) is
the number of distinct distances from `x` to the points of `X`, including
`0`, so it is $R(x)+1$; the shift is injective, so the number of distinct
values is that of the $R(x_i)$; the set is bounded by `n` and nonempty, so the
`sSup` is a maximum; and the `o`-form is equivalent to "for every
$\delta>0$, $g(n)\ge(1-\delta)n$ eventually", which is the Statement's
$g(n)\ge(1-o(1))n$. The casts are as intended: `o n : ℝ` makes the left side
real, so `n` and the right side are cast to `ℝ`. At `6fbb54f2…` the count is
`#((points.erase pt).image fun x => dist x pt)` (`Metric.lean` lines 61–62),
which is $R(x)$; `653.lean` (lines 38–39) and `maximalDistinctDistancesFrom`
(`2d.lean` lines 211–212) have the same text; so the two statements are
equivalent, as the page says.

*Attacks the report did not make.* (a) That the target holds trivially
because the maximum is always `n`: it is not a definitional fact, since
`maximalDistinctDistancesFrom n = n` needs a set whose `n` counts are all
distinct, and nothing in the definitions supplies one; the target is a real
asymptotic lower bound. (b) That `o =o[atTop] (1 : ℕ → ℝ)` is weaker than
$o(n)\to0$: `IsLittleO` against the constant function 1 is, for every
`c > 0`, `|o n| ≤ c` eventually, which is exactly $o(n)\to0$. (c) That the
port's claim to touch "neither this file nor the definitions it reaches"
hides a change: it is literally true of the files, but the port's deletion of
the postpone library is what fixes the answer to `True` in the replay (see
"Disagreements"). That bears on the task's tree, not on the target as judged.

Finding: the target says what the Claim section and "The formal statement"
section say, it is the answer yes to the Statement, and the page describes
the definition and its change between the two commits rightly. Distinct
points are implicit in "clause for clause"; since the Lean class is the
smaller one and the answer is an existence, the answer yes transfers to any
reading that allows coincident points. Verdict: **refutation-failed**.

### F3: Problem 416, first question

The target, with no answer marker, is `Tendsto (fun x => V (2 * x) / V x)
atTop (𝓝 2)` over real `x`, where `V x` (`416.lean` lines 31–33) is the
number of `n` in `Finset.Icc 1 ⌊x⌋₊` with `∃ m, m.totient = n`. The grader
confirms: `Nat.floor` makes `V x = 0` for `x < 1`, which does not affect a
limit at `+∞`; `n` starts at 1, so the value `0 = φ(0)` is excluded, as the
page says; the limit is along real `x`, as the Formulation says, and the
integer version follows by restriction. The Covers paragraph holds: the
scales $2^j$ for every integer $j$ follow by iteration (using $V(x)\ge1$ for
$x\ge1$); the report's witness $W(x)=2^{\lfloor\log_2x\rfloor}$ shows that
no scale $c>0$ outside the powers of 2 follows from the scale-2 limit alone,
even for a nondecreasing integer-valued function; and the target says nothing
about an asymptotic formula, so the second question is untouched. The
Formulation's sentence that `erdos_416.parts.ii` is satisfied by `f = V` is
right (lines 48–50: `V x / V x = 1` for `x ≥ 1`).

*Attacks the report did not make.* (a) That the target is the variant for
every scale rather than the first question: it fixes the scale at `2 * x`,
exactly the question. (b) That `V` is a real-valued `abbrev` whose cast
changes the count: `V` returns the `ℕ` cardinality cast to `ℝ`, so the
quotient is the quotient of counts. (c) That "no other scale follows" fails
at $c=0$ or $c<0$: at $c=0$ the limit $0$ holds trivially and equals $c$, so
the sentence is false there read literally; the report found this too, and
reads the sentence, as its context does, for dilations $c>0$. The grader
agrees that reading is the evident one and finds no refutation.

Finding: the target is the yes answer to the first question, and to that one
only; the Covers sentences hold for scales $c>0$. Verdict:
**refutation-failed**.

### F4: Problem 1062

The target in the replay is `(∃ l, Tendsto (fun n => (f n : ℝ) / n) atTop
(𝓝 l) ∧ Irrational l) ↔ True`. The grader confirms: `ForkFree A`
(`1062.lean` lines 32–33) fails exactly when some `a ∈ A` divides two
distinct other elements, the Statement's condition; `f n` (lines 37–39) is
`Nat.findGreatest` over `k ≤ n` of "some fork-free `A ⊆ Set.Icc 1 n` has
`ncard = k`"; `P 0` holds with `A = ∅` and every such `A` has at most `n`
elements, so `f n` is the true maximum and `ncard` sees only finite sets; and
limits in `ℝ` are unique, so the target is "the limit exists and is
irrational". It settles the second question exactly, and it gives the first
only as $f(n)=(l+o(1))n$ with $l$ irrational and otherwise undetermined.

*Attacks the report did not make.* (a) That the formal statement covers the
first question: formal-conjectures itself leaves it unformalized, line 41
(Apache License 2.0):

```lean
-- TODO: Add erdos_1062.parts.i: How large can $f(n)$ be?
```

so nothing in the formal development answers "how large" beyond what
`parts.ii` implies. (b) That the known bounds supply the value of $l$: the
only proved bound in the file is `erdos_1062.variants.lower_bound`
($\lceil 2n/3\rceil\le f(n)$); `lebensold_bounds` is a `sorry` statement; so
within the formal development $l\in[2/3,1]$, and with Lebensold's bracket
from the literature $l\in[0.6725,0.6736]$. Neither is a determination.

These attacks, with the report's strongest one, refute two phrases of the
Scope paragraph read as claims about the target. "Full for the
erdosproblems.com wording, which asks how large $f(n)$ can be and whether
$\lim f(n)/n$ is irrational" presents both questions as answered, and "a
determination of the size in asymptotic form" says the size is determined.
The target determines neither the value of $l$ nor a rate; the size is
determined only if the record's exact formula and series are counted, and
those are theorems the assignment puts outside this review. The paragraph's
middle sentences ("The replayed target asserts that $f(n)/n$ converges to an
irrational limit. It settles the second question exactly: the limit exists
and is irrational. It answers the first question only in asymptotic form,
$f(n)=(l+o(1))n$ for that irrational $l$, with no bound on the error term.")
are exactly right.

Finding: the target says what the Claim section's formal-statement sentence
and the Scope paragraph's middle sentences say, and is the yes answer to the
second question with the first answered only in that asymptotic form. The
Scope paragraph's first sentence and its claim-value phrase overstate what
the target gives. Verdict: **refutation-failed** for the claim with the
correction under "Grade"; without it, the two phrases are not supported by
the target, and this grade does not accept them.

## Rulings on the report's findings and limits

1. *Answer option in the tasks' own tree not established (F1, F2, F4;
   defect 2).* Upheld, and sharpened: Lake's lookup points to the postpone
   library in the unported tree (see "Assignment defects"). No verdict
   depends on it.
2. *F1: "the task fixed ... with its open answer set to true" credits the
   task with what the build option does.* Upheld. The sentence is part of
   F1's reading (the Formal statement section). The claim the assignment
   defines concerns the target in the replay environment, where the answer is
   `True`, so the claim stands. The attribution to the task is not accepted
   by this grade. The same holds for F2's "with its open answer fixed to true"
   and F4's "with its open answer fixed to true". A wording that says "in the
   corpus's replay" would make each sentence accurate; the grade recommends
   it but does not require it.
3. *F1: Theorem 1.1, the explicit sizes and the literature bounds are outside
   review.* Upheld. These sentences are part of the reading (Claim section),
   but the assignment takes the record's theorems out of the claim; the grade
   accepts only the consequence chain from them, as an implication. The
   arithmetic consistency with $n\log_2n+4n$ is right; the attributions to
   Aggarwal and to Edelsbrunner and Hajnal stay unchecked.
4. *F2: "clause for clause" leaves distinct points implicit.* Upheld as a
   note; harmless, since the yes answer transfers. No correction needed.
5. *F2: the commit dates and "the proof file proves this equality" are
   outside the read set.* Upheld. They are part of the reading but say
   nothing about what the statement says; they stay author-recorded. The
   grader could not check the dates either, since commit history is
   excluded. What the dates are attached to, the content at each commit, the
   grader checked and found right.
6. *F2: the later commit's Mathlib pin was not read.* Upheld as a minor
   limit. The equivalence turns on formal-conjectures text and on `dist`,
   `Finset.image`, `Finset.erase` and cardinality, whose meanings do not
   depend on that pin in any way that could separate the two counts.
7. *F3: "no other scale follows" is true as non-entailment for $c>0$.*
   Upheld. Read literally it fails at $c=0$; that reading is not the
   sentence's evident meaning, so no correction is required. "for any $c>0$
   that is not an integer power of $2$" would remove the ambiguity.
8. *F3: the line count, the write-up's authors and date, and the account of
   the proof are outside the read set.* Upheld; not part of the statement.
9. *F4 finding: "Full" is not supported by the target.* Upheld, with a
   stronger consequence than the report draws: the phrase, and the
   claim-value phrase "a determination of the size in asymptotic form", are
   sentences of F4's reading that the target does not support. The accepted
   verdict depends on the correction under "Grade".
10. *F4: the curator's remark of 4 May 2026 is not checked.* Upheld. It is a
    characterization of an outside source that both the reviewer and the
    grader were barred from reading. It stays unchecked and is not part of
    what this grade accepts.
11. *F4: the formula, the series and the problem page's account are outside
    review.* Upheld. These Claim-section sentences ("The same file proves on
    the way an exact closed formula ...", the series value inside
    Lebensold's bracket, the finiteness theorem, "The problem page states the
    formula, the series and the proof's four steps in full") are part of the
    reading, but the assignment takes the record's theorems out of the claim.
    The grade accepts none of them. The arithmetic
    $0.6729656511994\ldots\in[0.6725,0.6736]$ is right.
12. *Shared: the syntax equality in the answer elaborator was not traced.*
    Upheld as a limit; the fallback through explicit assumption 1 is sound
    under that assumption.
13. *Problem 416's Formulation, its source citations (Er74b p. 201, Er79e
    p. 80, ErGr80 p. 82).* The report gives these no verdict. They describe
    how the second question is read, not the formal statement of the first,
    so they are outside F3's claim; they stay unchecked.

## Disagreements with the report

1. **F4's Scope paragraph.** The report holds that "Full for the
   erdosproblems.com wording" is a finding about a label that does not affect
   the verdict, because the same paragraph says "only in asymptotic form".
   The grader disagrees on the consequence. The assignment puts the whole
   Scope paragraph in F4's reading, and its first sentence, with the phrase
   "a determination of the size in asymptotic form", says more than the
   target gives. The grader accepts **refutation-failed** for F4 only with
   the correction under "Grade". The report also does not address the
   claim-value phrase.
2. **The answer option in the tasks' own tree.** The report leaves it open.
   The grader finds that Lake at `v4.33.1` resolves a problem module to the
   last declared matching library, the postpone one, so in the unported tree
   the answer marker would likely not be `True`. The pages' sentences that
   credit the task with an answer set to true are therefore not established
   for Conjectures.io's own build.
3. **F2's sentence on the patch and the port.** The report calls it right
   for the formal-conjectures files. It is literally right, but the port's
   deletion of the postpone library is what makes the answer `True` in the
   replay, so "a port that touch[es] neither this file nor the definitions it
   reaches" omits the one port change that bears on the target's type.
4. **Assignment defects.** The report lists two. The grader adds four: the
   narrow cut of the problem pages, the misdescribed cut inside F1's Formal
   statement section, the incomplete summary of F4's Scope paragraph, and the
   unclear permission for Lake's source. None leaves a verdict unsupported.

The grader agrees with the report's account of every target's type, every
definition, every line reference checked, and every attack the report says
failed.

## Grade

- **F1, Problem 96.** Report: **pass**. Verdict accepted:
  **refutation-failed**. The pass depends on no page correction.
- **F2, Problem 653.** Report: **pass**. Verdict accepted:
  **refutation-failed**. The pass depends on no page correction.
- **F3, Problem 416, first question only.** Report: **pass**. Verdict
  accepted: **refutation-failed**. The pass depends on no page correction.
- **F4, Problem 1062.** Report: **pass**. Verdict accepted:
  **refutation-failed**, conditional on this correction to the Scope
  paragraph of
  `wiki/problems/integer_sequences/E1062/claims/2026_09_21_jenw1n.md`.

  Change the sentence

  > Full for the erdosproblems.com wording, which asks how large $f(n)$ can
  > be and whether $\lim f(n)/n$ is irrational.

  to

  > Full for the erdosproblems.com wording, which asks how large $f(n)$ can
  > be and whether $\lim f(n)/n$ is irrational, on the reading that the
  > asymptotic form $f(n)=(l+o(1))n$ answers the first question; the replayed
  > target does not give the value of $l$.

  and change the words

  > a yes to the irrationality question together with a determination of the
  > size in asymptotic form;

  to

  > a yes to the irrationality question together with the asymptotic form
  > $f(n)=(l+o(1))n$, with $l$ irrational and not otherwise determined by the
  > target;

  Until the correction is made and disclosed on the page, this grade accepts
  F4's verdict for the target's account in the Scope paragraph's middle
  sentences and in the Claim section's formal-statement sentence, and not for
  the two phrases above.

These are grades of a whole-statement fidelity review of external Lean
statements. Under `docs/anatomy.md` "Tiers", such a review confers no tier
on a repository claim, and this grade asserts none.

## Accepted judgment

For **F1**, the grade accepts that the Lean target of the Problem 96 task, as
the corpus's replay environment elaborates it, says that the maximum number
of unit-distance pairs among $n$ points of the plane in strictly convex
position is not $O(n)$; that this is what the claim page's Formal statement
section says; and that it is the answer no to the problem's Statement.

For **F2**, it accepts that the target of the Problem 653 task says that the
maximum number $g(n)$ of distinct values of the per-point distinct-distance
counts satisfies $g(n)\ge(1-o(1))n$; that the page describes the count's
self-distance and its change at the later formal-conjectures commit rightly;
and that this is the answer yes to the Statement.

For **F3**, it accepts that the target of the Problem 416 task says that
$V(2x)/V(x)\to2$ as real $x\to\infty$, with $V(x)$ the number of totient
values in $[1,x]$; that this is the yes answer to the first question and to
no other; and that the Covers sentences hold for scales $c>0$.

For **F4**, it accepts that the target of the Problem 1062 task says that
$f(n)/n$ converges to an irrational limit, with $f(n)$ the largest size of a
subset of $\{1,\ldots,n\}$ in which no element divides two others; that this
settles the second question exactly; and that it answers the first only as
$f(n)=(l+o(1))n$ with $l$ not determined. It accepts the Scope paragraph's
first sentence and claim-value phrase only in the corrected form given under
"Grade".

What the grade does not cover: it concerns statements only. It does not say
that any theorem is proved, and it assesses no build, kernel check or axiom
report; the replay and its result are explicit assumption 1, not checked
here. It does not cover the records' other theorems (Theorem 1.1 and its
sizes for F1, the exact formula and the series for F4), the problem pages'
Formalization paragraphs and later sections, the characterizations of outside
sources (the literature bounds, the curator's remark, the write-ups' authors
and dates), the dates of formal-conjectures commits, or whether
Conjectures.io's own build of each task, in the unported tree, sets the
answer to true.
