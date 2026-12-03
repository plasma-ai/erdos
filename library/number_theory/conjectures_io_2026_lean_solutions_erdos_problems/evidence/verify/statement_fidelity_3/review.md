---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_3/review
title: Statement-fidelity review of four Conjectures.io Lean targets
desc: |
  The reviewer's report of 2026-11-29 comparing four Conjectures.io task
  targets, for Problems 196, 272, 18 and 859, with their claim pages' readings
  and their problems' questions: verdict refutation-failed for each of the four
  claims, with a wording point on the Problem 859 description left outside its
  verdict and two defects of its assignment disclosed.
created: 2026-11-29T06:48:12Z
updated: 2026-11-29T06:48:12Z
---

# Statement-fidelity review of four Conjectures.io Lean targets

***

Problems 196, 272, 18 and 859. A whole-statement fidelity review under
`docs/verification.md` and the fidelity form of `docs/lean_authoring.md`,
"Statement fidelity and validation". It compares statements; it reviews no
proof and builds nothing.

## Subject and independence

**Reviewer.** An independent reviewer in a fresh context, commissioned only
through the assignment
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_3/assignment.md`.
The reviewer took no part in writing the claim pages, the problem pages, the
Lean files or the formal-conjectures statements, and has not seen the context
in which they were written. The reviewer is a Claude Opus 5.5 model instance,
isolated from the authors' working context. A distinct grader grades this
report.

**Frozen subject.** The text of these eight pages as they stood at the corpus
commit of 2026-11-29T05:53:48Z, cut on 2026-11-29 (UTC):

- `wiki/problems/additive_combinatorics/E0196/claims/2026_09_09_kruer_kohlmeyer.md`
  (claim page of F1)
- `wiki/problems/additive_combinatorics/E0196/_index.md` (Problem 196)
- `wiki/problems/additive_combinatorics/E0272/claims/2026_09_09_jenw1n.md`
  (claim page of F2)
- `wiki/problems/additive_combinatorics/E0272/_index.md` (Problem 272)
- `wiki/problems/divisors/E0018/claims/2026_09_16_jenw1n.md` (claim page of
  F3)
- `wiki/problems/divisors/E0018/_index.md` (Problem 18)
- `wiki/problems/divisors/E0859/claims/2026_09_18_kruer_kohlmeyer.md` (claim
  page of F4)
- `wiki/problems/divisors/E0859/_index.md` (Problem 859)

I read this subject only through the supplied frozen extraction,
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_3/extraction/`,
files `index.txt` and `01_e0196_claim.txt` to `08_e0859_problem.txt`. I did
not read the pages themselves, so I cannot confirm that the extraction matches
them; I take the extraction as the frozen text, as the assignment directs.

**Claims and convention.** Each claim is that the Lean statement of its row
says what the claim page's reading says (title, description, Claim section; for
F2 and F3 also Covers; for F4 also "The formal statement"), and that this is
the problem page's Statement, read through its Formulation where there is one,
with the stated answer:

- F1: the negation of the type of `Erdos196.erdos_196`; answer no.
- F2: the type of `Erdos272.erdos_272.variants.szabo_strong`; no answer to
  the Statement's question, but the result the Claim section states.
- F3: the type of `Erdos18.erdos_18b`; answer yes to the Statement's second
  question, and to that one only.
- F4: the negation of the type of `Erdos859.erdos_859`; answer no.

The meaning of each Lean statement is fixed by Lean and the definitions of
formal-conjectures, Mathlib and their dependencies at the versions below. The
assignment adds no convention.

**External revisions relied on** (as the assignment gives them):

- formal-conjectures, <https://github.com/google-deepmind/formal-conjectures>,
  commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa` (1 September 2026), whose
  `lean-toolchain` reads `leanprover/lean4:v4.33.1` and whose
  `lake-manifest.json` pins Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`
  and Batteries `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d`.
- formal-conjectures commit `6fbb54f24ccc2e64dcfaffc28c58950e377110d2`, for
  `FormalConjectures/ErdosProblems/859.lean` (cited by the claim page of F4).
- The audit patch `tiers/tier-1/formal-conjectures-audit-fixes.patch` of
  <https://github.com/conjectures-io/conjectures-tasks> at commit
  `7af5c26410631a213de97a3d327a5fac8ad9ca14`; the tasks call the patched tree
  `8432eac998110a563e03df65a28c117e97c8c142`.
- The task folders `pool/tier-1/erdos-196-counterexample`,
  `pool/tier-1/erdos-272-variants-szabo-strong-formalized`,
  `pool/tier-1/erdos-18-b-formalized` and `pool/tier-1/erdos-859-counterexample`
  of conjectures-tasks at commit `275ef4824c41d41f97ac4e9fff95ca471de9341d`.
- `lean/TaskSupport.lean` of
  <https://github.com/conjectures-io/conjectures-validator> at commit
  `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- The replay environment: `leanprover/lean4:v4.34.1`, Mathlib
  `d13f23b723b8a846827a245b89c10fc7d3f11612`, Batteries
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`, option
  `weak.google.answer = "always_true"`, and the corpus port diff
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_8432eac9.diff`.
  Lean core source at tags `v4.34.1` and `v4.33.1` of
  <https://github.com/leanprover/lean4>.

**Date of examination.** 2026-11-29 (UTC).

**Material allowed.** The assignment's section 3.3: the assignment; the nine
extraction files; the listed formal-conjectures, conjectures-tasks and
conjectures-validator files; the port diff; Mathlib, Batteries and Lean core
source at the stated revisions; and three rule pages at the corpus commit
(`docs/verification.md`, `docs/lean_authoring.md` "Statement fidelity and
validation", `docs/anatomy.md` "Tiers").

**Material actually read.**

- The assignment and the nine extraction files, in full.
- `docs/verification.md` through the allowed `git show` command: its opening
  sections through "Independence and the assignment" and its "Erdos-specific"
  sections through "Whole-claim report"; the rest through the assignment's
  verbatim copies. `docs/lean_authoring.md`: "Statement fidelity and
  validation" and "Statement fidelity and data discipline". `docs/anatomy.md`:
  printed by the allowed command but only its headings read; "Tiers" was not
  needed.
- formal-conjectures at `7d1a8c99…`: `FormalConjectures/ErdosProblems/196.lean`,
  `272.lean`, `18.lean`, `859.lean`; `lean-toolchain`; `lake-manifest.json`;
  `lakefile.toml`; `FormalConjecturesUtil/Answer.lean`;
  `FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean`;
  `FormalConjecturesForMathlib/Data/Set/Density.lean`;
  `FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean`;
  `FormalConjecturesForMathlib/NumberTheory/PracticalNumbers.lean`. To find
  these paths I fetched the repository's public path listing at this commit
  (file names only; see "Assignment defects").
- formal-conjectures at `6fbb54f2…`: `FormalConjectures/ErdosProblems/859.lean`
  and `FormalConjecturesForMathlib/Data/Set/Density.lean`.
- conjectures-tasks: the audit patch; `Challenge.lean` and `manifest.json` of
  the four task folders.
- conjectures-validator: `lean/TaskSupport.lean`.
- The port diff, by its path.
- Mathlib at `d13f23b7…` and at `0df444a3…`:
  `Mathlib/Analysis/Asymptotics/Defs.lean`,
  `Mathlib/Analysis/Asymptotics/AsymptoticEquivalent.lean`,
  `Mathlib/NumberTheory/Divisors.lean`, `Mathlib/Data/Nat/Lattice.lean`,
  `Mathlib/Order/Lattice/Nat.lean`; and the Mathlib path listing at
  `d13f23b7…`.
- Lean core: `src/Init/Notation.lean` at `v4.34.1`; `src/Lean/Elab/Extra.lean`
  at `v4.34.1` and `v4.33.1`.
- No Batteries file: no Batteries definition carries meaning in the four
  statements.

**Exclusions kept.** I did not read the records' Lean files, any other corpus
text, the corpus history, any page of Conjectures.io, erdosproblems.com or
erdosproblems.ai, or any paper, thread or announcement. I made no web search
and followed no link in the extraction. I ran no git command on the corpus
other than the three allowed `git show` commands, wrote no file outside this
report, built nothing and contacted no one.

**Exposure.** The working environment placed two agent-instruction files into
my context at the start, without my opening them: the corpus repository's
root agent-instructions file and the workspace's org-level one. Both hold
general workflow and repository rules (tiers, gates, publishing rules). Neither
mentions Problems 196, 272, 18 or 859, these records, their proofs or any
review or verdict. The commissioning message held only operational facts (the
corpus commit id for the three `git show` commands, scratch and report
locations, shell rules). I received no other excluded material.

**Computation.** None. This review compares statements by reading; no code was
used, and no file is kept under `util/`.

**Assignment defects.**

1. Section 3.3 allows a path listing for Mathlib only, but gives no way to
   find which files under `FormalConjecturesForMathlib/` define the notions
   the statements reach; the import root `FormalConjecturesUtil.lean` lies
   outside both allowed folders. I fetched the public git tree listing of
   formal-conjectures at `7d1a8c99…` (file names, no contents) and read only
   the defining files named above. The grader may judge whether this listing
   is within the commission.
2. The assignment says the replay was built with
   `weak.google.answer = "always_true"`. Neither the port diff nor the
   lakefile sets that option, so I could not confirm it from the read set. It
   is immaterial: `always_true` is the option's default (see "Common
   analysis"), and the port removes the one library that set another value.
3. No consumed corpus claim was found; the "none" ledger list stands.

## Common analysis: what each target's type is

**The elaborator.** `fcTypeOfName% "<name>"` is defined in
conjectures-validator `lean/TaskSupport.lean` (lines 8-10 and 54-60). Its
header line is

```lean
unsafe def elaborateTypeOfName : TermElab := fun stx _expectedType => do
```

(conjectures-validator; quoted as one header line). In words: it looks the
named constant up in the environment and returns its stored type unchanged. It
does not touch answer markers (the replacing elaborators in the same file are
not used by these tasks). Each `Challenge.lean` (line 6) states the target:

```lean
theorem target : ¬ (fcTypeOfName% "Erdos196.erdos_196") := by
theorem target : fcTypeOfName% "Erdos272.erdos_272.variants.szabo_strong" := by
theorem target : fcTypeOfName% "Erdos18.erdos_18b" := by
theorem target : ¬ (fcTypeOfName% "Erdos859.erdos_859") := by
```

(conjectures-tasks, one line from each of the four `Challenge.lean` files.)
The manifests name the same source theorems and paths, `answer_policy` empty,
and the patched-tree id given above.

**The answer marker.** formal-conjectures `7d1a8c99…`
`FormalConjecturesUtil/Answer.lean` (Apache License 2.0), lines 66-67 and
136-139:

```lean
register_option google.answer : AnswerSetting := {
  defValue := .alwaysTrue
```

```lean
    | .alwaysTrue =>
      -- If the answer is a `sorry` of type `Prop` then default to `True` in this setting
      if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
        return .const `True []
```

So in the default mode, `answer(sorry)` in a position of expected type `Prop`
elaborates to the bare constant `True`, with no annotation. In
`answer(sorry) ↔ P` the expected type of the left argument of `Iff` is `Prop`.
The stored type of `erdos_196` is therefore `True ↔ ∀ f, …` and that of
`erdos_18b` is `True ↔ ∀ ε, …`. `True ↔ P` is equivalent to `P`, and
`¬(True ↔ P)` to `¬P`. The other two declarations carry no marker.

**The audit patch.** It changes `ErdosProblems/1095.lean`, `1101.lean`,
`137.lean`, `357.lean`, `913.lean`, `329.lean`, `891.lean` and
`Subsets/FC100OpenSet1.lean` only. It touches none of the four problem files,
no file under `FormalConjecturesForMathlib/` or `FormalConjecturesUtil/`, and
neither `lean-toolchain` nor `lake-manifest.json`. The task tree's pins are
therefore those of `7d1a8c99…`: Lean `v4.33.1`, Mathlib `0df444a3…`, Batteries
`4488d40d…`.

**The port.** The diff changes `lean-toolchain` to `v4.34.1`, re-pins Mathlib
to `d13f23b7…` and Batteries to `f2effa3d…` (with other dependencies) in
`lake-manifest.json`, and edits `lakefile.toml`. The other files it changes
are `FormalConjecturesForMathlib` files `Algebra/Polynomial/HasseDeriv.lean`,
`Combinatorics/Additive/VCDim.lean`, `Combinatorics/SimpleGraph/Residue.lean`,
`Computability/TuringMachine/BusyBeavers.lean`, `Data/Finset/Powerset.lean`,
`Data/Nat/MaxPrimeFac.lean`, `Data/Nat/Prime/Finset.lean`,
`Data/Sym/Sym2.lean`, `SetTheory/Cardinal/Arithmetic.lean`, and
`FormalConjecturesUtil/Linters/ImportLinter.lean`. None of these defines a
notion the four statements reach; the changes are proof repairs, removed
lemmas now upstream, one definition replaced by Mathlib's (`maxPrimeFac`) and
a linter. The port does not touch the four declarations.

One lakefile change matters. At `7d1a8c99…`, `lakefile.toml` lines 50-62
declare the library `FormalConjectures` (globs `FormalConjectures.+`, no
answer option), and lines 64-77 declare a second library
`FormalConjecturesAnswerPostpone` over the same globs with
`weak.google.answer = "postpone"`. The port deletes the second library. In the
replay tree the problem modules are therefore built only with the default
`always_true` setting, which is also the option the assignment says was set.
In the task's own unported tree, which of the two overlapping libraries
compiles a problem module is a Lake question I did not settle; under
`postpone` the marker would stay an annotated `sorry`, and the F1 and F3
targets would not have the meaning below. This review judges the replay
environment, as the assignment directs.

**Definitions in the replay versus the task tree.** Every
formal-conjectures definition reached is the same in both (neither the patch
nor the port touches it). The Mathlib definitions reached read the same at
both Mathlib revisions:

- `IsBigOWith`, `IsBigO`, `IsLittleO`: Mathlib `d13f23b7…`
  `Mathlib/Analysis/Asymptotics/Defs.lean` lines 73-74, 85-86, 169-170;
  `0df444a3…` same file, lines 91-92, 103-104, 187-188. Same bodies.
- `IsEquivalent`: `d13f23b7…`
  `Mathlib/Analysis/Asymptotics/AsymptoticEquivalent.lean` lines 76-77;
  `0df444a3…` `Mathlib/Analysis/Asymptotics/Defs.lean` lines 223-224. The
  definition moved file; the body `(u - v) =o[l] v` is the same.
- `Nat.divisors`: `Mathlib/NumberTheory/Divisors.lean` line 52 at both, the
  same text.
- `sInf` and `sSup` on `ℕ`: `Mathlib/Order/Lattice/Nat.lean` lines 29-34 at
  both, the same instances (empty `sInf` is `0`; unbounded `sSup` is `0`).
- The arithmetic-operator elaborator: Lean core `src/Lean/Elab/Extra.lean` is
  identical at `v4.33.1` and `v4.34.1`.

The other Mathlib and core notions used (`Real.log`, real powers, `Equiv`,
`List.Pairwise`, `Finset.sup`, `Set.Pairwise`, `Set.ncard`, `ENat.card`,
`Filter.atTop`, `Filter.Tendsto`, eventually) were read by name and their
standard meaning, not compared file by file.

Mathlib's asymptotic definitions (Mathlib, Apache License 2.0), at
`d13f23b7…`:

```lean
irreducible_def IsBigOWith (c : ℝ) (l : Filter α) (f : α → E) (g : α → F) : Prop :=
  ∀ᶠ x in l, ‖f x‖ ≤ c * ‖g x‖
irreducible_def IsBigO (l : Filter α) (f : α → E) (g : α → F) : Prop :=
  ∃ c : ℝ, IsBigOWith c l f g
irreducible_def IsLittleO (l : Filter α) (f : α → E) (g : α → F) : Prop :=
  ∀ ⦃c : ℝ⦄, 0 < c → IsBigOWith c l f g
@[expose] def IsEquivalent (l : Filter α) (u v : α → β) :=
  (u - v) =o[l] v
```

## F1: Problem 196

### Restatement

The target is `¬(True ↔ ∀ f : ℕ ≃ ℕ, HasMonotoneAP f 4)`, equivalent to: there
is a bijection `f` of the natural numbers (with `0`) such that no four indices
`i < j < k < l` have values `f i, f j, f k, f l` forming a four-term arithmetic
progression, increasing or decreasing. The reading says: there is a permutation
of ℕ with no indices `i<j<k<l` or `i>j>k>l` whose values form an arithmetic
progression, so the answer to "must every permutation of ℕ contain a monotone
4-term arithmetic progression?" is no.

The declaration, formal-conjectures `7d1a8c99…`
`FormalConjectures/ErdosProblems/196.lean` line 28 (Apache License 2.0):

```lean
theorem erdos_196 : answer(sorry) ↔ ∀ (f : ℕ ≃ ℕ), HasMonotoneAP f 4 := by
```

The definitions, `FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean` at
the same commit (Apache License 2.0), lines 44-45, 51-52, 122-123, 129-130 and
246-247, under `variable {α : Type*} [AddCommMonoid α]`:

```lean
def Set.IsAPOfLengthWith (s : Set α) (l : ℕ∞) (a d : α) : Prop :=
  ENat.card s = l ∧ s = {a + n • d | (n : ℕ) (_ : n < l)}
def List.IsAPOfLengthWith (s : List α) (l : ℕ) (a d : α) : Prop :=
  s = (List.range l).map (fun n ↦ a + n • d) ∨ s = (List.range l).reverse.map (fun n ↦ a + n • d)
def Set.IsAPOfLength (s : Set α) (l : ℕ∞) : Prop :=
  ∃ a d : α, s.IsAPOfLengthWith l a d
def List.IsAPOfLength (s : List α) (l : ℕ) : Prop :=
  ∃ a d : α, s.IsAPOfLengthWith l a d
def HasMonotoneAP {β : Type*} [Preorder β] (f : β → α) (k : ℕ) : Prop :=
  ∃ l : List β, (l.map f).IsAPOfLength k ∧ l.Pairwise (· < ·)
```

Unfolded at `β = α = ℕ`, `k = 4`: there is a list of four indices, strictly
increasing pairwise, whose images are `[a, a+d, a+2d, a+3d]` or
`[a+3d, a+2d, a+d, a]` for some `a, d : ℕ`.

### Checklist

Erdos audit checklist (section 4.4):

- Quantifiers and scope: pass. The target's `¬ ∀ f` is "some permutation
  avoids"; the reading's "there is a permutation" matches. Every index
  quadruple is covered; no exceptional set.
- Circularity: not applicable; no proof is under review.
- Model and convention changes: pass. Bijections `ℕ ≃ ℕ` are the permutations.
  The shift between zero-based and positive naturals is a transfer I proved
  (Weakest steps, 3).
- Finite and statistical overreach: not applicable; no finite or heuristic
  evidence is offered for the statement comparison.
- Uniformity: not applicable; no constants or error terms.
- Extremal conclusions: not applicable; no extremum.
- Consequences and composition: pass. "This answers the question … in the
  negative" follows from the equivalence below. The problem page's sentences
  ("a bijection … is a permutation"; "the decreasing-index case … the reversed
  direction covers"; "four distinct indices under a bijection exclude the
  constant progression"; "that Lean's ℕ contains 0 is immaterial") each hold;
  see Weakest steps. The claim page's sentence on [DEGS77] (three terms
  unavoidable, five avoidable) is literature context; it does not describe the
  formal statement and I did not check it.
- Computation: not applicable; none used.
- Reproduction: not applicable; no rerun instructions in the subject.
- Source and verdict fidelity: pass. The page's description of the
  formal-conjectures statement and of its answer fixed to true matches the
  source and the answer elaborator.

Shared canonical failure modes and named patterns (section 4.2):

- "Almost all" upgraded to "all": absent.
- Induction presupposing termination: not applicable; no proof.
- Probabilistic heuristics as proofs: not applicable.
- Circular use of an equivalent statement: not applicable.
- Exceptional sets dropped from density arguments: not applicable; no density.
- Finite verification overreach: not applicable.
- Relaxed system standing in for the actual objects: absent; the Lean objects
  are the actual permutations, up to the proved shift.
- Model-class transport instead of entailment: not applicable; no axiom or
  certificate class.
- Uniformity from finitely many instances: not applicable.
- Extremal claims in own units: not applicable.
- Consequence sentences are claim surfaces: checked; each passes (above).
- Carry hypotheses actually used: not applicable; no quantified argument
  relies on an inventory.
- A composition inherits its unproved premises: not applicable; no composed
  proof is under review. The one premise is the explicit assumption under
  Premises.
- Reproducibility notes are claims: not applicable; none in the subject.
- Verifier quotations are claims: not applicable; the extraction cut all such
  text.
- Verdict words spelled in full: observed in this report.
- Certified-bracket functions fail loudly: not applicable; no numerics.
- A harness leg with no failing input: not applicable; no harness.
- A gate that reads caches: not applicable; no gate.

### Weakest steps

1. *Both value directions.* With `α = ℕ`, the difference `d` is a natural
   number, so `a + n • d` never decreases. Taken alone, the first disjunct of
   `List.IsAPOfLengthWith` would catch only increasing progressions at
   increasing indices. The second disjunct, `(List.range l).reverse.map …`,
   gives `[a+3d, a+2d, a+d, a]`, the decreasing ones. Any four naturals
   `x₁, x₂, x₃, x₄` in arithmetic progression with integer difference `e` fit
   one form: `a = x₁, d = e` if `e ≥ 0`, and `a = x₄, d = −e` if `e < 0`. The
   decreasing-index case `i > j > k > l` with values in progression is the
   increasing-index case `l < k < j < i` with the values reversed, which is
   again a progression. So `HasMonotoneAP f 4` is exactly "some monotone index
   quadruple carries a four-term progression".
2. *The answer marker.* In the replay, `answer(sorry)` sits in the `Prop`
   argument of `Iff`, so it elaborates to `True` (Common analysis). The target
   is `¬(True ↔ ∀ f, HasMonotoneAP f 4)`, equivalent to
   `∃ f, ¬HasMonotoneAP f 4`.
3. *Zero-based naturals.* Let `σ(n) = n − 1` map the positive integers onto
   ℕ. A permutation `x` of the positive integers corresponds to
   `f = σ ∘ x ∘ σ⁻¹` on ℕ and back. `σ` preserves the order of indices, and
   subtracting one from every value preserves being an arithmetic
   progression. So a permutation of either set without a monotone four-term
   progression gives one of the other. A constant progression would need
   `f i = f j` with `i ≠ j`, which injectivity forbids, so `d = 0` never
   matters.

### Strongest attack

I tried to show that `HasMonotoneAP` over ℕ counts only increasing-value
progressions. If so, the target `∃ f, ¬HasMonotoneAP f 4` would be strictly
weaker than the answer no: a permutation could avoid every increasing-value
four-term progression at increasing indices while keeping a decreasing one,
for instance values `3, 2, 1, 0` at indices `0 < 1 < 2 < 3`. The attack fails
because `List.IsAPOfLengthWith` (line 51-52) has the reversed disjunct, which
makes the list `[3, 2, 1, 0]` a progression of length 4 with `a = 0`, `d = 1`.
I also tried junk values (none: ℕ addition and scalar multiplication do not
truncate), the length (forced to 4 by `List.range 4`), and strictness of the
indices (`List.Pairwise (· < ·)` gives four distinct increasing indices). None
gives a difference.

### Premises

- Consumed corpus claims: none.
- External interfaces and reading depth: formal-conjectures `7d1a8c99…`
  `FormalConjectures/ErdosProblems/196.lean` line 28 and
  `FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean` lines 44-52,
  122-130, 246-247, read in full and unfolded;
  `FormalConjecturesUtil/Answer.lean` lines 66-67 and 136-139, read in full; conjectures-validator
  `lean/TaskSupport.lean` lines 8-10 and 54-60, read in full; conjectures-tasks
  `pool/tier-1/erdos-196-counterexample/Challenge.lean` line 6 and its
  `manifest.json`, read in full; `Equiv` and `List.Pairwise` by their standard
  meaning.
- Explicit assumption: the record's file proves `Bounty.target` with the type
  that the task's `Challenge.lean` gives it in the corpus's replay
  environment; the corpus's kernel replay is the check of that and is not
  reviewed here.
- Further assumption: the extraction is the frozen page text.
- Batch acceptance order: none needed; no claim of the batch cites another.

### Verdict and limitations

**refutation-failed.** The target says what the reading says and is the answer
no to the Statement. Limitations: the judgement holds for the replay
environment, where the problem module is built in the default `always_true`
answer mode; I did not check the [DEGS77] attribution; the proof is not
reviewed.

## F2: Problem 272

### Restatement

Let `t(N)` be the largest number of distinct subsets of `{1, …, N}` any two of
which meet in a non-empty arithmetic progression (one- and two-element sets
counting as progressions). The target says: there are `C` and `N₀` such that
`|t(N) − N²/2| ≤ C·N` for all `N ≥ N₀`, with `t(N)` and `N²/2` real numbers.
The reading says the same, `t(N) = N²/2 + O(N)`, with real subtraction and a
two-sided big-O; it says this does not give the exact value that the
Statement asks for, answers whether `t(N) = C(N,2) + O(N)`, and sharpens the
error `O(N^{5/3}(log N)^3)`.

Formal-conjectures `7d1a8c99…` `FormalConjectures/ErdosProblems/272.lean`
(Apache License 2.0), lines 33-35, 39-40 and 77-78, with `open Filter
Asymptotics Finset`:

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

`Set.IsAPOfLength` and `Set.IsAPOfLengthWith` are quoted under F1. The
declaration carries no answer marker, so the answer option does not affect it.

### Checklist

Erdos audit checklist (section 4.4):

- Quantifiers and scope: pass. `=O[atTop]` is "eventually, for some constant";
  the reading's "for all large N" and big-O match. The Statement's `N ≥ 1` is
  immaterial to an eventual bound.
- Circularity: not applicable; no proof under review.
- Model and convention changes: pass. A `Finset (Finset ℕ)` counts distinct
  sets, as the Formulation reads the Statement. `Set.Pairwise` ranges over
  distinct members. The intersection predicate is exactly "non-empty
  arithmetic progression" (Weakest steps, 2).
- Finite and statistical overreach: not applicable.
- Uniformity: pass. The big-O constant is a single constant, uniform in `N`
  beyond some `N₀`, as the reading states.
- Extremal conclusions: pass. `maxArithInterCard N` is an attained maximum,
  not a junk `0` (Weakest steps, 3).
- Consequences and composition: pass with one scope note. "Answers yes …
  whether `t(N) = C(N,2) + O(N)`" holds, since `C(N,2) = N²/2 − N/2`. "Sharpens
  Szabó's error term" holds, since `N = O(N^{5/3}(log N)^3)`. "Does not give
  the exact value" and the Covers paragraph (exact value and the kernel
  conjecture not addressed) hold: the target states only an asymptotic. Scope
  note: the Claim section says the proof goes "through the bounds
  `C(N,2)+1 ≤ t(N) ≤ C(N,2)+22051N` for all large N". These explicit bounds
  are not part of the target; the target certifies only `O(N)`, and I checked
  no constant. The Formulation's example (every `A_i = {1}` makes `t`
  unbounded when repeats are allowed) is correct.
- Computation: not applicable.
- Reproduction: not applicable.
- Source and verdict fidelity: pass for the description of the
  formal-conjectures definitions. Not checked, as outside the review: the
  attribution of the linear-error question to Szabó's 1999 paper (excluded by
  the assignment), the claim that erdosproblems.com's `C(N,2)+1` example
  presumes one- and two-element progressions, and the reports of exact values
  for `3 ≤ N ≤ 12`.

Shared canonical failure modes and named patterns (section 4.2):

- "Almost all" upgraded to "all": absent.
- Induction presupposing termination: not applicable.
- Probabilistic heuristics as proofs: not applicable.
- Circular use of an equivalent statement: not applicable.
- Exceptional sets dropped from density arguments: not applicable.
- Finite verification overreach: not applicable; the reading does not lean on
  the small-`N` values.
- Relaxed system standing in for the actual objects: absent.
- Model-class transport instead of entailment: not applicable.
- Uniformity from finitely many instances: not applicable; the constant is
  part of the asserted statement, not inferred from instances.
- Extremal claims in own units: checked; `t(N)` is compared in its own units
  (set counts, as reals).
- Consequence sentences are claim surfaces: checked; each passes, with the
  scope note on the explicit bounds.
- Carry hypotheses actually used: not applicable.
- A composition inherits its unproved premises: not applicable.
- Reproducibility notes are claims: not applicable.
- Verifier quotations are claims: not applicable; cut from the extraction.
- Verdict words spelled in full: observed.
- Certified-bracket functions fail loudly: not applicable.
- A harness leg with no failing input: not applicable.
- A gate that reads caches: not applicable.

### Weakest steps

1. *Real arithmetic.* The body `(maxArithInterCard N - N ^ 2 / 2 : ℝ)` is
   elaborated by Lean's operator-tree elaborator. Lean core `v4.34.1`
   `src/Init/Notation.lean` line 311 (Apache License 2.0) reads

   ```lean
   macro_rules | `($x ^ $y)   => `(rightact% HPow.hPow $x $y)
   ```

   and `src/Lean/Elab/Extra.lean` lines 217-219, 269-270 and 420-423 make the
   base of `^` part of the tree while the exponent stays outside it. With the
   expected type `ℝ` as the target type, the coercion goes to the leaves:
   `↑(maxArithInterCard N) - (↑N) ^ 2 / 2` in ℝ, with `2` a natural exponent.
   So subtraction and division are real, not truncated, and the big-O on the
   real absolute value is two-sided, as the reading says.
2. *Progressions.* `∃ l > 0, IsAPOfLength l` with `l : ℕ∞` and difference
   `d : ℕ`. A finite intersection has finite `ENat.card`, so `l = ⊤` is
   impossible. A singleton is a progression of length 1; a two-element set
   `{a, b}` with `a < b` has length 2 and difference `b − a` (the file's
   `Nat.isAPOfLength_pair`). A set with `d = 0` and `l > 1` would be a
   singleton of cardinality `l`, which is impossible. So the predicate is
   exactly "non-empty arithmetic progression", including one- and two-element
   sets, as the reading says.
3. *Attained maximum.* `sSup` on ℕ is `0` on an unbounded set. The set of
   sizes is bounded by `2^N`, since `A ⊆ (Icc 1 N).powerset`, and contains `0`
   (the empty family). So `maxArithInterCard N` is the largest family size,
   `t(N)`, with no junk value.

### Strongest attack

I tried to make the left function a natural-number expression with truncated
subtraction, `↑(maxArithInterCard N - N^2/2)`. Then the target would bound only
`max(t(N) − ⌊N²/2⌋, 0)`, a one-sided statement that says nothing when `t(N)`
falls below `N²/2`, and the reading's "two-sided big-O" would fail. The attack
fails: the type ascription gives the tree the expected type ℝ, and the
elaborator coerces the leaves, not the whole expression (Weakest steps, 1). I
also tried to show the "pairwise" condition might range over all ordered pairs
including `S = T` (then every member would itself have to be a progression,
a stronger condition). It does not: `Set.Pairwise` assumes `S ≠ T`. And I
tried a junk `sSup`; it is excluded by boundedness.

### Premises

- Consumed corpus claims: none. The claim page's links to other claim pages
  serve attribution only, which is outside this review.
- External interfaces and reading depth: formal-conjectures `7d1a8c99…`
  `FormalConjectures/ErdosProblems/272.lean` lines 33-40 and 77-78, read in
  full; `FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean` (as under
  F1); Mathlib `IsBigO`, `IsBigOWith` (quoted in Common analysis) and ℕ
  `sSup`, read at both revisions; Lean core `Init/Notation.lean` line 311 and
  `Lean/Elab/Extra.lean` lines 199-200, 217-219, 240-330, 410-478, read;
  conjectures-tasks `pool/tier-1/erdos-272-variants-szabo-strong-formalized/`
  `Challenge.lean` line 6 and `manifest.json`, read in full.
- Explicit assumption: the record's file proves `Bounty.target` with the type
  that the task's `Challenge.lean` gives it in the corpus's replay
  environment; the corpus's kernel replay is the check of that.
- Further assumption: the extraction is the frozen page text.
- Batch acceptance order: none needed.

### Verdict and limitations

**refutation-failed.** The target states the result the Claim section states,
in its conventions, and bears on the Statement's question as the Claim and
Covers paragraphs say and no further. Limitations: the explicit bounds with
constant 22051 are outside the target and unchecked; literature attributions
and reported small-`N` values are outside the review; the elaboration of the
coercions is established by reading the elaborator source, not by running
Lean.

## F3: Problem 18

### Restatement

For `n ≥ 1` let `h(n)` be the largest, over targets `1 ≤ m ≤ n`, of the least
number of distinct divisors of `n` that sum to `m`. The target says: for every
real `ε > 0` there is `n₀` such that `h(n!) < n^ε` for all `n ≥ n₀`. The
reading says the same, calls it `h(n!) < n^{o(1)}`, and says it answers the
second of the Statement's three questions with yes and says nothing about the
first or the third.

Formal-conjectures `7d1a8c99…` `FormalConjectures/ErdosProblems/18.lean`
(Apache License 2.0), lines 37-39 and 229-230, with `open Filter Asymptotics
Real`:

```lean
noncomputable def practicalH (n : ℕ) : ℕ :=
  Finset.sup (Finset.Icc 1 n) fun m =>
    sInf {k | ∃ D : Finset ℕ, D ⊆ n.divisors ∧ D.card = k ∧ m ∈ subsetSums D}
```

```lean
theorem erdos_18b : answer(sorry) ↔
    ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, (practicalH n.factorial : ℝ) < (n : ℝ) ^ ε := by
```

`FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean` lines 29-30
(Apache License 2.0), under `[AddCommMonoid M]`:

```lean
def subsetSums (A : Set M) : Set M :=
  {n | ∃ B : Finset M, ↑B ⊆ A ∧ n = ∑ i ∈ B, i}
```

With the marker filled by `True`, the target is `True ↔ ∀ ε > 0, …`,
equivalent to the universal statement.

### Checklist

Erdos audit checklist (section 4.4):

- Quantifiers and scope: pass. "For every ε > 0, eventually" matches the
  reading's `n₀`; real `ε` matches.
- Circularity: not applicable.
- Model and convention changes: pass. `practicalH` is the fresh-set `h`
  (Weakest steps, 1); the target range `1 ≤ m ≤ n` differs from the
  Statement's `1 ≤ m < n` only by the target `n`, which needs one divisor.
- Finite and statistical overreach: not applicable. The file's small-case
  tests (`practicalH 1 = 1`, etc.) are not relied on.
- Uniformity: pass. `n₀` may depend on `ε`, as `n^{o(1)}` allows.
- Extremal conclusions: pass. `practicalH` is a maximum of minima; the junk
  value `sInf ∅ = 0` cannot arise at `n!` (Weakest steps, 2).
- Consequences and composition: pass. "Answers the second question … yes"
  follows from the equivalence of `n^{o(1)}` with the `ε` form (Weakest
  steps, 3). "Says nothing about the first … or the third" holds: the target
  neither implies nor is implied by them as stated. "The answer elaborator …
  fills the marker with True in its default mode" holds (Answer.lean lines 67
  and 136-139).
- Computation: not applicable.
- Reproduction: not applicable.
- Source and verdict fidelity: pass for the description of `erdos_18b` and
  `practicalH`. The page's statements about the proof file (14,043 lines, no
  import) are outside the review and unchecked.

Shared canonical failure modes and named patterns (section 4.2):

- "Almost all" upgraded to "all": absent; "for all large n" in both.
- Induction presupposing termination: not applicable.
- Probabilistic heuristics as proofs: not applicable.
- Circular use of an equivalent statement: not applicable.
- Exceptional sets dropped from density arguments: not applicable.
- Finite verification overreach: not applicable.
- Relaxed system standing in for the actual objects: absent.
- Model-class transport instead of entailment: not applicable.
- Uniformity from finitely many instances: not applicable.
- Extremal claims in own units: checked; `h` is compared as a count, cast to
  ℝ, against `n^ε`.
- Consequence sentences are claim surfaces: checked; each passes.
- Carry hypotheses actually used: checked; the practicality of `n!`, which
  keeps `h(n!)` meaningful, is supplied below rather than assumed.
- A composition inherits its unproved premises: not applicable.
- Reproducibility notes are claims: not applicable.
- Verifier quotations are claims: not applicable; cut from the extraction.
- Verdict words spelled in full: observed.
- Certified-bracket functions fail loudly: not applicable.
- A harness leg with no failing input: not applicable.
- A gate that reads caches: not applicable.

### Weakest steps

1. *`practicalH` is the fresh-set `h`.* For a target `m`, the inner set holds
   the sizes `k` of sets `D` of divisors with `m` a sum of some `B ⊆ D`. Such a
   `B` is itself a set of divisors of size at most `k` with sum `m`, so the
   least `k` is the least number of distinct divisors summing to `m`. The
   outer `Finset.sup` takes the worst target. This is "the least number of
   distinct divisors that always suffice", with a new set for each target. The
   other reading, one fixed set of divisors serving every target, needs at
   least `log₂ m` elements and would make the second question false at once
   (`log₂ n! ≍ n log n`), so it is not the intended one.
2. *No junk at `n!`.* If some `m ≤ n` had no representation, its `sInf` would
   be `0` and `h` would be understated, weakening the target. This cannot
   happen at `n!`, since `n!` is practical for every `n`. Re-derivation by
   induction: `0! = 1! = 1` is practical. If `n!` is practical and
   `m ≤ (n+1)!`, write `m = (n+1)q + r` with `q ≤ n!` and `0 ≤ r ≤ n`. Write
   `q` as a sum of distinct divisors `b` of `n!`; then the `(n+1)b` are
   distinct divisors of `(n+1)!`, each at least `n+1 > r`, and `r` (if
   nonzero) divides `(n+1)!` and is distinct from them. (The file proves the
   same as `factorial_isPractical`, line 166.)
3. *`n^{o(1)}`.* If `h(n!) < n^{g(n)}` with `g(n) → 0`, then for each `ε > 0`
   eventually `g(n) < ε` and `h(n!) < n^ε`. Conversely, if for each `ε > 0`
   eventually `h(n!) < n^ε`, set `g(n) = log h(n!) / log n + 1/n` for `n ≥ 2`
   (using `h ≥ 1`); then `h(n!) < n^{g(n)}` and `g(n) → 0`. So the target is
   the second question with answer yes.

### Strongest attack

I tried the junk-value route: `practicalH` is defined for every `n`, and on a
non-practical `n` some inner `sInf` of an empty set is `0`, which makes
`practicalH` small and the target easier than the question. The attack fails
because every factorial is practical (Weakest steps, 2), so at every `n!` all
inner sets are non-empty and `practicalH (n!)` is the true `h(n!)`. I also
tried the boundary: the range `Icc 1 n` includes `m = n`, needing one
divisor, which never raises the maximum above the Statement's `h` once
`n! ≥ 2`; and the real power `(n : ℝ) ^ ε` is the real power `n^ε` (the base
is in the operator tree, `ε : ℝ`).

### Premises

- Consumed corpus claims: none.
- External interfaces and reading depth: formal-conjectures `7d1a8c99…`
  `FormalConjectures/ErdosProblems/18.lean` lines 37-39 and 229-230, read in
  full with the file's other declarations; `FormalConjecturesForMathlib/`
  `NumberTheory/AdditivelyComplete.lean` lines 29-30 and
  `NumberTheory/PracticalNumbers.lean` lines 43-44 (`Nat.IsPractical`, not
  reached by the target), read; `FormalConjecturesUtil/Answer.lean` as under
  F1; Mathlib `Nat.divisors` (line 52) and ℕ `sInf`, read at both revisions;
  `Nat.factorial`, `Finset.sup`, real powers by standard meaning;
  conjectures-tasks `pool/tier-1/erdos-18-b-formalized/Challenge.lean` line 6
  and `manifest.json`, read in full.
- Explicit assumption: the record's file proves `Bounty.target` with the type
  that the task's `Challenge.lean` gives it in the corpus's replay
  environment; the corpus's kernel replay is the check of that.
- Further assumption: the extraction is the frozen page text.
- Batch acceptance order: none needed.

### Verdict and limitations

**refutation-failed.** The target says what the reading says and is the
second question with the answer yes, and only that question. Limitations: as
under F1, the judgement holds in the replay's default `always_true` answer
mode; statements about the proof file are unchecked.

## F4: Problem 859

### Restatement

For `t ≥ 1` let `d_t` be the natural density of the integers `n` such that
`t` is a sum of distinct divisors of `n`. The target is the negation of: there
are real `c₁ > 0`, `c₂ > 0` and a function `d : ℕ → ℝ` such that `d t` is the
density of that set for every `t > 0`, and `d t ~ c₁ / (log t)^{c₂}` as
`t → ∞`. The reading says the answer to "do there exist `c₁, c₂ > 0` with
`d_t ~ c₁/(log t)^{c₂}`?" is no, quotes the declaration, and says it is the
erdosproblems.com wording clause for clause and that "its negation is the
disproof".

Formal-conjectures `7d1a8c99…` `FormalConjectures/ErdosProblems/859.lean`
(Apache License 2.0), lines 31 and 53-55:

```lean
def DivisorSumSet (t : ℕ) := { n : ℕ | ∃ s ⊆ Nat.divisors n, t = ∑ i ∈ s, i }
```

```lean
theorem erdos_859 :
    ∃ c₁ > 0, ∃ c₂ > (0 : ℝ), ∃ d : ℕ → ℝ, (∀ t > 0, (DivisorSumSet t).HasDensity (d t)) ∧
      (fun (t : ℕ) ↦ d t) ~[atTop] (fun t ↦ c₁ / Real.log t ^ c₂) := by
```

`FormalConjecturesForMathlib/Data/Set/Density.lean` lines 42-44 and 91-93
(Apache License 2.0):

```lean
noncomputable abbrev partialDensity {β : Type*} [Preorder β] [LocallyFiniteOrderBot β]
    (S : Set β) (A : Set β := Set.univ) (b : β) : ℝ :=
  ((S ∩ A) ∩ Iio b).ncard / (A ∩ Iio b).ncard
```

```lean
def HasDensity {β : Type*} [Preorder β] [LocallyFiniteOrderBot β]
    (S : Set β) (α : ℝ) (A : Set β := Set.univ) : Prop :=
  Tendsto (fun (b : β) => S.partialDensity A b) atTop (𝓝 α)
```

The declaration has no answer marker.

**The cited commit.** At formal-conjectures `6fbb54f2…`,
`FormalConjectures/ErdosProblems/859.lean` lines 34 and 56-58 hold the same
text for `DivisorSumSet` and `erdos_859`. That file differs from the
`7d1a8c99…` one only in module-system lines (`module`, `public import
FormalConjecturesUtil`, `@[expose] public section`), which do not change the
declaration's type. `FormalConjecturesForMathlib/Data/Set/Density.lean` is
byte-identical at the two commits. The quotation on the claim page is the
pretty-printed form of this type: `∃ c₂ > 0` for `∃ c₂ > (0 : ℝ)`, `∃ d` for
`∃ d : ℕ → ℝ`, the default argument `A := Set.univ` hidden, and
`Asymptotics.IsEquivalent Filter.atTop` for `~[atTop]`. It is the type that
the target negates in the replay environment.

### Checklist

Erdos audit checklist (section 4.4):

- Quantifiers and scope: pass. The negation is "for all `c₁, c₂ > 0` and every
  `d` that gives the densities, `d` is not asymptotic to `c₁/(log t)^{c₂}`".
  `t > 0` matches `t ≥ 1`; the asymptotic is along `t → ∞`.
- Circularity: not applicable.
- Model and convention changes: pass with one checked bridge. `HasDensity` is
  the natural density (proportion in `[0, b)`, limit as `b → ∞`), as the
  reading says; counting from `0` instead of `1` changes no limit. The
  existential over `d` stands for "let `d_t` be the density" only where the
  densities exist (Weakest steps, 1).
- Finite and statistical overreach: not applicable.
- Uniformity: not applicable to the statement; the constants are quantified
  explicitly.
- Extremal conclusions: not applicable; the "lower limit" in the Claim section
  is a proof estimate outside the review, but its use in a consequence is
  checked below.
- Consequences and composition: pass. "Its negation is the disproof" holds
  given that every `d_t` exists, which I re-derived (Weakest steps, 1). "The
  density exists because membership of `n > 0` depends only on `n` modulo
  `t!`" holds. "The first forces the exponent `c₂` … to be `δ`, and the second
  forces … `c₁` to be `0`" holds (Weakest steps, 3). The two estimates
  themselves are not reviewed (the assignment puts them outside).
- Computation: not applicable. I checked by hand that
  `1 − (1 + log log 2)/log 2 = 0.08607…`, matching "0.0860…".
- Reproduction: not applicable.
- Source and verdict fidelity: pass for the quotation and the description of
  `DivisorSumSet`, `HasDensity` and the real power. Not checkable within the
  read set: the date "18 September 2026" of the cited commit, and what the
  record or site displays.

Shared canonical failure modes and named patterns (section 4.2):

- "Almost all" upgraded to "all": absent.
- Induction presupposing termination: not applicable.
- Probabilistic heuristics as proofs: not applicable.
- Circular use of an equivalent statement: not applicable.
- Exceptional sets dropped from density arguments: checked. `n = 0` lies in
  `DivisorSumSet t` only for `t = 0` (`Nat.divisors 0 = ∅`), and `t = 0` is
  excluded; a single point never changes a density.
- Finite verification overreach: not applicable.
- Relaxed system standing in for the actual objects: checked; the target uses
  the actual densities, not an averaged substitute. The harmonic-average step
  of the proof account is outside the review.
- Model-class transport instead of entailment: not applicable.
- Uniformity from finitely many instances: not applicable.
- Extremal claims in own units: checked for the consequence sentence; the
  limit is taken in the claim's own quantity `−log d_t / log log t`.
- Consequence sentences are claim surfaces: checked; each passes.
- Carry hypotheses actually used: checked; the existence of every `d_t`, on
  which "its negation is the disproof" rests, is stated on the page and
  re-derived here.
- A composition inherits its unproved premises: not applicable to the
  statement comparison.
- Reproducibility notes are claims: not applicable; cut from the extraction.
- Verifier quotations are claims: not applicable; cut from the extraction.
- Verdict words spelled in full: observed.
- Certified-bracket functions fail loudly: not applicable.
- A harness leg with no failing input: not applicable.
- A gate that reads caches: not applicable.

### Weakest steps

1. *The existential over `d`.* `¬erdos_859` says: for all `c₁, c₂ > 0` and
   all `d`, either some `t > 0` has no density `d t`, or `d` is not
   asymptotic to `c₁/(log t)^{c₂}`. If some density failed to exist, this
   would hold vacuously and say nothing about the question. So the target is
   the answer no exactly when every `d_t` (`t ≥ 1`) exists. They do. For
   `n > 0`, `t` is a sum of distinct divisors of `n` exactly when it is a sum
   of distinct elements of `{e ≤ t : e ∣ n}`, since larger divisors exceed
   `t`. Each `e ≤ t` divides `t!`, so `e ∣ n` depends only on `n mod t!`. The
   set is therefore periodic with period `t!` away from `0`, and its natural
   density exists and equals its proportion of residues. It is positive: every
   multiple of `t` qualifies, so `d_t ≥ 1/t`. Given existence, the limit in ℝ
   is unique and `d` is determined on `t > 0`; `d 0` does not affect an
   asymptotic along `atTop`. So `¬erdos_859` is equivalent to: the true
   density function is asymptotic to no `c₁/(log t)^{c₂}` with
   `c₁, c₂ > 0`.
2. *`c₁` is real.* The source writes `∃ c₁ > 0` without a type. In the body,
   `c₁ / Real.log t ^ c₂` is elaborated with expected type ℝ (from
   `d : ℕ → ℝ` through `IsEquivalent`). Lean core `src/Lean/Elab/Extra.lean`
   lines 240-330 and 446-478 (`v4.34.1`) unify a leaf of unknown type with the
   tree's type ℝ before numeric defaults apply, so `c₁ : ℝ`. The claim page's
   quotation, which shows `c₁` without a coercion arrow, agrees. Had `c₁` been
   a natural number, the target would exclude only integer constants and be
   weaker than the answer no; it is not.
3. *The consequence sentence.* If `d_t ~ c₁/(log t)^{c₂}` with `c₁, c₂ > 0`,
   then `−log d_t = c₂ log log t − log c₁ + o(1)`, so
   `−log d_t / log log t → c₂`; a lower limit equal to `δ` then forces
   `c₂ = δ`. Then `(log t)^δ d_t → c₁ > 0`, which contradicts
   `(log t)^δ d_t → 0`. So the two estimates, if true, give the answer no.

### Strongest attack

The vacuity route of Weakest steps 1: the negated target is weaker than the
answer no unless every density exists, and the Lean target does not itself
assert existence. If some `d_t` failed to exist, a proof of `¬erdos_859` would
answer nothing. The attack fails because existence holds by the elementary
periodicity argument, which the claim page also states. I also attacked the
type of `c₁` (Weakest steps 2), the form `Real.log t ^ c₂` (it parses as
`(log t)^{c₂}` with a real exponent, since application binds tighter than
`^`), the junk value at `t = 1` (`log 1 = 0` gives `c₁/0 = 0`, at one point,
irrelevant along `atTop`), and a change of definitions between the two
formal-conjectures commits (none). None gives a difference.

A minor wording point, not a difference in the claim: the description says
`d_t` is "asymptotic to no constant times a power of log t". Read broadly
(any constant, any real power), this is more than the target, which excludes
only `c₁ > 0` and negative powers `−c₂ < 0`. The remaining cases follow from
`d_t > 0` and `d_t → 0` (the latter from the page's second estimate), not from
the target. The Claim section states the constants' signs exactly, so I treat
this as a summary's looseness.

### Premises

- Consumed corpus claims: none.
- External interfaces and reading depth: formal-conjectures `7d1a8c99…`
  `FormalConjectures/ErdosProblems/859.lean` lines 31 and 53-55, and
  `FormalConjecturesForMathlib/Data/Set/Density.lean` lines 32-100, read in
  full; formal-conjectures `6fbb54f2…`
  `FormalConjectures/ErdosProblems/859.lean` and `Density.lean`, compared line by line with the `7d1a8c99…` files;
  Mathlib `IsEquivalent`, `IsLittleO`, `IsBigOWith` and `Nat.divisors`, read
  at both revisions; `Real.log`, real powers, `Set.ncard`, `Filter.Tendsto` by
  standard meaning; Lean core `Lean/Elab/Extra.lean`, read as stated;
  conjectures-tasks `pool/tier-1/erdos-859-counterexample/Challenge.lean`
  line 6 and `manifest.json`, read in full. Ford's theorem and Erdős's 1970
  work: unread; they enter only the proof account, outside the review.
- Explicit assumption: the record's file proves `Bounty.target` with the type
  that the task's `Challenge.lean` gives it in the corpus's replay
  environment; the corpus's kernel replay is the check of that.
- Further assumption: the extraction is the frozen page text.
- Batch acceptance order: none needed.

### Verdict and limitations

**refutation-failed.** The target is the negation of the quoted statement in
the replay environment, the quotation matches the cited commit, and, with the
densities' existence (re-derived here), the target is the answer no. Its
consequence sentences hold. Limitations: the two estimates and the proof
account are outside the review; the commit date and the site display are
unchecked; the type of `c₁` rests on reading the elaborator source, not on
running Lean.

## Summary of verdicts

- F1 (Problem 196): **refutation-failed**.
- F2 (Problem 272): **refutation-failed**.
- F3 (Problem 18): **refutation-failed**.
- F4 (Problem 859): **refutation-failed**.

Common limitation: every verdict is about the replay environment. In the
task's own unported tree a second library compiles the same problem modules
with the answer option `postpone`; if that library built a module, the F1 and
F3 targets would carry an unfilled marker instead of `True`. The grading is
the grader's.
