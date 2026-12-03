---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_6/review
title: "Statement-fidelity review, second cycle: the Problem 354 first-question target"
desc: |
  The reviewer's second-cycle report of 2026-11-29 comparing the
  Conjectures.io task target for Problem 354 with the corrected claim page and
  the problem's first question, by seven attacks set against the six of the
  first cycle: verdict refutation-failed, with three points of its assignment
  disclosed.
created: 2026-11-29T07:51:26Z
updated: 2026-11-29T07:51:26Z
---

# Statement-fidelity review, second cycle: the Problem 354 first-question target

***

## 1. Subject and independence

**Reviewer.** A fresh-context reviewer (model: Claude Opus 5.5), given only
the assignment
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_6/assignment.md`.
The reviewer took no part in writing the claim page, the problem page, the
record's Lean file, the formal-conjectures statement or the earlier review, and
has not seen the context in which any of them was written. A grader distinct
from the reviewer and the pages' authors grades this report.

**Frozen subject.** The text of these two corpus pages as they stood at the
corpus commit of 2026-11-29T06:45:23Z:

- `wiki/problems/additive_bases/E0354/claims/2026_09_11_jenw1n.md` (the claim
  page)
- `wiki/problems/additive_bases/E0354/_index.md` (Problem 354)

The reviewer read them only through the supplied extraction,
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_6/extraction/`,
files `index.txt`, `01_e0354_claim.txt` and `02_e0354_problem.txt`, read in
full. What was read is the frozen text of those paths as the extraction gives
it; the reviewer extracted nothing from the repository itself.

**Claim scope and convention.** Claim F1: the Lean statement (the type of the
Conjectures.io task target, stated through `Erdos354.erdos_354.parts.i`) says
what the claim page's reading says (its title, description, Claim section and
Covers paragraph), and that is the first question of Problem 354's Statement,
read as its Formulation says, with the answer yes, and no other question. The
meaning of the Lean statement is fixed by Lean and by the formal-conjectures,
Mathlib and Batteries definitions at the revisions below. The reading uses the
conventions the extraction states; no convention is added.

**External revisions relied on** (as the assignment gives them):

- formal-conjectures, <https://github.com/google-deepmind/formal-conjectures>,
  commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa`; toolchain
  `leanprover/lean4:v4.33.1`, Mathlib
  `0df444a360eaa60ab8c11dca51a86af692955474`, Batteries
  `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d` (the unported pins).
- The audit patch `tiers/tier-1/formal-conjectures-audit-fixes.patch` of
  <https://github.com/conjectures-io/conjectures-tasks> at commit
  `7af5c26410631a213de97a3d327a5fac8ad9ca14`.
- The task folder `pool/tier-1/erdos-354-parts-i-formalized` of
  conjectures-tasks at commit `275ef4824c41d41f97ac4e9fff95ca471de9341d`
  (`Challenge.lean`, `manifest.json`).
- `lean/TaskSupport.lean` of
  <https://github.com/conjectures-io/conjectures-validator> at commit
  `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- The replay environment: `leanprover/lean4:v4.34.1`, Mathlib
  `d13f23b723b8a846827a245b89c10fc7d3f11612`, Batteries
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`, against formal-conjectures
  `7d1a8c99…` with the audit patch applied and then the corpus's port diff
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_8432eac9.diff`.
  Lean core and Lake source at tags `v4.34.1` and `v4.33.1` of
  <https://github.com/leanprover/lean4>.

**Date of examination.** 2026-11-29 (UTC).

**Material allowed.** Section 3.3 of the assignment: the assignment; the three
extraction files; the named formal-conjectures files and the
`FormalConjecturesForMathlib/` and `FormalConjecturesUtil/` files the statement
reaches; the audit patch, `Challenge.lean` and `manifest.json`;
`lean/TaskSupport.lean`; the one port diff; Mathlib, Batteries, Lean core and
Lake source at the stated revisions; and `docs/verification.md` (in full),
`docs/lean_authoring.md` ("Statement fidelity and validation") and
`docs/anatomy.md` ("Tiers") at the corpus commit of 2026-11-29T06:45:23Z.

**Material actually read.**

- The assignment and the three extraction files, in full.
- The three rule pages by the three permitted `git show` commands:
  `docs/verification.md` in full, the named sections of the other two.
- formal-conjectures at `7d1a8c99…`: `FormalConjectures/ErdosProblems/354.lean`,
  `lean-toolchain`, `lake-manifest.json`, `lakefile.toml`,
  `FormalConjecturesForMathlib.lean`, `FormalConjecturesUtil.lean`,
  `FormalConjecturesUtil/Answer.lean`,
  `FormalConjecturesUtil/Answer/Syntax.lean`,
  `FormalConjecturesUtil/Attributes/Basic.lean` (the `category` and `AMS`
  attribute handlers), `FormalConjecturesUtil/Attributes/AMS.lean` (searched),
  `FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean` and
  `FormalConjecturesForMathlib/Data/Int/Order/Basic.lean` in full; the other
  168 files under `FormalConjecturesForMathlib/` fetched and searched for
  instance, notation, macro and elaborator declarations only (attack A3); the
  repository's file listing, once.
- conjectures-tasks: the audit patch (its file list and hunks), and the task's
  `Challenge.lean` and `manifest.json`. conjectures-validator:
  `lean/TaskSupport.lean`.
- The port diff, in full.
- Mathlib at both revisions: `Mathlib/NumberTheory/Real/Irrational.lean`,
  `Mathlib/Algebra/Order/Floor/Defs.lean`,
  `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`,
  `Mathlib/Data/Real/Archimedean.lean`,
  `Mathlib/Order/Filter/AtTopBot/Defs.lean`, `Mathlib/Order/Filter/Defs.lean`
  (the definitions searched and compared); the Mathlib file listing at
  `d13f23b…`, once.
- Batteries at both revisions: `Batteries/Util/ExtendedBinder.lean`.
- Lean core at `v4.34.1`: `src/Init/Core.lean` (the `↔` notation),
  `src/Init/BinderPredicates.lean` (also at `v4.33.1`),
  `src/Init/Meta/Defs.lean` (`Syntax.structEq`), `src/Lean/Elab/Extra.lean`,
  `src/Lean/Elab/SyntheticMVars.lean`, `src/Lean/Elab/Binders.lean`,
  `src/Lean/Elab/App.lean` and `src/Lean/Elab/BuiltinNotation.lean` (searched
  for synthesis calls). Lake at `v4.33.1` and `v4.34.1`:
  `src/lake/Lake/Config/Workspace.lean`, `src/lake/Lake/Config/Package.lean`,
  `src/lake/Lake/Config/Monad.lean` (`v4.33.1`), searched for module lookup.
  The Lean repository's file listing at `v4.34.1`, once (see section 11).

Nothing was built, elaborated or executed; no code was used, so no file is
kept under `util/`.

**Exclusions and exposure.** The reviewer read no other corpus text, no
issue, pull request, discussion, commit message or CI log of any repository,
nothing from Conjectures.io's site, erdosproblems.com or erdosproblems.ai, and
made no web search. One exposure is disclosed: when the working session
started, the environment loaded into the reviewer's context the corpus
repository's root agent-instruction file and the workspace's organization-wide
one, without the reviewer opening them. They state general repository rules
(layout, gates, conventions, publication rules); they contain nothing about
Problem 354, the claim page, the record, any review or any verdict. No other
excluded material reached the reviewer. The grader rules on materiality.

## 2. The target's type (facts established, not counted as attacks)

1. **The task's target.** `Challenge.lean` of the task folder, line 6 (licence
   not established from the material allowed; one line quoted as the
   assignment permits):

   ```lean
   theorem target : fcTypeOfName% "Erdos354.erdos_354.parts.i" := by
   ```

   It imports `FormalConjectures.ErdosProblems.«354»` and `TaskSupport` (lines
   1-2). In `lean/TaskSupport.lean`, `fcTypeOfName%` (syntax line 54,
   elaborator lines 56-60) returns `constantType source`, which (lines 8-10)
   looks up the named constant in the environment and returns its stored type
   unchanged. No answer replacement is applied; the replacing elaborators
   (lines 70-97) are not used. `manifest.json` gives an empty answer policy
   (line 3), classification `DIRECT_PROP` (line 5) and source theorem
   `Erdos354.erdos_354.parts.i` (line 25). So `Bounty.target` has exactly the
   type stored for `Erdos354.erdos_354.parts.i` in the build of the problem
   module, and nothing in the task's own context can alter it, because the type
   is copied, not re-elaborated.

2. **The declaration.** `FormalConjectures/ErdosProblems/354.lean` at
   `7d1a8c99…` (Apache License 2.0), lines 27, 30-34 and 39-42:

   ```lean
   noncomputable def FloorMultiples (a γ : ℝ) (n : ℕ) : ℤ := ⌊γ ^ n * a⌋
   ```

   ```lean
   noncomputable def FloorMultiples.interleave (a b γ : ℝ) (n : ℕ) : ℤ :=
     if n % 2 = 0 then
       FloorMultiples a γ (n / 2)
     else
       FloorMultiples b γ (n / 2)
   ```

   ```lean
   @[category research open, AMS 11]
   theorem erdos_354.parts.i : answer(sorry) ↔ ∀ᵉ (α > 0) (β > 0), Irrational (α / β) →
       IsAddCompleteNatSeq' (FloorMultiples.interleave α β 2) := by
     sorry
   ```

3. **The audit patch** changes `FormalConjectures/ErdosProblems/` files 1095,
   1101, 137, 357, 913, 329 and 891 and
   `FormalConjectures/Subsets/FC100OpenSet1.lean`. It touches neither
   `354.lean` nor any file under `FormalConjecturesForMathlib/` or
   `FormalConjecturesUtil/`.

4. **The port diff** changes nine `FormalConjecturesForMathlib/` files
   (`Algebra/Polynomial/HasseDeriv`, `Combinatorics/Additive/VCDim`,
   `Combinatorics/SimpleGraph/Residue`,
   `Computability/TuringMachine/BusyBeavers`,
   `Data/Finset/Powerset`, `Data/Nat/MaxPrimeFac`, `Data/Nat/Prime/Finset`,
   `Data/Sym/Sym2`, `SetTheory/Cardinal/Arithmetic`), the import linter
   `FormalConjecturesUtil/Linters/ImportLinter.lean`, `lake-manifest.json`,
   `lakefile.toml` and `lean-toolchain`. Its source hunks delete lemmas now in
   Mathlib, repair proofs, replace one import, move `Nat.maxPrimeFac` to
   Mathlib's module, and add a private helper to the linter. None adds or
   changes an instance, a notation or a definition that the statement reaches,
   and none touches `354.lean` or `AdditivelyComplete.lean`. In `lakefile.toml`
   it repoints Mathlib to `d13f23b…`, adds a packages directory, and deletes the
   library `FormalConjecturesAnswerPostpone` (unported `lakefile.toml` lines
   64-77), the only place that set `weak.google.answer = "postpone"`. The
   library `FormalConjectures` (unported lines 50-62), which covers the problem
   modules, sets no answer option.

5. **The answer marker.** `FormalConjecturesUtil/Answer.lean` (Apache License
   2.0) registers `google.answer` with default `alwaysTrue` (lines 66-69). In
   that mode the elaborator (lines 112-150) does this for a `Prop`-typed
   `answer(sorry)`:

   ```lean
       if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
         return .const `True []
   ```

   (lines 138-139). `↔` is `infix:20 " ↔ " => Iff` (Lean core
   `src/Init/Core.lean` line 197), so `answer(sorry)` is elaborated as the
   first explicit argument of `Iff`, whose binder type is `Prop`, that is
   `Sort 0`. The syntax comparison is `Syntax.structEq`, equality modulo
   source information (core `src/Init/Meta/Defs.lean` lines 519-527). So in
   the replay build the marker becomes the bare constant `True`, with no
   annotation and no `sorryAx`.

6. **Binder notation.** `∀ᵉ (α > 0) (β > 0), b` unfolds to `∀ α > 0, ∀ β > 0, b`
   (Batteries `Batteries/Util/ExtendedBinder.lean` lines 44-55, Apache License
   2.0), and `∀ x > y, p` to `∀ x, x > y → p` (core
   `src/Init/BinderPredicates.lean` lines 48-55). `x > y` is `y < x`. Attack A1
   establishes that `α` and `β` are real.

7. **Definitions reached.**
   `FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean` (Apache
   License 2.0), with `variable {M : Type*} [AddCommMonoid M]` (line 24)
   and `variable [Preorder M]` (line 41):

   ```lean
   def subseqSums' (A : ℕ → M) : Set M :=
     {n | ∃ B : Finset ℕ, n = ∑ i ∈ B, A i}
   ```

   ```lean
   def IsAddCompleteNatSeq' (A : ℕ → M) : Prop :=
     ∀ᶠ k in Filter.atTop, k ∈ subseqSums' A
   ```

   (lines 38-39 and 96-97), here with `M = ℤ`. Mathlib at `d13f23b…` (Apache
   License 2.0): `Irrational` (`Mathlib/NumberTheory/Real/Irrational.lean`
   lines 37-38),

   ```lean
   def Irrational (x : ℝ) :=
     x ∉ Set.range ((↑) : ℚ → ℝ)
   ```

   `Filter.atTop` (`Mathlib/Order/Filter/AtTopBot/Defs.lean` lines 39-40,
   `⨅ a, 𝓟 (Ici a)`), `Filter.Eventually` (`Mathlib/Order/Filter/Defs.lean`
   lines 281-282, `{ x | p x } ∈ f`), `Int.floor`
   (`Mathlib/Algebra/Order/Floor/Defs.lean` lines 248-249, `FloorRing.floor`,
   notation line 272), the class field
   `gc_coe_floor : GaloisConnection (↑) floor` (line 178), and the real
   instance `FloorRing ℝ := Archimedean.floorRing _`
   (`Mathlib/Algebra/Order/Archimedean/Real/Basic.lean` lines 37-38). The
   Galois connection says `z ≤ ⌊x⌋ ↔ (z : ℝ) ≤ x` for every integer `z`, which
   pins `⌊x⌋` as the greatest integer not above `x`, whatever instance
   supplies it.

8. **Replay against unported revisions.** Every definition in items 5-7 has
   the same text at the unported pins: `Irrational` (lines 37-38), `atTop`
   (39-40), `Eventually` (281-282), `Int.floor` (250-251, notation 274), the
   `FloorRing ℝ` instance (37-38), `∀ᵉ` (Batteries files identical) and the
   binder predicates (core files identical at `v4.33.1` and `v4.34.1`). The
   formal-conjectures files are the same in both trees (items 3-4). The one
   difference that reaches the statement is the build configuration: the
   unported `lakefile.toml` declares two libraries over the same problem
   modules, one in `postpone` mode; the replay declares only the default-mode
   one. Section 9 records what that leaves open.

**Result.** In the replay environment the target's type is

```
True ↔ ∀ α : ℝ, 0 < α → ∀ β : ℝ, 0 < β → Irrational (α / β) →
  ∀ᶠ k in (atTop : Filter ℤ), ∃ B : Finset ℕ, k = ∑ i ∈ B, interleave α β 2 i
```

with `interleave α β 2 (2j) = ⌊2^j α⌋` and `interleave α β 2 (2j+1) = ⌊2^j β⌋`
(Lean's `n / 2` and `n % 2` on `ℕ` are floor division and remainder). The
claim page's quotation (`True ↔ ∀ α > 0, ∀ β > 0, Irrational (α / β) →
IsAddCompleteNatSeq' (Erdos354.FloorMultiples.interleave α β 2)`) is this type
as Lean prints it.

## 3. Restatement

**The Lean statement.** `True ↔ P` is equivalent to `P`, so a proof of the
target is a proof of `P`, and conversely. `P` says: for every real `α > 0`
and every real `β > 0` such that `α/β` is not a rational number, there is an
integer `N` (depending on `α` and `β`) such that every integer `k ≥ N` is the
sum of the terms of the sequence
`⌊α⌋, ⌊β⌋, ⌊2α⌋, ⌊2β⌋, ⌊4α⌋, ⌊4β⌋, …` over some finite set of positions, each
position used at most once, the empty set allowed. (The filter `atTop` on `ℤ`
is proper, so "eventually" means "for all `k` at or beyond some `N`"; see A5.)

**The reading** (claim page). For all `α, β > 0` with `α/β` irrational, every
sufficiently large integer equals
`∑_{s∈S} ⌊2^s α⌋ + ∑_{t∈T} ⌊2^t β⌋` for some finite `S, T ⊂ ℕ`, where indices
rather than values are used at most once; base `2`, every exponent from `0`
included; no strong-completeness, set-union or second-question content.

**The question** (problem page, Statement read by its Formulation). Given real
`α, β > 0` with `α/β` irrational, can every sufficiently large natural number
be written as `∑_{s∈S} ⌊2^s α⌋ + ∑_{t∈T} ⌊2^t β⌋` with finite `S, T ⊂ ℕ`,
equal values at different indices counting separately? The answer "yes" is
the assertion that this holds for every such pair, with a threshold that may
depend on the pair.

The positions of the interleaved sequence split into even positions `2s` and
odd positions `2t+1`, so a finite set of positions corresponds to exactly one
pair of finite sets `(S, T)` with the same sum. "Sufficiently large integer"
and "sufficiently large natural number" agree, because every integer beyond a
non-negative threshold is a natural number.

## 4. Attacks

Each attack tried to make the Lean statement say something other than the
reading or the question. None succeeded.

**A1. Binder-type inference: could `α` and `β` be natural numbers?** The
binders carry no type. If `α` and `β` were inferred as `ℕ` (by the default
instance for the numeral `0` in `α > 0`), Lean would insert casts in
`Irrational (↑α / ↑β)` and `interleave ↑α ↑β 2`, and the statement would be
vacuously true: a ratio of two natural numbers is rational. The target would
then be trivially provable and would not be the question. Outcome: fails. The
binder types start as metavariables (`elabForall`, core
`src/Lean/Elab/Binders.lean` lines 278-284; `elabArrow` lines 293-303; neither
synthesizes). `α > 0` goes through `elabBinRelCore`, which runs under
`withSynthesizeLight` (core `src/Lean/Elab/Extra.lean` line 499; the comment at
lines 500-528 states the purpose: not to default a numeral while the other
side's type is still unknown). `withSynthesizeLight` calls
`synthesizeSyntheticMVars (postpone := .yes)`
(`src/Lean/Elab/SyntheticMVars.lean` lines 681-693), and that loop applies
default instances only when `postpone != .yes` (lines 611-648, the default
step at line 636). In `Irrational (α / β)` the division is elaborated against
the expected type `ℝ`, which seeds the operator analysis (`analyze`,
`Extra.lean` lines 256-263), and `FloorMultiples.interleave α β 2` then unifies
both binder types with `ℝ`, the types of its parameters `a b`. Default
instances run only in the final synthesis of the declaration header, after
these unifications. So `α β : ℝ`, `0 : ℝ`, and `/` is real division.

**A2. Build configuration: which answer mode, and does the task change it?**
A mode other than `alwaysTrue` would leave an annotated `sorryAx Prop` in
place of `True`, so the target would be `sorry ↔ P`, which says nothing about
the question. The attack also asked whether the task's elaborator substitutes
an answer, and whether the unported tree differs. Outcome: fails for the
replay. The port deletes the only library that set `postpone` (section 2, item
4); the remaining library sets no answer option, so the registered default
`alwaysTrue` applies, and the `Prop`-and-`sorry` branch returns `True` (item 5).
`fcTypeOfName%` copies the stored type without substitution (item 1). The
question "and no other question" also holds at this level: `True ↔ P` is
equivalent to `P`, so the target asserts exactly the yes-answer to the first
question. It contains no `γ`, so it decides nothing about the second question.

**A3. Ambient instances and notations: does anything in scope redefine `<`,
`/`, `^`, `⌊·⌋`, the numerals, the order or the addition on `ℤ`?**
`354.lean` imports `FormalConjecturesUtil`, which publicly imports all of
Mathlib and all of `FormalConjecturesForMathlib` (`FormalConjecturesUtil.lean`
lines 18-19; 170 module imports in `FormalConjecturesForMathlib.lean`). Any
global instance there takes part in elaborating the statement. All 170 files
were searched for `instance`, `default_instance`, `attribute [instance]`,
`notation`, `infix`, `macro`, `macro_rules`, `syntax`, `elab`,
`binder_predicate` and `unif_hint`. The only hits on the types the statement
uses are `FormalConjecturesForMathlib/Data/Int/Order/Basic.lean` lines 20-21
(Apache License 2.0):

```lean
instance : Preorder ℤ := inferInstance
instance : PartialOrder ℤ := inferInstance
```

The `Preorder ℤ` instance is the one that `IsAddCompleteNatSeq'` uses for
`atTop` on `ℤ`. These declarations sit in a `module` file outside any `public
section`, so they are probably private to that module. Even if they are
visible, their value is `inferInstance`, resolved where only
`Mathlib.Data.Int.Order.Basic` is imported, so they are Mathlib's standard
order on `ℤ` under another name. Either way `atTop` is the usual order's. The
other hits (a big-O notation `≫`/`≪` for functions `ℕ → ℝ`, a convolution
`∗`, graph and geometry notations, `Decidable`, `Fintype`, `CoeFun` and algebra
instances on unrelated types) touch nothing in the statement. The attributes
`category` and `AMS` (`FormalConjecturesUtil/Attributes/Basic.lean` lines
298-313 and 426-436) only record metadata entries and do not change the
declaration. Outcome: fails.

**A4. Revision drift: does a reached definition differ between the replay
revisions and the unported ones?** The replay builds against a different
Mathlib, Batteries and Lean than formal-conjectures pins, so a definition
could have changed meaning. Outcome: fails. Section 2, item 8: `Irrational`,
`Int.floor` and its notation, the `FloorRing` class field, the `FloorRing ℝ`
instance, `atTop`, `Eventually`, `∀ᵉ` and the binder predicates read the same
at both sets of revisions; the formal-conjectures definitions are untouched
by the port. The answer mode is the one build difference (A2).

**A5. Degenerate cases and vacuity.** Three probes of junk behaviour that a
clause-by-clause comparison does not see.

- *A degenerate filter.* If `atTop` on `ℤ` were the bottom filter, "eventually"
  would hold for every predicate and the conclusion would be empty. It is not:
  `ℤ` is non-empty and its order is total, so the principal filters `𝓟 (Ici a)`
  form a directed family. A set belongs to their infimum exactly when it
  contains some `Ici a`, and no `Ici a` is empty. So the conclusion means "every
  `k ≥ N` for some `N`".
- *A vacuous hypothesis.* The hypotheses are satisfiable: `α = √2`, `β = 1`
  gives `α/β = √2`, which is not in the range of `ℚ → ℝ`. The statement is not
  vacuously true.
- *A trivial conclusion.* The predicate discriminates. For `α = β = 2`
  (excluded by the hypothesis, used only to test the predicate) every term is
  even, so no odd integer is a sum and the predicate is false. For `α = β = 1`
  the terms are `1, 1, 2, 2, 4, 4, …` and every `k ≥ 0` is a sum of distinct
  powers of two, so the predicate is true. Zero terms (for example
  `⌊α⌋ = 0` when `α < 1`) change no sum, so they are harmless, as the reading
  says.

Outcome: fails.

**A6. Quantifier order and the threshold's dependence.** The Lean statement
puts the threshold `N` after `α` and `β`, so `N` may depend on them. A reading
with one `N` for all pairs would be a different and false statement. Witness:
given any `N ≥ 0`, take `β = N + 2` and `α = (N + 2)√2`. The ratio is
irrational, every term is at least `N + 2`, and so `N + 1` is not a sum,
because a non-empty sum is at least `N + 2` and the empty sum is `0`. The
question fixes `α, β` first ("Let `α, β` … Is the multiset … complete?") and
asks about all sufficiently large `n` for that pair. The claim page quantifies
the same way ("For all `α, β > 0` … every sufficiently large integer"). The
Lean statement asks for neither more nor less uniformity than the question.
Outcome: fails.

**A7. The question's own two formulations: multiset union against the "That
is" clause.** The Statement first asks whether the multiset `{⌊α⌋, ⌊2α⌋, …} ∪
{⌊β⌋, ⌊2β⌋, …}` is complete. Under the standard meaning of `∪` on multisets
(the larger of the two multiplicities, as in Mathlib's `Multiset` union), a
value that occurs on both sides would be kept once. The "That is" clause
instead sums over `S` and `T` separately, which keeps it twice. The two
readings do diverge. Within one side the positive values are distinct: if
`⌊2^s α⌋ = ⌊2^{s+1} α⌋ = m ≥ 1`, then `2m ≤ 2^{s+1} α < m + 1`, so `m < 1`,
a contradiction, and the floors are non-decreasing in `s`. Across the sides
coincidences occur under the hypothesis: `α = 1`, `β = √2` gives
`⌊α⌋ = ⌊β⌋ = 1`. So the max-union reading is the set-union of the two value
sets. The Lean statement follows the "That is" clause: positions, not values,
are used at most once. The Formulation fixes exactly that reading ("The first
fixes its reading in the 'That is' clause … equal values … count separately
(the multiset)"). The claim page's Covers paragraph excludes the set-union
claim. Outcome: fails as a refutation of F1. It leaves a wording note: the
Statement's `∪` must be read as a multiset sum to agree with its own "That is"
clause, and the Formulation's parenthetical "(the multiset)" relies on that.

**Observations (no effect on F1).**

- O1. The claim page says "The theorem proved is the formal-conjectures
  statement `Erdos354.erdos_354.parts.i` with its answer instantiated to true".
  Precisely, the theorem proved is `Bounty.target`. Its type is the stored type
  of that declaration, in which the default answer mode has already put `True`.
  The task substitutes nothing, and the declaration itself is a forbidden
  dependency of the task (`manifest.json` lines 8-10). The content quoted is
  correct.
- O2. The A7 wording note on the Statement's `∪`.
- O3. The Covers paragraph's last clause ("leaves the rational-ratio cases of
  Hegyvári's conjecture untouched") can be checked only as far as the target
  goes. The target assumes an irrational ratio and so says nothing about
  rational ratios. The content of Hegyvári's conjecture is not in the subject.

## 5. Checklist

**Erdos audit checklist (governing).**

- *Quantifiers and scope.* Pass. "For all `α, β`", "eventually in `k`",
  thresholds per pair (A6). There is no almost-all, limit or exceptional set.
  The boundary cases (exponent `0`, zero terms, the empty sum, integers against
  naturals) agree (section 3, A5).
- *Circularity.* Not applicable to a statement comparison: no proof is under
  review. The target is not assumed: the source declaration is a forbidden
  dependency of the task.
- *Model and convention changes.* Pass. The objects are the actual floors of
  real multiples, actual real division and irrationality, and actual integer
  sums. The binder types are real (A1). The order on `ℤ` is the standard one
  (A3). The floor is the true floor (section 2, item 7). Multiset-sum semantics
  is the question's own "That is" reading (A7).
- *Finite and statistical overreach.* Not applicable: no finite check or
  heuristic is offered as proof. The concrete pairs in A5-A7 are used only as
  witnesses that distinguish readings.
- *Uniformity.* Pass. The threshold depends on `(α, β)` in both the question
  and the Lean statement; a uniform threshold would be false (A6 witness).
- *Extremal conclusions.* Not applicable: the claim asserts no infimum,
  supremum or sharpness.
- *Consequences and composition.* Pass. "A finite index set is exactly a pair
  `(S, T)`" holds by the parity split of positions (section 3). "Whose
  `IsAddCompleteNatSeq'` asks that every sufficiently large integer be such a
  sum" holds because `atTop` on `ℤ` is proper (A5). "Zero terms are harmless"
  holds (A5). "Equal values … count separately (the multiset)" holds for the
  "That is" reading (A7). "Answered yes … and that question only" holds
  because `True ↔ P` is equivalent to `P` and contains no `γ` (A2).
- *Computation.* Not applicable: no computation is used or claimed in the
  subject.
- *Reproduction.* Not applicable to this comparison. The kernel replay is an
  explicit assumption (section 8), not a coverage claim of the subject read
  here.
- *Source and verdict fidelity.* Pass. The quoted Lean is the target's type as
  printed (section 2, Result). The description of `interleave`, `subseqSums'`
  and `IsAddCompleteNatSeq'` matches the definitions. Note O1 on wording. No
  verdict text is in the subject.

**Shared canonical failure modes.**

- "Almost all" upgraded to "all": absent. Neither side says "almost all".
- Induction presupposing termination: not applicable; no induction.
- Probabilistic or averaging heuristics as proofs: not applicable.
- Circular use of an equivalent statement: not applicable to a statement
  comparison (see Circularity).
- Exceptional sets dropped from density arguments: not applicable; no density.
- Finite verification cited as more than base cases: not applicable.
- A relaxed or averaged system standing in for the objects: absent (see Model
  and convention changes).

**Named patterns.**

- Model-class transport instead of entailment: not applicable; no axiom system
  or certificate class is classified.
- Uniformity from finitely many instances: absent (A6).
- Extremal claims in the claim's own units: not applicable.
- Consequence sentences are claim surfaces: each attacked separately; all hold
  (Consequences and composition).
- Carry hypotheses used by a quantified argument: not applicable; no argument
  is under review. The statement's own hypotheses (`α, β > 0`, irrational
  ratio) are carried exactly.
- A composition inherits its unproved premises: not applicable; the subject
  composes nothing. The two explicit assumptions are recorded in section 8.
- Reproducibility notes are claims: not applicable; the extraction keeps no
  rerun line or pass count.
- Verifier quotations are claims: not applicable to the reviewer; the
  extraction cut all verification-record text. The grader or integrator makes
  this check.
- Verdict words spelled in full: complied with in section 9.
- Certified-bracket functions fail loudly: not applicable; no numerics.
- A harness leg with no failing input is decoration: not applicable; no
  harness. A5 names inputs on which the completeness predicate is false and
  true.
- A gate that reads caches instead of re-running: not applicable; no gate.

## 6. Weakest steps

**W1. Binder types are real (A1).** This rests on reading the elaborator's
source, not on running it. The chain is: forall and arrow elaboration create
type metavariables and do not synthesize; `binrel%` synthesizes only lightly;
the light synthesis never applies default instances; `interleave` fixes both
types as `ℝ` by unification during the same pass; defaulting happens only in
the header's final synthesis. The one place in `src/Lean/Elab/App.lean` that
forces full synthesis (line 2178) serves overload disambiguation, which none
of the names here needs. If the chain failed, the statement would be vacuous,
so this is the most consequential step. It composes with A2: the stored type
is what `fcTypeOfName%` copies.

**W2. The replay builds the problem module in default answer mode (A2).**
This rests on three facts: the post-port `lakefile.toml` sets no
`google.answer` for the problem library; the option's registered default is
`alwaysTrue`; and the `Prop`-plus-literal-`sorry` test succeeds, because the
binder type of `Iff` is `Sort 0` and syntax equality ignores source positions.
A failure would leave `sorryAx` in the target. A kernel replay that admits
only `propext`, `Classical.choice` and `Quot.sound` could not then accept a
proof of it, so this step is consistent with the first explicit assumption.

**W3. The order on `ℤ` is the standard one (A3).** The formal-conjectures
alias instances are either private to their module or equal to Mathlib's
instance by definition. The reviewer did not settle which from Lean's
module-system rules; both cases give the same filter.

## 7. Strongest attack

The strongest attempt was A1. The statement never writes the type of `α` and
`β`. The binder `α > 0` contains a numeral whose default type is `ℕ`. If that
default fired before the uses of `α` were seen, the statement would quantify
over natural numbers, and `Irrational (↑α / ↑β)` would be false for every
pair. The target would then be provable without any mathematics and would not
be the question. The attack failed because the relation elaborator
deliberately synthesizes without default instances (core
`src/Lean/Elab/Extra.lean` lines 499-528, `src/Lean/Elab/SyntheticMVars.lean`
lines 617 and 636), and the later arguments of `interleave` fix the types as
`ℝ` before any defaulting step (W1).

## 8. Premises

**Consumed corpus claims.** None. The subject names no L-claim. The
statement belongs to an external development. "Hegyvári's conjecture" is
mentioned as context, not consumed. No ledger was read.

**External interfaces and reading depth.**

- formal-conjectures `7d1a8c99…`: `354.lean` (declaration and both
  definitions), `AdditivelyComplete.lean` (`subseqSums'`,
  `IsAddCompleteNatSeq'`), `Data/Int/Order/Basic.lean`, `Answer.lean`,
  `Answer/Syntax.lean`, the two root files and `lakefile.toml`: definitions
  read in full and unfolded. The attribute handlers were read. The other
  `FormalConjecturesForMathlib/` files were searched for declarations that
  could affect elaboration only.
- The audit patch: its file list and hunks read; no reached file touched.
- The port diff: read in full.
- conjectures-tasks `Challenge.lean`, `manifest.json`; conjectures-validator
  `lean/TaskSupport.lean`: read in full.
- Mathlib (both revisions): `Irrational`, `Int.floor`, the `FloorRing` class
  and the `FloorRing ℝ` instance, `Filter.atTop`, `Filter.Eventually`:
  definitions read and compared. The standard instances on `ℝ` and `ℤ` (order,
  field, ring, `Rat.cast`, `Finset.sum`) are relied on by name without
  re-reading their sources.
- Batteries (both revisions): `∀ᵉ` read and compared.
- Lean core (`v4.34.1`, and `v4.33.1` for the binder predicates): the `↔`
  notation, binder predicates, `Syntax.structEq`, and the elaborator paths of
  A1, read at the cited lines. Lake: module lookup searched, not settled
  (section 9).

**Explicit assumptions.**

1. The record's file proves `Bounty.target` with the type that the task's
   `Challenge.lean` gives it in the corpus's replay environment; the corpus's
   kernel replay is the check of that. (Assignment, section 2.)
2. The tree the task names, by an id that does not resolve in the public
   repository, is the public formal-conjectures commit above with the audit
   patch applied. The statement was judged in the replay environment, so this
   review does not depend on it. (Assignment, section 2.)
3. Lean's elaborator behaves as its source at `v4.34.1` reads at the cited
   lines (W1, W2). Nothing was run to confirm it.
4. The replay built the problem module with the post-port `lakefile.toml`, as
   the assignment's section 3.2 describes.

**Batch order.** None; one claim.

## 9. Verdict and grading

**Verdict on F1: refutation-failed.** The Lean statement, in the replay
environment, is `True ↔ P` with `P` exactly the claim page's reading. That
reading is the first question of Problem 354's Statement, read through its
"That is" clause as the Formulation says, with the answer yes. A proof of the
target answers that question yes and decides no other.

**Limitations.**

- The review reads elaborator source and does not elaborate (W1, W2).
- Which answer mode the unported tree would build is not established: its
  `lakefile.toml` declares two libraries over the same problem modules, and
  the Lake lookup that chooses between them was not traced. This does not
  affect the replay, from which the port removes the second library.
- Whether the alias instances on `ℤ` are exported is not settled (W3);
  either way they are standard.
- The problem page's fidelity to erdosproblems.com, and the content of
  Hegyvári's conjecture, are outside the allowed material. The question is
  judged as the problem page states it.
- The `FormalConjecturesForMathlib/` scan was a text search; a declaration
  written in a form that the search patterns miss would not have been seen.

The grading is the grader's.

## 10. How the attacks differ from the first cycle's

The first cycle compared the reading's sentences with the Lean statement
clause by clause (1), expanded the marker and notation to match the quoted
text (2), built the index-set correspondence (3), compared integers with
naturals (4), checked the Formulation's conventions against the definitions
(5), and took each Covers clause as a limit (6). The facts in section 2 and
the correspondence in section 3 overlap with (2)-(4), but they are
established facts, not counted as attacks.

- A1 attacks the elaboration process: how Lean infers types that the
  statement does not write. It uses a counterfactual vacuity model. None of
  (1)-(6) asks what types the binders get; (2) expands notation but takes the
  binder domain as given.
- A2 attacks the build configuration (the library options in the lakefile
  before and after the port, the option's default, and the task elaborator's
  copying), not the marker's expansion. (2) expanded the marker from its
  definition; A2 asks which mode that expansion runs in and whether the task
  context could change the result.
- A3 attacks the ambient environment: every instance and notation that
  formal-conjectures puts in scope. It is a search of a different surface from
  any definition-by-definition comparison.
- A4 attacks revision drift between the replay pins and the unported pins.
  The first cycle's list has no cross-revision comparison.
- A5 attacks degenerate semantics: a bottom filter, an unsatisfiable
  hypothesis and a trivial predicate, using concrete models on both sides.
  (4) compared the domains of "sufficiently large"; it did not test whether
  the filter or the hypothesis could make the statement empty.
- A6 attacks quantifier order and the threshold's dependence on the pair, with
  a witness against the uniform reading. None of (1)-(6) concerns quantifier
  order.
- A7 attacks the question's internal consistency, its multiset union against
  its own "That is" clause, and computes where they diverge. (5) checked the
  Formulation's convention against the Lean definitions; A7 tests the
  Statement against itself and asks whether the Formulation's choice is forced.

No part of F1 was left without a structurally different attack.

## 11. Assignment defects and procedural notes

- *Read scope for ambient declarations (assignment section 3.3, item 3).* The
  item allows `FormalConjecturesForMathlib/` files "that the statement
  reaches". Whether an ambient instance in a file reaches the statement can be
  settled only by reading the file. The reviewer therefore fetched all 170
  such files and searched them (A3). This is an interpretation that the grader
  may rule on.
- *File listing for Lean (section 3.3, item 7).* A file listing is permitted
  for formal-conjectures and Mathlib only. To locate Lake source files, the
  reviewer fetched the Lean repository's file listing at `v4.34.1` once. It
  holds file names only.
- *Minor imprecision (section 3.2).* The assignment places the answer marker
  in `FormalConjecturesUtil/Answer.lean`. The `answer(…)` syntax is declared in
  `FormalConjecturesUtil/Answer/Syntax.lean`, and the elaborator that gives it
  meaning is in `Answer.lean`. This did not affect the review.
- *Consumed ledger rows.* The reviewer agrees that none are consumed.
