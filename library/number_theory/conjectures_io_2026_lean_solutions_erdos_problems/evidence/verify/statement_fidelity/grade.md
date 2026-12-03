---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/grade
title: "Grade: statement-fidelity review of Problems 156, 12 and 1068"
desc: |
  Pass for the report on each of the four claims. The verdict accepted is
  refutation-failed for the Problem 156 target, the Problem 12 target and the
  uniform form; for the Problem 1068 target it is refuted-as-stated at one
  sentence of the claim page as reviewed, and refutation-failed with the
  correction given here. The three defects of the assignment are resolved.
created: 2026-11-29T05:11:33Z
updated: 2026-11-29T05:11:33Z
---

# Grade: statement-fidelity review of Problems 156, 12 and 1068

***

## Subject and independence

**Grader.** A grader in a fresh context, given only its grading task. The
grader took no part in writing the reviewed pages, the report, the assignment
or the extraction, and had not seen the context in which any of them was
written. It worked in isolation, contacted no one, built nothing and ran no
Lean. Model: Claude Opus 5.5, the same model the reviewer discloses; the rules
require a distinct grader, not a distinct model.

**Date of examination.** 2026-11-29 (UTC).

**What was graded.**

- The report:
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/review.md`.
- The assignment it answers:
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity/assignment.md`.
- The frozen extraction it read: the eight files `index.txt` and
  `01_e0156_claim.txt` to `07_e1068_problem.txt` of
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity/extraction/`.

**Reviewed subject.** The text of these seven pages as they stood at the
corpus commit of 2026-11-29T04:14:09Z:

- `wiki/problems/additive_bases/E0156/claims/2026_11_03_howe_huffman_kohlmeyer_kruer.md`
- `wiki/problems/additive_bases/E0156/_index.md`
- `wiki/problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer.md`
- `wiki/problems/integer_sequences/E0012/_index.md`
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e0012_86e606de.md`
  (the Lean text of the uniform form only)
- `wiki/problems/set_theory/E1068/claims/2026_11_15_howe_huffman_kohlmeyer_kruer.md`
- `wiki/problems/set_theory/E1068/_index.md`

**Rules graded by.** `docs/verification.md` in full,
`docs/lean_authoring.md` section "Statement fidelity and validation" and
`docs/anatomy.md` section "Tiers", each read at the commit of
2026-11-29T04:14:09Z.

**External revisions** (as the assignment's section 3.2 names them, plus the
ones the defects needed):

- formal-conjectures, <https://github.com/google-deepmind/formal-conjectures>,
  commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa`.
- The audit patch `tiers/tier-1/formal-conjectures-audit-fixes.patch` of
  <https://github.com/conjectures-io/conjectures-tasks> at
  `78b724408bb5d5a0600441bcc4851273447e7d3c` (F1) and
  `c175c9dea1a3348adeb16ee6cbc29f11e8541e2b` (F2, F4); the three task folders
  at the commits the assignment names.
- `lean/TaskSupport.lean` of
  <https://github.com/conjectures-io/conjectures-validator> at
  `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- Mathlib at `d13f23b723b8a846827a245b89c10fc7d3f11612` (replay),
  `0df444a360eaa60ab8c11dca51a86af692955474` (formal-conjectures' pin) and
  `065356127b1dc0016f66b7283ce0ce2c4055aa55` (the patched tree's pin, D3).
- Batteries, <https://github.com/leanprover-community/batteries>, at
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2` (the replay tree's pin, from the
  port diffs' `lake-manifest.json`), `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d`
  (formal-conjectures' pin) and `ed9b316aabe389fec1ef43c3326ab48c7e59be42`
  (the patched tree's pin), for D2.
- Lean core at tag `v4.34.1` of <https://github.com/leanprover/lean4>.
- The corpus port diffs
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_4b69a7dc.diff`
  and `.../ports/fc_17acb876.diff`, read from the working tree.

The grader's exposures are recorded under "Independence and exposure ruling".

## The assignment

**The seven items.** The assignment meets each item of `docs/verification.md`
"Independence and the assignment".

1. Refutation charge: section 1 charges the reviewer to refute, lists the
   failure kinds, and says agreement is not the goal.
2. Claims, convention and ledger rows: section 2 states each claim, fixes the
   reading and the question, adopts the extraction's conventions, and derives
   "none" for consumed ledger rows from the frozen bytes, with an instruction
   to disclose an omission.
3. Exact subject: section 3.1 names the seven paths, the freeze time and the
   extraction path, and forbids extracting from the repository. The commit is
   named by its time, not its id, as a tracked record must; the id reached
   the reviewer outside the file (the report does not say how), which is
   immaterial because every rule text the review used is copied in the
   assignment.
4. Complete checklist and contract: sections 4.1 to 4.5. Compared
   mechanically with the rule pages at the commit, 4.1 equals "Report contract
   — void if any part is missing", 4.2 equals "Audit checklist — the canonical
   failure modes", 4.3 equals the Erdos "Whole-claim report", 4.4 equals the
   Erdos "Audit checklist", line for line, and 4.5 equals the first paragraph
   of `docs/lean_authoring.md` "Statement fidelity and validation". The three
   paragraphs of 4.6 are verbatim paragraphs of "Grading and claim standing"
   and "Durable reports and current standing". Nothing is shortened or
   changed.
5. Durable home and preservation: section 5.
6. Dependency standing: section 6 (none consumed).
7. Batch reproduction and second cycle: section 7 correctly finds neither
   applies to a reading-only review.

**Exclusions.** The assignment supplies no plans, advocacy, sibling verdicts
or acceptance text. It mentions that a corpus replay exists only to frame the
explicit assumption, without its result.

**Neutrality.** The descriptions of the subject are neutral, with one
exception of small weight. Section 2 says that `uniformCheck` is "written
with Mathlib's notions only". That is an unverified fact about the subject
that favours the face reading of the F3 type; it should have been stated as
an explicit assumption. It is immaterial here: under the review's assumption
that the theorem compiles, a root-level redefinition of a Mathlib name would
not compile (see F3 below), and the report records the point as an
assumption.

**Defects.** The three the report discloses (D1 to D3) are real; they are
resolved below.

## The extraction

The grader read the seven pages at the commit and compared each extraction
file with its page. In every file each kept line is the page's line, in
order, with no insertion; where a cut begins or ends inside a line (files 01,
03, 04 and 06, in the frontmatter descriptions) the kept part is an exact
prefix or suffix of the page's line. Every removal is marked. In a few places
one contiguous removal carries two marker lines, one per kind of text
removed; that is harmless.

What the cuts removed:

- **All seven:** frontmatter other than title and description (names,
  authors, status and claim fields, dates, identifiers, links) and navigation
  links.
- **Claim pages (01, 03, 06):** the description's sentences on the bounty
  site's verification and certification and on pending acceptance; the
  Argument or Construction sections; Authorship and tools; Depends on; the
  Standing paragraphs (the corpus rebuild and kernel replay, axioms, and a
  sentence that the target's type and reached definitions are identical to
  the task's statement); the reports of the bounty site's certification and
  review decision; the replay-record link; for 01 also the Submission note
  (the forum post and the manuscript's abstract).
- **Problem pages (02, 04, 07):** Status, Source, References, Formalization,
  Current assessment and all later sections. For 02 and 07 the Formalization
  paragraph is only a link. For 04 it describes the formal-conjectures
  declarations of all three parts at another formal-conjectures commit and
  the task's patched statement of the third part.
- **Receipt (05):** everything except the title and the Lean text: the
  record's identity, task, environment, command, build and replay result, the
  receipt's own statement check, and the sentence introducing the uniform
  form.

**Did a cut remove a claim about the subject that the review needed?** No.
Four cut passages do speak about the subject, and none was needed:

- The Standing paragraphs' sentence on type identity is verification-record
  text that item 3 places outside the subject; the review established the
  type from the sources.
- The receipt's sentence introducing the uniform form bears on the context
  in which `uniformCheck` is elaborated. It is verification-record text, and
  the same fact reached the reviewer through the assignment's section 2.
- The Problem 12 Formalization paragraph describes the formal statement. The
  claims are defined against the claim pages' readings and the problem pages'
  Statement and Formulation, so the review did not need it. Its sentences are
  not covered by this grade.
- The Problem 1068 claim page's Construction section concerns the proof,
  which is out of scope.

**Small over-retention.** Kept text includes "kernel-checked" in the Problem
1068 description and "which the replay reproduced" in the three claim pages'
formal-statement sections. These are verification words, not statement text.
The reviewer treated them as outside the comparison. Immaterial.

## Assignment defects

**D1 (the util path).** A defect. `FormalConjectures/Util/` does not exist at
`7d1a8c99…` (the grader's fetch of `FormalConjectures/Util/Answer.lean` also
returned 404). The utility library is the top-level `FormalConjecturesUtil/`
(`lakefile.toml` lines 39–41). The reviewer read the one file the item
evidently meant, `FormalConjecturesUtil/Answer.lean`, which decides what the
answer marker becomes. Sound handling. It is public source at the pinned
commit and carries no text about the records, so it exposed the reviewer to
nothing excluded. The grader read the same file and confirms the reviewer's
account. No verdict is left unsupported.

**D2 (Batteries outside the read set).** A defect: the statements reach two
notions that Batteries defines, and the assignment does not name Batteries.
The reviewer pinned their meanings indirectly through proof terms in allowed
files. That was reasonable but left the definitions unread. The grader read
them at the replay tree's Batteries pin, `f2effa3d…` (Apache License 2.0).

- `Batteries/Util/ExtendedBinder.lean` lines 44–55 define `∀ᵉ`: a list of
  parenthesised binders unfolds one at a time, and `∀ᵉ x pred, b` becomes
  the core form `∀ x pred, b`. Lean core `src/Init/BinderPredicates.lean`
  lines 48–52 expand that form to `∀ x, satisfies_binder_pred% x pred → b`,
  and lines 65–67 make `x ∈ s` the predicate. So
  `∀ᵉ (a ∈ A) (b ∈ A) (c ∈ A), P` is `∀ a, a ∈ A → ∀ b, b ∈ A → ∀ c, c ∈ A → P`.
- `Batteries/Data/List/Basic.lean` lines 537–539:

  ```lean
  /-- `Disjoint l₁ l₂` means that `l₁` and `l₂` have no elements in common. -/
  def Disjoint (l₁ l₂ : List α) : Prop :=
    ∀ ⦃a⦄, a ∈ l₁ → a ∈ l₂ → False
  ```

Both texts are identical at `4488d40d…` and `ed9b316a…` (the second at lines
543–545 of the first file's revision). The meanings are the ones the reviewer
pinned. No verdict is left unsupported.

**D3 (the patched tree's Mathlib).** A defect: the audit patch moves the tree
to Mathlib tag `v4.35.0-rc2` (manifest revision `065356127b…`, confirmed in
the port diffs' pre-image), which the assignment does not name. The reviewer
judged each statement in the replay environment, as the assignment directs.
Sound. The grader read the reached Mathlib definitions at `065356…`: the
files for big-O, `rpow`, `sInf` on ℕ, `atTop`, `HasSum`/`Summable`/`tsum`,
the summation filter, `induce`, `Set.Finite`/`Set.Infinite`,
`Set.Countable`, `Pairwise` and `Nontrivial` are byte-identical to
`d13f23b7…`. The files for walks, paths, colorings and `aleph` differ
elsewhere, but `Walk`, `support`, `IsPath`, `Coloring` and `aleph` read
identically. The grader also closed the reviewer's one open comparison:
`Set.Finite` and `Set.Infinite` at `0df444a3…` are in
`Mathlib/Data/Finite/Defs.lean` lines 185 and 205–206, with the same text. No
verdict is left unsupported.

## Contract, part by part

**Whole review.**

- *Subject block:* present and complete. It names role and independence
  facts, the seven paths and freeze time, the extraction path, the claim
  scope and convention table, the external revisions, and that no
  computation was used.
- *Independence section:* present and complete. It covers separation from
  authorship, the allowed and the actually read material with depth, that
  what was read is the frozen text, and three disclosed exposures. The report
  read `docs/verification.md` only in part and did not read
  `docs/anatomy.md` "Tiers"; the assignment permitted these reads and did not
  require them, and the contract and checklist it governs by are copied
  verbatim in the assignment. Not a defect.
- *Shared checklist:* present. A table gives a verdict for each of F1 to F4
  on all seven canonical failure modes and all twelve named patterns, with a
  reason for each "n/a". The two neighbouring disciplines are addressed.
- *Premises:* present. No consumed claim, so no standing to check; the
  explicit assumptions (A1, A2); the batch order (none needed); external
  interfaces P1–P17 with reading depth.
- *Verdicts:* present and written in full.

**Each claim, F1 to F4.** Each has a Restatement with every quantifier and
scope condition; a Checklist with an explicit verdict on all ten Erdos items
and a reason for each "not applicable"; three Weakest steps rederived in the
reviewer's words; a Strongest attack with two or three further attacks; a
Premises part; and a Verdict with limitations. Every part does what the
contract asks.

The checklist verdicts are sound, apart from the one disagreement under F4.
Two parts are thinner than they could be, and neither voids the report.

- Weakest step 1 of F1 and F4 shows that the marker becomes `True` from the
  branch of `Answer.lean`. It does not check the branch's syntax test, which
  the grader checked below.
- F3's Premises attributes the elaboration-context assumption to "the
  receipt". The extracted receipt states nothing of the kind; the source is
  the assignment's section 2.

## Independence and exposure ruling

**The reviewer's independence** stands. The report records a fresh context,
isolation, no contact, no build, and a read set inside the assignment's
permissions. D1 is the only read beyond the letter of the read set, and it is
the read the item evidently meant.

**Disclosed exposures**, by the content test of "Independence and the
assignment":

1. *Automatically loaded instruction files* (the organisation's and the
   corpus's agent instructions). They carry general rules and say nothing
   about Problems 12, 156 or 1068, the records or any verdict. Nothing in the
   report could only have come from them. Immaterial.
2. *Docstrings and attributes of the allowed `12.lean`* (formal proofs of
   parts i and ii by a prover agent) and the patch's `question` attribute.
   This is allowed material about other parts. No attack or verdict on the
   third part follows it. Immaterial.
3. *Fragments of unrelated problem files* (`111.lean`, `1101.lean`,
   `1176.lean`) and pull-request numbers in patch search output. Nothing in
   the report follows them. Immaterial.

The grader also tested the report for undisclosed exposure. The F3 sentence
"as the receipt states" could suggest that the reviewer saw the cut receipt
text. It does not pass the content test as contamination: the fact it carries
is supplied by the assignment's section 2, and the extracted receipt states
nothing more. The grader rules it a misattribution, not an exposure. Nothing
else in the report goes beyond the extraction, the assignment and the allowed
sources. The direction and strength of the attacks follow the assignment's
charge.

**The grader's own exposures**, disclosed:

- The same two instruction files reached the grader's context automatically.
  They carry general rules only.
- For the extraction check the grader read the seven full pages at the
  commit. That exposed it to their standing, replay and certification text,
  including the bounty site's review decisions on statement faithfulness,
  the corpus replay's statement checks, the receipt's account of how
  `uniformCheck` was compiled, and the claim pages' proof accounts. None of
  it is used in the grader's finding below; every fact the finding relies on
  is cited to a public source at a pinned revision or to the extraction.
- The grader listed the folder
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/`
  once to check where the grade would go. Its task forbade listing the
  working tree. The listing showed only `review.md`. Immaterial.
- The audit-patch searches showed fragments of unrelated problem files and of
  a `FullOldProblems.lean` added to a separate library. None is imported by
  the three problem modules.

## The grader's own finding

### Shared facts

**The elaborator.** `lean/TaskSupport.lean` (conjectures-validator
`bc4e1f7d…`) declares the term syntax `fcTypeOfName%` at line 54 and
elaborates it at lines 56–60 by `constantType`, whose header line is:

```lean
def constantType (source : TSyntax `str) : TermElabM Expr := do
```

It returns the named constant's stored type unchanged, ignoring the expected
type. So each target's type is the declaration's type as the patched and
ported tree elaborated it. The three `Challenge.lean` files state:

- F1: `theorem target : fcTypeOfName% "Erdos156.erdos_156" := by`
- F2: `theorem target : fcTypeOfName% "Erdos12.erdos_12.parts.iii" := by`
- F4: `theorem target : ¬ (fcTypeOfName% "Erdos1068.erdos_1068") := by`

Each sits in `namespace Bounty`. The manifests name the same source theorems,
`Bounty.target` as the target, and `counterexample` as F4's mode.

**The answer marker (F1, F4).** `FormalConjecturesUtil/Answer.lean`
(formal-conjectures `7d1a8c99…`, Apache License 2.0) registers
`google.answer` with default `.alwaysTrue` (lines 66–69). Its elaborator's
branch for that setting (lines 136–139) is:

```lean
    | .alwaysTrue =>
      -- If the answer is a `sorry` of type `Prop` then default to `True` in this setting
      if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
        return .const `True []
```

Both tests pass for `answer(sorry) ↔ …`.

- `↔` is plain notation for `Iff` (Lean core `src/Init/Core.lean` line 197),
  and `Iff`'s arguments have type `Prop` (line 188). So the marker is
  elaborated with expected type `Expr.sort .zero`.
- The syntax test compares the written `sorry` with a fresh quotation. In
  Lean core `src/Init/Meta/Defs.lean` lines 519–528, `==` on `TSyntax`
  compares the raw syntax by `structEq`, which compares node kinds and atoms
  "modulo source info". So the written `sorry` matches.

The marker therefore becomes the bare constant `True`, with no annotation
and no `sorry`. The replay's option `weak.google.answer = "always_true"`
selects the same branch. Both audit patches delete the separate library that
set `postpone` (patch `78b72440…` lines 6350–6394; `c175c9de…` lines
49148–49196), and neither touches `Answer.lean`.

**The audit patch.**

- Patch `78b72440…` (F1) touches neither `156.lean` nor
  `FormalConjecturesForMathlib/Combinatorics/Basic.lean`, and contains none
  of the names `Erdos156`, `minMaximalSidonSet`, `IsMaximalSidonSetIn` or
  `def IsSidon`.
- Patch `c175c9de…` (F2, F4) does not touch `1068.lean`. In `12.lean` (patch
  lines 4724–4800) it adds `module`, `public import`,
  `@[expose] public section` and a `question` category, and deletes
  `answer(sorry) ↔` from `erdos_12.parts.iii` (lines 4779–4780). No hunk
  covers `IsGood`.
- In `Coloring/Vertex.lean` it adds an import and rewrites `IsRainbow` and
  `antiRamseyNum`. In `Connectivity.lean` it adds two imports and
  `vertexConnectivity`. In `Combinatorics/Basic.lean` it adds an import and
  two lemmas.
- The patch's other `chromaticCardinal` is a new definition in namespace
  `UniformHypergraph`, which does not affect `SimpleGraph.chromaticCardinal`.

**The ports.** `fc_4b69a7dc.diff` touches
`NumberTheory/NumberField/Quadratic.lean`, `Tactic/Linter/Term.lean`, the
manifest, `lakefile.toml` (Mathlib moved to `d13f23b7…`) and
`lean-toolchain` (to `v4.34.1`). `fc_17acb876.diff` is the same plus two
dropped imports from the umbrella `FormalConjecturesForMathlib.lean` (the
Tate–Shafarevich and continuous-cohomology modules). Neither touches a
problem file or a reached definition, and none of the changes concerns ℕ, ℝ,
sets, cardinals or simple graphs.

**Mathlib.** At `d13f23b7…` the reached definitions are at the lines the
report's P2–P16 give; the grader checked each one. They are textually
identical at `0df444a3…` and at `065356…` (D3).

### F1 — Problem 156

**The type.** From the facts above, the target's type is `True ↔ Φ₁`, and
`True ↔ Φ₁` is equivalent to `Φ₁`. From `156.lean` lines 36–39 and 47–49
(formal-conjectures `7d1a8c99…`, Apache License 2.0):

```lean
noncomputable def minMaximalSidonSet (N : ℕ) : ℕ :=
  open scoped Classical in
  sInf (((Icc 1 N).powerset.filter fun (A : Finset ℕ) ↦
    Set.IsMaximalSidonSetIn (A : Set ℕ) N).image card : Set ℕ)
```

```lean
theorem erdos_156 :
    answer(sorry) ↔
      (fun N ↦ (minMaximalSidonSet N : ℝ)) =O[atTop] (fun N ↦ (N : ℝ) ^ (1 / 3 : ℝ)) := by
```

`open Finset Filter` (line 29) makes `Icc` the finset interval and `atTop`
the filter. `IsSidon` and `IsMaximalSidonSetIn` are as the report quotes
(`Combinatorics/Basic.lean` lines 67–68, 133–135). `∀ᵉ` is as resolved under
D2.

**Reading.** Φ₁ says: there are a real c and an N₀ such that m(N) ≤ c·N^{1/3}
for every N ≥ N₀. Here m(N) is the least size of a subset A of {1,…,N} that
is Sidon (diagonal sums included) and cannot be extended inside {1,…,N}.

- `sInf` on ℕ is `Nat.find` on a nonempty set and 0 otherwise
  (`Mathlib/Order/Lattice/Nat.lean` lines 29–30). The set is never empty: a
  Sidon subset of {1,…,N} of largest size is maximal.
- `IsBigO` is `∃ c, ∀ᶠ x in l, ‖f x‖ ≤ c * ‖g x‖`
  (`Mathlib/Analysis/Asymptotics/Defs.lean` lines 73–74, 85–86).
- `(1 / 3 : ℝ)` is real division, and `rpow` of a nonnegative base is
  nonnegative.

This is the Claim: for every large N, some maximal Sidon set in {1,…,N} has
at most C·N^{1/3} elements. A nonpositive c is impossible for N ≥ 1, because
every maximal set is nonempty. The Lean statement says what the reading says.

**The report's failed attacks, checked.** The junk-value attack fails as the
report says. The natural-number exponent attack fails on the source text. The
changed-definition attack fails on the patch and port facts above.

On name resolution: no Mathlib path contains "Sidon" at any of the three
revisions. Within `namespace Set` the name `Set.IsSidon` exists only as a
prefix of lemma names, not as a declaration, so `IsSidon` resolves to the
root definition. A `Set.IsSidon` defined in a Mathlib file without "Sidon"
in its path is not excluded by the path search alone. The grader regards
that residual risk as negligible.

**Own attacks.**

1. *The question's quantifier.* "A maximal Sidon set … of size O(N^{1/3})"
   can be read as holding for all large N, for every N ≥ 1 with one
   constant, or for infinitely many N. Since m(N) ≤ N and N^{1/3} ≥ 1 for
   N ≥ 1, finitely many small N are absorbed into the constant. So the first
   two readings coincide, and both imply the third. Under every reading, a
   proof of Φ₁ answers yes. The attack fails.
2. *The marker branch.* If the syntax test failed, the marker would become an
   annotated `sorry` and the target would not be the question. The test
   compares modulo source info (Shared facts). The attack fails.

**Finding.** Faithful. The Lean statement says what the reading says, and it
is Problem 156's question with the answer yes.

### F2 — Problem 12, third question

**The type.** The patched declaration (patch `c175c9de…` line 4780) is:

```lean
    ∀ (A : Set ℕ), IsGood A → Summable (fun (n : A) ↦ (1 / n : ℝ)) := by
```

`IsGood` (`12.lean` lines 33–35, formal-conjectures `7d1a8c99…`, Apache
License 2.0) is:

```lean
abbrev IsGood (A : Set ℕ) : Prop := A.Infinite ∧
  ∀ᵉ (a ∈ A) (b ∈ A) (c ∈ A), a ∣ b + c → a < b →
  a < c → b = c
```

There is no answer marker, so `Answer.lean` plays no part. Under D2, the
second conjunct says that for all a, b, c in A, a ∣ b+c, a < b and a < c
together force b = c.

- `Set.Infinite` is `¬ s.Finite` (`Mathlib/Basic/Finite/Defs.lean` lines
  205–206).
- `Summable` takes the default summation filter `unconditional`, whose
  filter is `atTop` on finite sets
  (`Mathlib/Topology/Algebra/InfiniteSum/Defs.lean` lines 106–115;
  `.../SummationFilter.lean` lines 168–169).
- `(1 / n : ℝ)` is real division. In `src/Lean/Elab/Extra.lean` lines
  256–262, the known expected type ℝ seeds the maximal type. The leaf
  `n : ↥A` is coerced to ℝ through ℕ (lines 448–452), and the numeral takes
  type ℝ.

**Reading.** Every infinite set of naturals with property P (distinct
reading) has a convergent reciprocal sum. The term at 0 is 1/0 = 0, and 0 is
inert in property P, as the report shows. So the statement is equivalent to
the question over sets of positive integers. Given a < b and a < c,
distinctness reduces to b ≠ c. Summability of a nonnegative family is
convergence of its sum. Sets with the stronger property, where the two larger
elements may coincide, are good. So the Covers paragraph's "a fortiori"
holds.

**The report's failed attacks, checked.** Natural division: fails, as above.
Polarity: the patch deletes the marker and keeps the right side verbatim, so
the target asserts convergence. Summation filter: fails, as above.

**Own attacks.**

1. *Vacuity and class mismatch.* If the Lean class of good sets differed
   from the question's class, a statement that is vacuous or trivial on one
   side could pass as an answer. The classes correspond exactly: the Lean
   class is the question's class with 0 optionally added. So no difference
   arises, whether or not the class is large.
2. *The question's quantifier.* "Let A be … Is it true that ∑ 1/n < ∞?"
   could be read existentially. The Formulation fixes it as "whether the
   reciprocal sum always converges", which is the universal Lean form.

Both fail.

**Finding.** Faithful. The Lean statement says what the reading says, and it
is the third question with the answer yes, that question only. The
absolute-constant clause of the description and the Claim is said by F3's
statement, not by this one.

### F3 — the uniform form

**The type** (`05_e0012_receipt.txt`, the corpus's own text):

```lean
theorem uniformCheck : ∃ C : ℝ, ∀ A : Set ℕ,
    (∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, a ∣ b + c → a < b → a < c → b = c) →
      Summable (fun n : A => (1 / n : ℝ)) ∧ (∑' n : A, (1 / n : ℝ)) ≤ C :=
```

**Reading.** There is one real C such that every set A of naturals, finite or
infinite, with property P has a convergent reciprocal sum of at most C. The
binders are the core binder predicates (Shared facts and D2). The sum is
real, as in F2. `∑'` is global `notation3` for `tsum` with the
unconditional filter (`.../InfiniteSum/Defs.lean` line 160). Given
`Summable`, `tsum` is the unique limit in ℝ (lines 142–147). C is bound
before A, and nothing assumes A infinite. This is the Claim's sentence "In
fact there is an absolute constant C with ∑ 1/a ≤ C for every such set A,
finite or infinite."

**The report's failed attacks, checked.** The tsum junk value fails, because
`Summable` is asserted alongside the bound. Quantifier order fails on the
text. The infiniteness attack fails, because the sentence says "finite or
infinite".

**Own attack: name and notation resolution.** The quotation shows no
context. A new file that only imports opens nothing, so `Summable`, `tsum`
and `∣` resolve to root declarations. A root-level `Summable` in the record's
file would clash with Mathlib's and fail to compile, which the assumption
that `uniformCheck` compiles excludes. A notation overload of `∑'` defined in
the record's file cannot be excluded without reading that file, which is
excluded. That is a residual assumption, which the assignment's section 2
supplies ("written with Mathlib's notions only") and the report records.
Under it, the attack fails.

**Finding.** Faithful, under that assumption.

### F4 — Problem 1068

**The type.** `¬ (True ↔ Φ₄)`, which is equivalent to `¬ Φ₄`. From
`1068.lean` lines 34–36 (formal-conjectures `7d1a8c99…`, Apache License
2.0), not touched by the patch:

```lean
theorem erdos_1068 : answer(sorry) ↔
    ∀ (V : Type) (G : SimpleGraph V), G.chromaticCardinal = ℵ_  1 →
      ∃ s : Set V, s.Countable ∧ InfinitelyConnected (G.induce s) := by
```

`chromaticCardinal`, `InternallyDisjoint` and `InfinitelyConnected` are as
the report quotes (`Coloring/Vertex.lean` lines 130–131;
`Connectivity.lean` lines 32–33, 40–42), untouched by the patch.

**`Disjoint` in `InternallyDisjoint`.** `Connectivity.lean` line 27 opens
`Finset` and `List`. `Batteries`' `List.Disjoint` takes any two lists, so it
always elaborates on `p.support.tail.dropLast`. Lean accepts an ambiguous
identifier only when exactly one reading elaborates. So if the root
order-theoretic `Disjoint` also elaborated, the definition would fail to
compile, which the assumed build excludes. The definition therefore uses
`List.Disjoint`: the two interior vertex lists have no common element.

**Reading.**

- ¬Φ₄ says that some graph G on a type in `Type` has chromatic cardinal ℵ₁,
  and that no countable vertex set s induces a subgraph that has at least
  two vertices and in which every two distinct vertices are joined by an
  infinite family of paths with pairwise disjoint interiors.
- `chromaticCardinal` is the least cardinal of a colour type in `Type`
  admitting a proper colouring. The identity colouring makes the set
  nonempty, and every cardinal ≤ #V is the size of a type in `Type`. So it is
  the chromatic number.
- `ℵ_ 1` is `aleph 1`, the first uncountable cardinal
  (`Mathlib/SetTheory/Cardinal/Aleph.lean` lines 410–417).

**The report's failed attacks, checked.**

- *Closure argument.* The countable target implies the "countable or not"
  form. Countable unions of countable sets are countable. Walks with all
  vertices in W* restrict to walks of G[W*] with the same vertex lists, so
  they stay paths, stay distinct and stay internally disjoint. Correct.
- *Countable is countably infinite.* An infinitely connected graph is
  infinite: a finite graph has finitely many paths. Correct.
- *Induced versus arbitrary subgraphs, and the universe restriction.*
  Correct.

**Own attacks.**

1. *Another meaning of "infinitely vertex-connected".* The term could mean
   that removing any finite vertex set leaves the graph connected. On a
   graph with at least two vertices, the two meanings coincide.
   - Infinitely many independent u–v paths leave no finite separator.
   - Conversely, suppose no finite set separates. Then every vertex has
     infinite degree, since otherwise removing its neighbourhood would cut it
     off. Given finitely many independent u–v paths, remove their interiors
     and v. Join u to a neighbour x of v that lies outside the removed set
     and differs from u. Then append the edge from x to v. This gives a new
     independent path of length at least two.

   So the Lean definition matches either reading of the question. The attack
   fails.
2. *Finite and empty sets.* `Set.Countable` includes finite and empty sets,
   so ¬Φ₄ also demands that they fail. They fail automatically: the empty
   and one-vertex cases fail by `Nontrivial`, and finite sets have finitely
   many paths. No strengthening or weakening arises.

**The sentence "The graph has continuum many vertices."** It sits in the
Claim section and is predicated of the G whose existence the Claim asserts.
The Lean statement places no condition on the size of V. Nor does it imply
the existence of a counterexample of size 2^ℵ₀.

- Adding isolated vertices pads a smaller counterexample up to 2^ℵ₀. That
  works because an isolated vertex has no path to any other vertex, so it
  lies in no infinitely connected subgraph.
- Shrinking a larger counterexample would need a subgraph of size at most
  2^ℵ₀ that keeps chromatic number ℵ₁. Neither the reviewer nor the grader
  can supply such an argument.

The ruling on this sentence is below.

**Finding.** Apart from that sentence, faithful. The Lean statement says
what the rest of the reading says, and it is the answer no to Problem 1068 as
its Formulation reads it.

## Rulings on the report's findings and limits

**Findings.** Every finding of fact in the report about the target types, the
patch, the ports, the elaborator, the answer marker and the reached
definitions is confirmed, with the completions noted under D2, D3, F1, F3 and
F4.

**F1 limitation** (the manuscript's lower bound and "order N^{1/3} exactly").
Upheld. Those sentences are explicitly attributed to the manuscript's
Proposition 1.2 and to Ruzsa. They are sourced side facts, not part of what
the claim says the Lean statement says.

**F2 limitation** (the absolute-constant clause rests on F3). Upheld. The
assignment assigns that clause to F3, and F3 passes in the same batch. The
description's "in a Lean proof" for that clause rests on the assumption that
`uniformCheck` compiles.

**F3 limitation** (type only). Upheld. To it the grader adds the residual
assumption on notation in the elaboration context.

**Common limitations.** Assumption A2 (nothing built) is upheld. D2 and D3
are now closed by the grader's reading.

**F4 limitation: the continuum sentence.** The sentence is part of the
reading the claim covers.

- The assignment defines the reading as the title, the description, the
  Claim section and "The formal statement", and the sentence is in the Claim
  section.
- The test that separates it from F1's excluded sentences: a Claim sentence
  that asserts a mathematical property of the claimed object is part of the
  claimed proposition. A sentence attributed to a named source (the
  manuscript, the literature) or describing the record's file (handle, line
  counts, closing lemmas) is provenance. "The graph has continuum many
  vertices" carries no attribution and predicates a property of G.
- The batch rule is that each mathematical assertion of a reading must be
  said by some Lean statement under review. F2's absolute-constant clause
  meets it through F3. This sentence meets it through none.

*What follows for the claim.* As frozen, F4 is refuted-as-stated at exactly
this sentence.

- The reading asserts a graph of chromatic number ℵ₁, with no infinitely
  connected subgraph on two or more vertices, on a vertex set of size 2^ℵ₀.
- The Lean statement asserts such a graph on some type, with no size
  condition.

Nothing else in the F4 reading or question differs.

*What follows for the page.* The sentence must leave the claimed proposition.
Attributing it to the construction does that while keeping the information.
The exact correction is given under "Grade".

## Disagreements with the report

1. **F4 verdict and scope.** The report treats the continuum sentence as
   outside the reading and gives refutation-failed. The grader rules the
   sentence part of the reading. On the frozen page the verdict is
   refuted-as-stated at that sentence. The report itself exhibited the exact
   difference, so this is a disagreement on classification, not a missing
   attack.
2. **F3 premise attribution.** The report says the elaboration-context
   assumption is "as the receipt states". The extracted receipt states no
   such thing; the source is the assignment's section 2. Immaterial.
3. **P11 line citation.** `src/Init/BinderPredicates.lean` lines 65–67
   declare the `∈` binder predicate. The `∀ x pred, p` expansion the report
   relies on is at lines 48–52. Trivial.

There are no other disagreements. The report's D2 pins, its D3 handling and
its unread `Set.Finite` comparison are completed above, not contradicted.

## Grade

- **F1: pass.** Verdict accepted: **refutation-failed**.
- **F2: pass.** Verdict accepted: **refutation-failed**.
- **F3: pass.** Verdict accepted: **refutation-failed**. It holds under the
  recorded assumption that `uniformCheck` compiles as quoted, against
  Mathlib's own `Summable`, `tsum` and `∑'`.
- **F4: pass.** For the claim page as frozen, the verdict accepted is
  **refuted-as-stated**. The sole difference is the Claim sentence "The
  graph has continuum many vertices.", which the Lean statement neither says
  nor implies. Once the correction below is made exactly and disclosed on the
  page as the place where the current text differs from the reviewed text,
  the verdict accepted is **refutation-failed**.

**Correction that F4's refutation-failed depends on.** In
`wiki/problems/set_theory/E1068/claims/2026_11_15_howe_huffman_kohlmeyer_kruer.md`,
Claim section, replace the sentence

> The graph has continuum many vertices.

with

> The graph the Lean file constructs has continuum many vertices, a feature
> of the construction that the formal statement does not state.

No correction is needed for F1, F2 or F3.

## Accepted judgment

This grade concerns statements only. It says nothing about whether any of
these theorems is proved. It assesses no build, kernel check, replay or axiom
report, and it asserts no tier.

- **F1.** The type of the Problem 156 task's target is `True ↔ Φ₁`. In the
  replay environment it says that for every large N some maximal Sidon set in
  {1,…,N} has at most C·N^{1/3} elements. That is the claim page's reading
  and Problem 156's question with the answer yes. Not covered: the
  manuscript's lower bound and "order exactly" remark, and the page's
  sentences about the record's file.
- **F2.** The type of the Problem 12 task's target says that every infinite
  set with property P (distinct reading) has a convergent reciprocal sum.
  That is the third question with the answer yes, and it covers the reading
  where the larger elements may coincide. Not covered: the first two
  questions, the Problem 12 page's Formalization paragraph, and the page's
  sentences about the record's file and the literature.
- **F3.** The type of `uniformCheck` says that one absolute constant bounds
  the convergent reciprocal sum of every finite or infinite set with property
  P. That is the Claim's "In fact …" sentence, under the stated assumption
  about its elaboration context. Not covered: the proof term after `:=`.
- **F4.** The negated type of the Problem 1068 task's target says that some
  graph of chromatic number ℵ₁ has no countable vertex set inducing an
  infinitely connected subgraph. By the closure argument, it has no
  infinitely connected subgraph on two or more vertices at all. That is the
  answer no to Problem 1068 as its Formulation reads it. The frozen claim
  page says more than this in one sentence, the continuum size of the graph,
  and the grade accepts the claim only with that sentence corrected as
  above. Not covered: the size of the graph, the page's account of the
  construction, and the Formulation's link to another formal-conjectures
  commit, which was not read.
