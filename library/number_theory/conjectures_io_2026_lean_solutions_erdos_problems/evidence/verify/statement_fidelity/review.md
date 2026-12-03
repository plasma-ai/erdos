---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/review
title: "Statement-fidelity review: Problems 156, 12 (third question and uniform form) and 1068"
desc: |
  The reviewer's report of 2026-11-29 comparing three Conjectures.io task
  targets and the uniform form for Problem 12 with their claim pages' readings
  and their problems' questions: verdict refutation-failed for each of the four
  claims, with the sentence on the size of the Problem 1068 graph left outside
  its verdict and three defects of its assignment disclosed.
created: 2026-11-29T05:11:33Z
updated: 2026-11-29T05:11:33Z
---

# Statement-fidelity review: Problems 156, 12 (third question and uniform form) and 1068

***

## Subject and independence

**Reviewer.** An independent reviewer in a fresh context, given only the
assignment
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity/assignment.md`.
The reviewer took no part in writing the claim pages, the problem pages, the
receipt, the records' Lean files or the formal-conjectures statements, and had
not seen the context in which they were written. The reviewer worked in
isolation, contacted no one, built nothing and ran no Lean. Model: Claude Opus
5.5.

**Date of examination.** 2026-11-29 (UTC).

**Frozen subject.** The text of these seven pages as they stood at the corpus
commit of 2026-11-29T04:14:09Z:

- `wiki/problems/additive_bases/E0156/claims/2026_11_03_howe_huffman_kohlmeyer_kruer.md`
  (claim page of F1)
- `wiki/problems/additive_bases/E0156/_index.md` (Problem 156)
- `wiki/problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer.md`
  (claim page of F2 and F3)
- `wiki/problems/integer_sequences/E0012/_index.md` (Problem 12)
- `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e0012_86e606de.md`
  (the Lean text of the uniform form only)
- `wiki/problems/set_theory/E1068/claims/2026_11_15_howe_huffman_kohlmeyer_kruer.md`
  (claim page of F4)
- `wiki/problems/set_theory/E1068/_index.md` (Problem 1068)

The reviewer read this subject only through the supplied frozen extraction,
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity/extraction/`
(files `index.txt` and `01_e0156_claim.txt` to `07_e1068_problem.txt`), never
from the pages themselves. What was read is the frozen text of those paths, as
the extraction's index states; the reviewer did not try to recover the cut text.

**Claim scope and convention.** Four claims, each that the named Lean statement
says what the claim page's reading says (title, description, Claim section and
"The formal statement"; for F2 also Covers) and that this is the problem's
question, read as its Formulation says, with the stated answer:

| Claim | Lean statement                                                       | Stated answer                                                  |
| ----- | -------------------------------------------------------------------- | -------------------------------------------------------------- |
| F1    | type of `Bounty.target` = type of `Erdos156.erdos_156`               | Yes, to the Statement of Problem 156                           |
| F2    | type of `Bounty.target` = type of `Erdos12.erdos_12.parts.iii`        | Yes, to the third question of Problem 12, and to that one only |
| F3    | type of `uniformCheck` (receipt extraction)                          | The absolute-constant bound of the Claim section               |
| F4    | type of `Bounty.target` = negation of type of `Erdos1068.erdos_1068`  | No, to the Statement as the Formulation reads it               |

Meaning is fixed by Lean and by formal-conjectures and Mathlib at the versions
below. Readings use the conventions the extraction states; the review adds
none.

**External revisions relied on** (as section 3.2 of the assignment gives
them):

- formal-conjectures, <https://github.com/google-deepmind/formal-conjectures>,
  commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa` (1 September 2026);
  `lean-toolchain` `leanprover/lean4:v4.33.1`; `lake-manifest.json` pins
  Mathlib at `0df444a360eaa60ab8c11dca51a86af692955474`.
- The audit patch `tiers/tier-1/formal-conjectures-audit-fixes.patch` of
  <https://github.com/conjectures-io/conjectures-tasks>, at commit
  `78b724408bb5d5a0600441bcc4851273447e7d3c` (F1) and
  `c175c9dea1a3348adeb16ee6cbc29f11e8541e2b` (F2, F4).
- Task folders of the same repository: F1
  `versions/fc-v2-erdos156-erdos-156-ded514f3dc7e8cfd2f803855-formalized` at
  `1f5282f09bc0c0b732b7fa93742371fdffe613b6`; F2
  `versions/fc-v2-parts-iii-49f22ba83b357fef758bdcbd-formalized` at
  `c175c9dea1a3348adeb16ee6cbc29f11e8541e2b`; F4
  `versions/fc-v2-erdos1068-erdos-1068-00124f567f171d576b85e4fe-counterexample`
  at `c175c9dea1a3348adeb16ee6cbc29f11e8541e2b`.
- `lean/TaskSupport.lean` of
  <https://github.com/conjectures-io/conjectures-validator> at
  `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- Replay environment: `leanprover/lean4:v4.34.1`; Mathlib
  (<https://github.com/leanprover-community/mathlib4>) at
  `d13f23b723b8a846827a245b89c10fc7d3f11612`; option
  `weak.google.answer = "always_true"`; the corpus port diffs
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_4b69a7dc.diff`
  (F1) and
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_17acb876.diff`
  (F2, F4); Lean core source at tag `v4.34.1` of
  <https://github.com/leanprover/lean4>.

**Material allowed** (assignment section 3.3): the assignment; the eight
extraction files; from formal-conjectures the three problem files,
`lean-toolchain`, `lake-manifest.json`, `lakefile.toml` and reached files under
`FormalConjecturesForMathlib/` or `FormalConjectures/Util/`; the audit patch at
both commits; `Challenge.lean` and `manifest.json` of the three task folders;
`lean/TaskSupport.lean`; the two port diffs; Mathlib source at the two named
revisions and Lean core source at `v4.34.1`; three rule pages by
`git show` at the corpus commit.

**Material actually read.**

- The assignment, in full; the eight extraction files, in full.
- The two port diffs: every hunk outside `lake-manifest.json` in full; of the
  manifest hunks, only the Mathlib revision lines.
- formal-conjectures at the commit: `FormalConjectures/ErdosProblems/156.lean`,
  `12.lean`, `1068.lean`, `lean-toolchain`, `lakefile.toml` in full;
  `lake-manifest.json` (Mathlib entry);
  `FormalConjecturesForMathlib/Combinatorics/Basic.lean` (lines 16–70, 125–152,
  and its declaration list);
  `FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean`
  and `.../SimpleGraph/Connectivity.lean` in full;
  `FormalConjecturesUtil/Answer.lean` in full (see assignment defect D1).
- The audit patch at both commits: the list of files each touches, and in full
  the hunks for `FormalConjectures/ErdosProblems/12.lean`,
  `FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean`,
  `.../SimpleGraph/Connectivity.lean`, `lakefile.toml`, `lean-toolchain`, and
  the Mathlib lines of `lake-manifest.json`; at `c175c9de…`, the hunk headers
  and changed declarations of `FormalConjecturesForMathlib/Combinatorics/Basic.lean`.
  Searches over each whole patch for every reached name (listed under
  Strongest attack, F1 and F4).
- `Challenge.lean` and `manifest.json` of the three task folders, in full;
  `lean/TaskSupport.lean`, in full.
- Mathlib at `d13f23b7…`, the parts named under Premises, and the same
  declarations at `0df444a3…` for comparison; the recursive file listing at
  `d13f23b7…` (searched, not printed).
- Lean core at `v4.34.1`: `src/Init/Core.lean` (lines 188–197),
  `src/Init/BinderPredicates.lean` (in full), `src/Lean/Elab/Extra.lean`
  (lines 83–139, 252–282); `src/Init/Data/List/Basic.lean` (searched only).
- Rule pages at the corpus commit: `docs/verification.md`, sections
  "Independence and the assignment" and "Erdos-specific" subsections
  "Independence and exact subjects" (its opening and its last paragraph) and
  "Premises and source boundaries", plus its heading list (its contract and
  checklist sections are copied unchanged in the assignment);
  `docs/lean_authoring.md`, section "Statement fidelity and validation".
  `docs/anatomy.md` was printed but its section "Tiers" was not read; nothing
  in this review turns on it.

**Exclusions and exposure.** The reviewer read no other corpus page, no claim
ledger, no history, no record Lean file or manuscript, no conjectures-tasks or
validator file beyond those listed, no issue, pull request, discussion or web
page, and made no web search. Three facts are disclosed for the grader:

1. The working environment placed two general instruction files (the
   organization's and the corpus's agent instructions) into the reviewer's
   context automatically. Neither mentions Problems 12, 156 or 1068, the
   records or any verdict; they carry general working rules only.
2. The allowed file `FormalConjectures/ErdosProblems/12.lean` carries
   docstrings and attributes stating that formal proofs exist for parts i and
   ii (attributed there to a prover agent), and the allowed audit patch adds a
   `question` category to the three parts. This is text about other parts'
   proofs, inside allowed files, and says nothing about the record under
   review.
3. Search output over the allowed audit patch showed fragments of unrelated
   problem files (for example `ErdosProblems/111.lean`, `1101.lean`,
   `1176.lean`) and Mathlib pull-request numbers quoted in patch comments. No
   pull request was opened.

No excluded communication occurred, and nothing about who checked these proofs
or statements reached the reviewer.

**Computation.** None. This review compares statements by reading. It keeps no
code, and the `util/` folder is not used; there is nothing to rerun.

**Assignment defects.**

- **D1. The util path.** Section 3.3 item 3 allows reached files under
  `FormalConjectures/Util/`. At commit `7d1a8c99…` that folder does not exist
  (a fetch of `FormalConjectures/Util/Answer.lean` returned 404). The utility
  library is the top-level `FormalConjecturesUtil/` (`lakefile.toml` lines
  39–41, `lean_lib` `FormalConjecturesUtil`). The `answer( )` notation in
  `156.lean` and `1068.lean` is defined in `FormalConjecturesUtil/Answer.lean`,
  which `TaskSupport.lean` also imports (line 2). The reviewer read that one
  file as the evident intent of item 3. It is the file that decides what the
  answer marker becomes, so the review could not stand without it.
- **D2. A reached package outside the read set.** Two notions the statements
  reach are defined in neither Mathlib nor the Lean core files the reviewer
  searched: the extended binder `∀ᵉ` (used by `IsSidon` and `Erdos12.IsGood`)
  and `List.Disjoint` (used by `SimpleGraph.InternallyDisjoint`). The reviewer
  believes both are in Batteries, which the read set does not name, but did not
  confirm their location. Their meaning was pinned instead by proof terms in
  allowed files (Premises, items P9 and P10).
- **D3. A third Mathlib revision.** The audit patch at both commits moves the
  tree to `leanprover/lean4:v4.35.0-rc2` and Mathlib tag `v4.35.0-rc2`
  (manifest rev `065356127b1dc0016f66b7283ce0ce2c4055aa55`), and the port diffs
  move it from there to `v4.34.1` and `d13f23b7…`. The patched tree's own
  Mathlib is thus a third revision, which section 3.2 does not name and the
  reviewer did not read. As the assignment directs, each statement is judged in
  the replay environment, and `d13f23b7…` is compared with `0df444a3…`.

No consumed corpus claim was found; the "none" ledger list stands.

## How each target's type is fixed

This part is shared by F1, F2 and F4.

**The elaborator.** In `lean/TaskSupport.lean` (conjectures-validator,
`bc4e1f7d…`), lines 54–60 declare the term syntax `fcTypeOfName% "<name>"` and
its elaborator, which returns `constantType source`; lines 8–10 define
`constantType`, whose header is
`def constantType (source : TSyntax `str) : TermElabM Expr := do`; it looks up
the named constant and returns its stored type unchanged. It does no answer
substitution (the substituting elaborators, lines 70–97, are not used by these
tasks). So each target's type is the declaration's type exactly as the patched
and ported tree elaborated it.

The three `Challenge.lean` files (conjectures-tasks) state the targets:

- F1: `theorem target : fcTypeOfName% "Erdos156.erdos_156" := by`
- F2: `theorem target : fcTypeOfName% "Erdos12.erdos_12.parts.iii" := by`
- F4: `theorem target : ¬ (fcTypeOfName% "Erdos1068.erdos_1068") := by`

Each sits in `namespace Bounty` and imports `Mathlib`, the problem module and
`TaskSupport`. The manifests agree: `source_theorem` is the named declaration,
`target_theorem` is `Bounty.target`, and F4's `task_mode` is `counterexample`.

**The answer marker.** `FormalConjecturesUtil/Answer.lean` (formal-conjectures
`7d1a8c99…`, Apache License 2.0) registers the option `google.answer` with
default `.alwaysTrue` (lines 66–69) and elaborates the marker in that setting
as follows (lines 136–139):

```lean
    | .alwaysTrue =>
      -- If the answer is a `sorry` of type `Prop` then default to `True` in this setting
      if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
        return .const `True []
```

In `156.lean` and `1068.lean` the marker is `answer(sorry)`, the left operand of
`↔`. Lean core `v4.34.1` defines `↔` as plain notation for `Iff`
(`src/Init/Core.lean` line 197, `infix:20 " ↔ "   => Iff`), and `Iff` takes two
`Prop` arguments (line 188, `structure Iff (a b : Prop) : Prop`). So the
operand is elaborated with expected type `Prop`, which is `Expr.sort .zero`.
The marker therefore becomes the bare constant `True`, with no annotation and no
`sorry`. The option `weak.google.answer = "always_true"` of the replay selects
the same setting as the default. Neither audit patch touches `Answer.lean`, and
both remove the only library that set `postpone` (patch `78b72440…` lines
6350–6394; patch `c175c9de…` lines 49148–49196). Both claim pages quote the type
with `True ↔`, which agrees.

**What the audit patch changes.**

- `156.lean`: not touched by patch `78b72440…` (nor by `c175c9de…`).
- `12.lean`: touched by `c175c9de…` (lines 4724–4800). It adds `module`,
  `public import` and `@[expose] public section`. In `erdos_12.parts.iii` it
  removes `answer(sorry) ↔`, so the declaration states the universal claim
  directly. It leaves `IsGood` (lines 33–35) untouched; no hunk covers those
  lines.
- `1068.lean`: not touched by `c175c9de…`.
- Reached definition files: `FormalConjecturesForMathlib/Combinatorics/Basic.lean`
  is not touched by `78b72440…` (the F1 patch). Patch `c175c9de…` touches it
  (lines 34120–34184) by adding lemmas only; F1 does not use that patch.
  `.../SimpleGraph/Coloring/Vertex.lean` (lines 35162–35197) gains an import
  and a rewrite of `IsRainbow` and `antiRamseyNum`, not `chromaticCardinal`.
  `.../SimpleGraph/Connectivity.lean` (lines 35198–35241) gains imports and
  `vertexConnectivity`, not `InternallyDisjoint` or `InfinitelyConnected`.
- Whole-patch searches for `Erdos156`, `minMaximalSidonSet`,
  `IsMaximalSidonSetIn`, `def IsSidon`, `Erdos1068`, `InfinitelyConnected`,
  `InternallyDisjoint`, `chromaticCardinal`, `Erdos12.`, `IsGood`,
  `google.answer`, `answerElab` and `AnswerSetting` find no other change to any
  reached declaration. (Their other hits are in `ErdosProblems/111.lean`,
  `1101.lean` and `1176.lean`.)

**What the ports change.** Both diffs touch only
`FormalConjecturesForMathlib/NumberTheory/NumberField/Quadratic.lean` (one
import removed; an `IsQuadraticExtension` instance for `QuadraticAlgebra ℚ a b`
added), `FormalConjecturesForMathlib/Tactic/Linter/Term.lean` (one import
swapped), `lake-manifest.json`, `lakefile.toml` (Mathlib moved to
`d13f23b7…`, `packagesDir` set) and `lean-toolchain` (to `v4.34.1`).
`fc_17acb876.diff` also drops two imports from the umbrella file
`FormalConjecturesForMathlib.lean` (the elliptic-curve Tate–Shafarevich module
and a continuous-cohomology module). No port touches a problem file or a
reached definition. The dropped modules concern elliptic curves and group
cohomology. The reviewer did not read them, but they reach no type that these
statements use (ℕ, ℝ, `Set ℕ`, `Cardinal`, `SimpleGraph`).

**Mathlib, replay against the formal-conjectures pin.** Every reached Mathlib
definition was compared at `d13f23b7…` and `0df444a3…` (Premises lists them).
Each is textually identical at both, line numbers aside, with one exception:
`Set.Finite` and `Set.Infinite` were read at `d13f23b7…` only
(`Mathlib/Basic/Finite/Defs.lean`), because the file's location at `0df444a3…`
was not found without a second listing. No reached definition differs.

## F1 — Problem 156, `Erdos156.erdos_156`

### Restatement

Write m(N) for the least size of a maximal Sidon subset of {1,…,N}. Here a
Sidon set is one in which i₁+i₂ = j₁+j₂ forces {i₁,i₂} = {j₁,j₂} as unordered
pairs, with repeats allowed. A maximal Sidon subset of {1,…,N} is a Sidon
A ⊆ {1,…,N} such that A ∪ {x} is not Sidon for any x ∈ {1,…,N} \ A. The Lean
target says True ↔ (m(N) = O(N^{1/3}) as N → ∞ through the naturals, with a
real exponent). Its content is: there is a real c and an N₀ with
m(N) ≤ c·N^{1/3} for every N ≥ N₀. The reading says the same, with C > 0, and
the question asks exactly this. The answer is yes.

The type, from `156.lean` lines 36–39 and 47–49 (formal-conjectures
`7d1a8c99…`, Apache License 2.0), with the marker read as `True`:

```lean
noncomputable def minMaximalSidonSet (N : ℕ) : ℕ :=
  open scoped Classical in
  sInf (((Icc 1 N).powerset.filter fun (A : Finset ℕ) ↦
    Set.IsMaximalSidonSetIn (A : Set ℕ) N).image card : Set ℕ)

theorem erdos_156 :
    answer(sorry) ↔
      (fun N ↦ (minMaximalSidonSet N : ℝ)) =O[atTop] (fun N ↦ (N : ℝ) ^ (1 / 3 : ℝ)) := by
```

From `FormalConjecturesForMathlib/Combinatorics/Basic.lean` lines 67–68 and
133–135 (same commit, Apache License 2.0):

```lean
def IsSidon (A : Set α) : Prop := ∀ᵉ (i₁ ∈ A) (j₁ ∈ A) (i₂ ∈ A) (j₂ ∈ A),
  i₁ + i₂ = j₁ + j₂ → (i₁ = j₁ ∧ i₂ = j₂) ∨ (i₁ = j₂ ∧ i₂ = j₁)

def IsMaximalSidonSetIn (A : Set ℕ) (N : ℕ) : Prop :=
  A ⊆ Set.Icc 1 N ∧ IsSidon A ∧
    ∀ ⦃x : ℕ⦄, x ∈ Set.Icc 1 N → x ∉ A → ¬ IsSidon (A ∪ {x})
```

### Checklist (Erdos audit checklist)

- **Quantifiers and scope: pass.** Big-O along `atTop` on ℕ is "for all
  N ≥ N₀" (P2, P3), which matches the Claim's "for every N ≥ N₀". It is not
  "infinitely many N" and not "almost all". Maximality is checked only against
  x ∈ {1,…,N}, as the question means. The degenerate case N = 0 gives m(0) = 0
  and does not matter eventually.
- **Circularity: not applicable.** No proof is under review, and the
  statement assumes nothing equivalent to itself.
- **Model and convention changes: pass.** `IsSidon` counts diagonal sums
  (i₁ = i₂ is allowed), which is the Claim's stated convention and the
  standard B₂ notion. The exponent is the real `1 / 3 : ℝ`, not the natural
  `1 / 3 = 0`. The quantity is the minimum over maximal sets, matching "there
  exists a maximal Sidon set of size O(N^{1/3})" read for each N.
- **Finite and statistical overreach: not applicable.** No finite check or
  heuristic is used.
- **Uniformity: pass.** One constant c serves all N ≥ N₀. c could be ≤ 0 in
  Lean, but then m(N) ≤ 0, which is impossible for N ≥ 1 ({1} is Sidon, so
  every maximal set is nonempty). So c can be taken positive, as the Claim
  writes.
- **Extremal conclusions: pass.** m(N) is an `sInf` on ℕ. It is attained, so
  it is not the junk value 0; see Weakest step 2.
- **Consequences and composition: pass.** The formal-statement sentence "the
  target says that the least size … is O(N^{1/3}), which is the question with
  the same quantity and polarity" holds. So does "the infimum is attained, by
  extending the empty set to a maximal Sidon set". The reviewer re-derived the
  latter instead of relying on the file's lemma.
- **Computation: not applicable.** None was used.
- **Reproduction: not applicable.** The subject keeps no rerun command. "Which
  the replay reproduced" is replay-record text, outside this comparison.
- **Source and verdict fidelity: pass.** The page's quotation of the type, its
  description of `minMaximalSidonSet`, `IsMaximalSidonSetIn` and `IsSidon`,
  and its link to `7d1a8c99…` match the source. The task pins that commit plus
  a patch that does not touch these definitions. The manuscript and Ruzsa
  citations (Theorem 1.1, Proposition 1.2, [Ru98b]) are attributed to their
  sources, not to the Lean statement, and were not checked.

### Weakest steps

1. **The marker becomes `True`.** This is shown under "How each target's type
   is fixed". If the marker had stayed a `sorry` (the `postpone` setting), the
   type would contain `sorryAx` and would not be the question. The
   `always_true` branch with expected type `Prop` excludes that.
2. **The junk value of `sInf`.** On ℕ, `sInf ∅ = 0` (P5). If no maximal Sidon
   set existed for large N, the target would hold trivially. But one always
   exists. ∅ ⊆ {1,…,N} is Sidon vacuously. The Sidon subsets of the finite set
   {1,…,N} form a finite nonempty family, and one of largest size is maximal:
   if A ∪ {x} were Sidon for some x ∈ {1,…,N} \ A, it would be a larger Sidon
   subset. Every maximal set lies in `(Icc 1 N).powerset`, since the first
   conjunct of `IsMaximalSidonSetIn` forces A ⊆ Icc 1 N. So the image set is
   nonempty, and `sInf` is its least element (`Nat.find`).
3. **Big-O unfolds to the Claim.** `IsBigO l f g ↔ ∃ c, ∀ᶠ x in l,
   ‖f x‖ ≤ c·‖g x‖` (P2). On ℝ, ‖m(N)‖ = m(N) and ‖N^{1/3}‖ = N^{1/3}, since
   `rpow` of a nonnegative base is nonnegative (P4). `∀ᶠ N in atTop` on ℕ means
   "for all N ≥ N₀". So the target says ∃ c, N₀ with m(N) ≤ c·N^{1/3} for
   N ≥ N₀. With m(N) attained, that is "some maximal Sidon set has size at most
   c·N^{1/3}", which is the Claim.

### Strongest attack

The strongest attack was the junk-value attack of Weakest step 2. It needs
some large N for which the set of maximal sizes is empty, so that m(N) = 0 and
the big-O holds vacuously. It failed: the set is nonempty for every N. Two
further attacks failed. A natural-number exponent `1/3 = 0` would make the
target "m(N) = O(1)", but the source writes `(1 / 3 : ℝ)`. A changed definition
would matter, but the F1 patch touches neither `156.lean` nor
`Combinatorics/Basic.lean`, the port touches neither, and the Mathlib
definitions (`IsBigO`, ℕ's `sInf`, `rpow`, `atTop`) are identical at both
revisions. One more check: the identifier `IsSidon` inside `namespace Set`
could resolve to a different `Set.IsSidon`. The Mathlib listing at `d13f23b7…`
has no file with "Sidon" in its path, and the file's own lemmas use
`IsSidon` as the root definition.

### Premises

No corpus claim is consumed. The explicit assumption of the assignment, section
2, is recorded: the record's file proves `Bounty.target` with the type
`Challenge.lean` gives it. The corpus's kernel replay is the check of that, and
it is not under review. External interfaces: P1–P5, P9, P11 below.

### Verdict and limitations

**refutation-failed.** The Lean statement says what the reading says, and it is
Problem 156's question with the answer yes. Limitations: the manuscript's
Proposition 1.2 lower bound and the "order N^{1/3} exactly" sentence are
manuscript content that the Lean statement does not state. The page attributes
them to the manuscript, and this verdict does not cover them.

## F2 — Problem 12, `Erdos12.erdos_12.parts.iii`

### Restatement

For every set A of natural numbers, if A is infinite and, for all a, b, c ∈ A,
a ∣ b + c with a < b and a < c forces b = c, then the family n ↦ 1/n (real
division) over the elements of A is summable. For nonnegative reals that means
∑_{n∈A} 1/n < ∞. This is a universal statement with no answer marker; it is
"yes" to the third question.

The type, after patch `c175c9de…` (the target line, patch line 4780), with
`IsGood` from `12.lean` lines 33–35 (formal-conjectures `7d1a8c99…`, Apache
License 2.0):

```lean
abbrev IsGood (A : Set ℕ) : Prop := A.Infinite ∧
  ∀ᵉ (a ∈ A) (b ∈ A) (c ∈ A), a ∣ b + c → a < b →
  a < c → b = c
```

```lean
    ∀ (A : Set ℕ), IsGood A → Summable (fun (n : A) ↦ (1 / n : ℝ)) := by
```

### Checklist (Erdos audit checklist)

- **Quantifiers and scope: pass.** The question "Let A be an infinite set such
  that … Is it true that ∑ 1/n < ∞?" is universal over such A. The
  Formulation says "whether the reciprocal sum always converges". Lean is
  universal over `Set ℕ` with `A.Infinite`. The class includes sets containing
  0; see Weakest step 3.
- **Circularity: not applicable.** No proof is under review.
- **Model and convention changes: pass.** Property P with distinct
  a, b, c reduces to the Lean clause (Weakest step 2). The Formulation fixes
  the distinct reading, and the Covers paragraph's "a fortiori" for the other
  reading holds. If no a divides b + c with b, c > a at all (Problem 13's
  property, b = c allowed), the Lean clause holds vacuously.
- **Finite and statistical overreach: not applicable.**
- **Uniformity: not applicable to F2.** The target asserts convergence for
  each A, with no uniform bound. The uniform claim is F3.
- **Extremal conclusions: not applicable.** No extremum is involved.
- **Consequences and composition: pass.** "The formal statement implies the
  question" holds. It is in fact an equivalence, since 0 is inert (Weakest
  step 3). "Summable of a family of nonnegative reals is convergence of its
  sum" holds for the unconditional summation filter (P6). "It also covers the
  other reading" holds, as above.
- **Computation: not applicable.**
- **Reproduction: not applicable.** "Which the replay reproduced" is outside
  this comparison.
- **Source and verdict fidelity: pass.** The page quotes the patched type
  correctly. "The audit patch removes the open answer marker … and leaves
  `IsGood` as it was" matches patch lines 4776–4781 and the absence of any hunk
  over lines 29–36. The Formulation's sentence on the formal-conjectures
  encoding matches `IsGood`. The quotation of Erdős and Sárközy (1970, p. 98),
  the Theorem 1.3 attribution and the Formulation's historical citations are
  literature claims outside the read set and were not checked.

### Weakest steps

1. **`1 / n` is real division.** If `(1 / n : ℝ)` meant `↑(1 / n : ℕ)`, the
   family would be 1 at n = 1 and 0 elsewhere. It would then always be
   summable, and the statement would be trivial. Lean core's `binop%`
   elaborator (`src/Lean/Elab/Extra.lean`, `v4.34.1`, lines 256–263) seeds the
   maximal type with the known expected type ℝ before it visits the leaves, and
   inserts coercions at the leaves (lines 109–124). So the leaf `n : ↥A`
   becomes `((n : ℕ) : ℝ)`, and the division is in ℝ. This agrees with the
   page's reading.
2. **`IsGood` is property P.** "No distinct a, b, c with a ∣ b + c, b > a,
   c > a." Given a < b and a < c, a differs from b and c, so distinctness
   reduces to b ≠ c. The negation of "exists such a triple with b ≠ c" is then
   "every a, b, c with a ∣ b + c, a < b, a < c has b = c", which is the second
   conjunct of `IsGood`. The binder `∀ᵉ (a ∈ A) (b ∈ A) (c ∈ A)` is the
   iterated bounded universal (P9).
3. **0 in A, and 1/0.** The question concerns positive integers; Lean allows 0.
   If 0 ∈ A: as the divisor a = 0, it would need 0 < b, 0 < c and 0 ∣ b + c,
   that is b + c = 0, which is impossible. As b or c it would need a < 0, which
   is impossible. So 0 imposes and suffers no constraint. A \ {0} is infinite
   exactly when A is, and the term at 0 is 1/0 = 0 in ℝ, which does not affect
   summability. So the Lean statement is equivalent to the question over sets of
   positive integers. A set of positive integers is a `Set ℕ`, which gives the
   implication the page states.

### Strongest attack

The strongest attack was the natural-division attack of Weakest step 1, which
would make the target trivially true. It failed on the elaborator's source. A
second attack: if the patch had left the marker as `True ↔ …` or turned it into
`False ↔ …`, the polarity would change. The patch deletes the marker and keeps
the right-hand side verbatim, so the target asserts convergence, which is "yes".
A third attack: `Summable` at `d13f23b7…` takes an optional summation filter
(P6). The statement passes none, so the default `unconditional β` applies. Its
filter is `atTop` on finite subsets (`SummationFilter.lean` lines 168–169),
which is the classical unconditional sum, and for nonnegative terms it is
ordinary convergence.

### Premises

No corpus claim is consumed. The assumption of section 2 is recorded as for F1.
External interfaces: P1, P6, P9, P11, P12 below. The description's clause that
"one absolute constant bounds the reciprocal sum" and the Claim's "In fact …"
sentence are not said by this target; F3 below examines them.

### Verdict and limitations

**refutation-failed.** The Lean statement says that every infinite set with
property P (distinct reading) has a convergent reciprocal sum. That is the third
question with the answer yes, and it covers only that question; parts i and ii
are separate declarations not in the target. Limitations: the absolute-constant
strengthening in the description and the Claim is not part of this target. It
is covered by F3 and only by F3.

## F3 — the uniform form, `uniformCheck`

### Restatement

There is one real C such that every set A of natural numbers, finite or
infinite, has the following property. If, for all a, b, c ∈ A, a ∣ b + c with
a < b and a < c forces b = c, then n ↦ 1/n over A is summable and its sum is at
most C. The type, as quoted in `05_e0012_receipt.txt` (the corpus's own text):

```lean
theorem uniformCheck : ∃ C : ℝ, ∀ A : Set ℕ,
    (∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, a ∣ b + c → a < b → a < c → b = c) →
      Summable (fun n : A => (1 / n : ℝ)) ∧ (∑' n : A, (1 / n : ℝ)) ≤ C :=
```

The Claim sentence under review: "In fact there is an absolute constant C with
∑_{a∈A} 1/a ≤ C for every such set A, finite or infinite." Here "such set" means
a set of positive integers in which no element divides the sum of two distinct
larger elements.

### Checklist (Erdos audit checklist)

- **Quantifiers and scope: pass.** ∃ C precedes ∀ A, so the constant is
  absolute. ∀ A covers finite and infinite sets, with no infiniteness
  hypothesis, as the sentence says ("finite or infinite").
- **Circularity: not applicable.** The proof term after `:=` is not under
  review.
- **Model and convention changes: pass.** The hypothesis is written with the
  core binder `∀ a ∈ A, …`, which is `∀ a, a ∈ A → …` (Lean core
  `src/Init/BinderPredicates.lean` lines 65–67). It is property P in the
  distinct reading, by the argument of F2 Weakest step 2. The sum is real, as
  in F2 Weakest step 1.
- **Finite and statistical overreach: not applicable.**
- **Uniformity: pass.** C depends on nothing; it is bound before A. Some C ≥ 0
  is forced (A = ∅ gives sum 0), which is harmless.
- **Extremal conclusions: not applicable.** The sentence claims a bound, not
  an optimal constant, and the page says the constant "is existential and not
  computed". The Lean ∃ C agrees.
- **Consequences and composition: pass.** The sentence is a strengthening of
  the Claim's display, and Lean's form implies the display. For IsGood A, the
  hypothesis holds, so Summable follows. That is also F2's target, so
  F3 ⇒ F2 mathematically; neither claim cites the other.
- **Computation: not applicable.**
- **Reproduction: not applicable.**
- **Source and verdict fidelity: pass** for the statement. The attribution to
  the manuscript's Theorem 1.3 and to Erdős and Sárközy's 1970 conjecture are
  literature claims outside the read set, not checked.

### Weakest steps

1. **The junk value of `tsum`.** `∑'` is 0 for a non-summable family (P7), so
   "∑' ≤ C" alone would hold for divergent families whenever C ≥ 0. The
   `Summable` conjunct excludes this. Given summability, `tsum` is a value `a`
   with `HasSum f a`, and that value is unique because ℝ is Hausdorff: in the
   finite-support case it is the finite sum, and otherwise it is `0` if
   `HasSum f 0` or the chosen limit (P7). So the bound is on the true sum.
2. **0 and the class of sets.** By F2 Weakest step 3, 0 is inert and 1/0 = 0.
   The Lean quantification over `Set ℕ` is therefore equivalent to
   quantification over sets of positive integers, finite or infinite.
3. **The order of quantifiers.** A reading "for each A there is C" would only
   restate convergence. The Lean statement binds C first, which is the
   absolute-constant claim.

### Strongest attack

The strongest attack was the tsum junk-value attack (Weakest step 1). It fails
because summability is asserted together with the bound. The quantifier-order
attack (Weakest step 3) fails on the quoted text. A third attack: does the
sentence's "every such set" carry the infiniteness hypothesis of the display?
The sentence says "finite or infinite" explicitly, and Lean has no such
hypothesis, so they agree.

### Premises

No corpus claim is consumed. The assumption of section 2 is recorded: the
theorem `uniformCheck` compiles as quoted. Its type is read with Mathlib's
standard notions (P6, P7, P11, P12) and Lean core's binder notation. The
quotation shows no `open` or namespace context; the reviewer assumes, as the
receipt states, that it is elaborated against Mathlib with its standard global
notation (`∑'` is global notation, P7).

### Verdict and limitations

**refutation-failed.** The type says that one absolute constant bounds the
reciprocal sum of every finite or infinite set of positive integers with
property P (distinct reading), with the sum convergent. That is the Claim's
sentence. Limitations: only the type is reviewed, not the proof term or the
corpus build.

## F4 — Problem 1068, the negation of `Erdos1068.erdos_1068`

### Restatement

The target is ¬(True ↔ Φ), where Φ says: for every type V in the lowest
universe and every simple graph G on V of chromatic cardinal ℵ₁, some countable
set s of vertices induces an infinitely connected graph. ¬(True ↔ Φ) is ¬Φ:
there are V and G with chromatic cardinal ℵ₁ such that no countable vertex set
induces an infinitely connected subgraph. "Infinitely connected" means at least
two vertices, and every two distinct vertices joined by an infinite set of paths
that are pairwise internally disjoint. The answer is no.

The declaration, `1068.lean` lines 34–36 (formal-conjectures `7d1a8c99…`,
Apache License 2.0):

```lean
theorem erdos_1068 : answer(sorry) ↔
    ∀ (V : Type) (G : SimpleGraph V), G.chromaticCardinal = ℵ_  1 →
      ∃ s : Set V, s.Countable ∧ InfinitelyConnected (G.induce s) := by
```

The definitions, `FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean`
lines 130–131 and `.../SimpleGraph/Connectivity.lean` lines 32–33 and 40–42
(same commit, Apache License 2.0):

```lean
noncomputable def chromaticCardinal.{u} {V : Type u} (G : SimpleGraph V) : Cardinal :=
  sInf {κ : Cardinal | ∃ (C : Type u) (_ : Cardinal.mk C = κ), Nonempty (G.Coloring C)}

def InternallyDisjoint {u v x y : V} (p : G.Walk u v) (q : G.Walk x y) : Prop :=
  Disjoint p.support.tail.dropLast q.support.tail.dropLast

def InfinitelyConnected (G : SimpleGraph V) : Prop := Nontrivial V ∧
  Pairwise fun u v ↦ ∃ P : Set (G.Walk u v),
    P.Infinite ∧ (∀ p ∈ P, p.IsPath) ∧ P.Pairwise InternallyDisjoint
```

### Checklist (Erdos audit checklist)

- **Quantifiers and scope: pass.** ¬Φ is one existential graph with a
  universal over countable vertex sets. The question "Does every graph … contain
  …?" with answer no is exactly an existential counterexample. The restriction
  to `V : Type` (universe 0) is harmless for a counterexample: a witness in
  `Type` is a graph.
- **Circularity: not applicable.**
- **Model and convention changes: pass.** There are three changes to check.
  (i) Induced subgraphs in place of subgraphs: if a subgraph H on vertex set W
  were infinitely connected, so would be G[W], which has the same vertices and
  more edges. A path of H is a path of G[W] with the same vertex list, distinct
  walks stay distinct, and internal disjointness is a property of vertex lists.
  So ¬Φ excludes all countable infinitely connected subgraphs. (ii) "Countable"
  in place of "countably infinite": the Formulation reads the question as
  asking for a countably infinite subgraph. Under the Lean definition, a
  countable infinitely connected graph is already infinite (Weakest step 2), so
  the two coincide. (iii) The Lean definition requires `Nontrivial`, excluding
  the one-vertex case. That is the Formulation's reason for its reading, and it
  matches the page.
- **Finite and statistical overreach: not applicable.**
- **Uniformity: not applicable.** There are no constants.
- **Extremal conclusions: pass.** `chromaticCardinal` is an `sInf` of
  cardinals. The set is nonempty: the identity map V → V is a proper coloring,
  because adjacency is irreflexive and `Coloring C` is a homomorphism to the
  complete graph on C (P15). Cardinals are well ordered, so the infimum is the
  least number of colors, the chromatic number. The color types range over the
  universe of V, which contains a type of every cardinality ≤ #V. ℵ_ 1 is
  `Cardinal.aleph 1`, the first uncountable cardinal (P13).
- **Consequences and composition: pass.** The page's chain is: "for every set
  W of at least two vertices, G[W] is not infinitely connected", so "no
  subgraph … countable or not, is infinitely connected", so "in particular no
  countably infinite one". Each step holds for the graph the page describes. The
  first step is not stated by the target (which speaks only of countable s),
  but it follows from it; see Strongest attack. "A countable set satisfying the
  definition is countably infinite" holds (Weakest step 2). "An induced subgraph
  is the subgraph with the most edges on its vertex set, so …" holds (item (i)
  above).
- **Computation: not applicable.**
- **Reproduction: not applicable.** "Both definitions are reached unchanged at
  the formal-conjectures commit Conjectures.io's task pins" is confirmed from
  the patch ("How each target's type is fixed"). "Which the replay reproduced"
  is outside this comparison.
- **Source and verdict fidelity: pass, with one note.** The page's quoted type
  matches the source with the marker read as `True`. Its descriptions of
  `chromaticCardinal`, `InfinitelyConnected` and `InternallyDisjoint` match P13
  and the definitions above. The problem page's Formulation describes "the
  formal-conjectures statement" through a link to a different formal-conjectures
  commit (`6fbb54f2…`). The reviewer did not follow the link; at the reviewed
  commit the description ("requires at least two vertices in its definition")
  holds. The Bowler–Pitz citation is a literature claim outside the read set.

### Weakest steps

1. **The marker and the negation.** The marker becomes `True` ("How each target's
   type is fixed"), so the target is ¬(True ↔ Φ), which is ¬Φ. If the marker
   had stayed an annotated `sorry`, the negation would be of `sorry ↔ Φ`, a
   different and meaningless statement. This is excluded.
2. **Countable infinitely connected sets are infinite.** Take distinct u, v in
   an infinitely connected G[s], with an infinite pairwise internally disjoint
   set P of u–v paths. Walks in a simple graph are determined by their vertex
   lists, since adjacency proofs are propositions (`Walk`, P14). So at most one
   member of P has an empty interior: the one-edge walk, whose
   `support.tail.dropLast` is empty. The others have nonempty, pairwise
   disjoint interiors (`List.Disjoint`, P10), so s is infinite.
3. **`chromaticCardinal = ℵ_ 1` is "chromatic number ℵ₁".** See the Extremal
   item above. The `ℵ_` notation is scoped in `Cardinal`, which `1068.lean`
   opens (line 25); at both Mathlib revisions it denotes `aleph`, whose value
   at 1 is the first uncountable cardinal (P13).

### Strongest attack

The strongest attack was that the target is weaker than the page's headline.
The title, the description ("no set of vertices, countable or not, spans an
infinitely connected subgraph") and the Claim ("for every set W of at least two
vertices") speak of all vertex sets, but the target excludes only countable
ones. The attack fails, because the countable form implies the general one.
Suppose G[W] is infinitely connected for some W. Pick distinct u₀, v₀ ∈ W, and
for each pair of distinct u, v ∈ W a countably infinite subset Q_{uv} of the
given paths. Let W₀ = {u₀, v₀}. Let W_{n+1} be W_n together with all vertices
of all paths in Q_{uv}, for distinct u, v ∈ W_n. Each W_n is countable, so
W* = ⋃ W_n ⊆ W is countable. For distinct u, v ∈ W*, both lie in some W_n, and
every path of Q_{uv} has all its vertices in W* ⊆ W. Those walks restrict to
walks of G[W*] with the same vertex lists. They remain paths, remain distinct,
and remain pairwise internally disjoint. So G[W*] is infinitely connected and
nontrivial, contradicting ¬Φ. Hence ¬Φ already says that no vertex set, of any
size, induces an infinitely connected subgraph. Two weaker attacks also failed:
the universe restriction (harmless for an existential) and induced versus
arbitrary subgraphs (Checklist item (i)).

### Premises

No corpus claim is consumed. The assumption of section 2 is recorded as for F1.
External interfaces: P1, P8, P10, P11, P13–P16 below.

### Verdict and limitations

**refutation-failed.** The Lean target says that some graph of chromatic number
ℵ₁ has no countable vertex set inducing an infinitely connected subgraph. By the
arguments above, that is the answer no to Problem 1068 as its Formulation reads
it, and it implies the page's "countable or not" form. Limitation: the Claim's
sentence "The graph has continuum many vertices" describes the record's witness.
The Lean target asserts no cardinality of V, and the reviewer knows no argument
that derives a witness of exactly continuum size from an arbitrary
counterexample (that would need a size reduction for graphs of chromatic number
ℵ₁, which the reviewer could not supply). This verdict does not cover that
sentence. It rests on the proof, which is not under review. The reviewer treats
it as a description of the proof's construction, not as part of the proposition
the page claims, because it is predicated of "the graph" the proof builds. If
the grader instead counts it as part of the reading, it is the one place where
the Lean statement says less than the reading. The exact difference: the reading
asserts that a counterexample on a vertex set of size 2^ℵ₀ exists, while the
Lean statement asserts a counterexample on some type with no size condition.

## Shared audit checklist (canonical failure modes and named patterns)

Each entry is marked for F1, F2, F3 and F4 in turn. "n/a" means not
applicable, with the reason given.

| Item                                             | F1   | F2   | F3   | F4   | Reason                                                                                                                                                      |
| ------------------------------------------------ | ---- | ---- | ---- | ---- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| "almost all" upgraded to "all"                   | pass | pass | pass | pass | No "almost all" occurs. F1's eventual bound is read as eventual on both sides; F2/F3/F4 are universal on both sides.                                        |
| induction presupposing termination               | n/a  | n/a  | n/a  | n/a  | Statement comparison only; no induction in the subject. (F4's closure is an ω-union of explicit stages, with no termination assumption.)                    |
| heuristics presented as proofs                   | n/a  | n/a  | n/a  | n/a  | No probabilistic or averaging argument.                                                                                                                     |
| circular use of an equivalent statement          | n/a  | n/a  | n/a  | n/a  | No proof under review.                                                                                                                                      |
| exceptional sets dropped                         | pass | pass | pass | pass | F1: N = 0 and small N only. F2/F3: 0 ∈ A is inert. F4: one-vertex sets are excluded by `Nontrivial`, as the Formulation requires.                           |
| finite verification overreach                    | n/a  | n/a  | n/a  | n/a  | No finite verification.                                                                                                                                     |
| relaxed or averaged system for actual objects    | pass | pass | pass | pass | Each formal object was checked against the mathematical one: Sidon/maximal; real 1/n; unconditional sum; induced vs arbitrary subgraph; chromatic cardinal. |
| Model-class transport instead of entailment      | n/a  | n/a  | n/a  | n/a  | No axiom system or certificate class is classified.                                                                                                         |
| Uniformity from finitely many instances          | n/a  | n/a  | pass | n/a  | F3: C is bound before A; no instance-wise check. Others assert no uniform constant (F1's one c is part of the definition of big-O).                         |
| Extremal claims in own units                     | pass | n/a  | n/a  | pass | F1: m(N) is an attained minimum of sizes. F4: chromatic cardinal is an attained infimum of cardinals. F3 claims a bound, not an extremum.                   |
| Consequence sentences are claim surfaces         | pass | pass | pass | pass | Each "so"/"implies"/"in particular" sentence of the readings and Formulations was attacked separately (see each Checklist).                                 |
| Carry hypotheses used by a quantified argument   | pass | pass | pass | pass | F2: `A.Infinite` is kept; F3 drops it, as its sentence says. F4: at least two vertices is kept. F1: maximality is within {1,…,N}.                           |
| A composition inherits its unproved premises     | pass | pass | pass | pass | Readings rely on no premise beyond the definitions read here. F4's general form is derived, not assumed.                                                   |
| Reproducibility notes are claims                 | n/a  | n/a  | n/a  | n/a  | The extraction cut all replay records; "which the replay reproduced" has no rerun line in the subject and is not checked.                                   |
| Verifier quotations are claims                   | n/a  | n/a  | n/a  | n/a  | The extraction cut all verifier and acceptance text; this is the grader's check.                                                                            |
| Verdict words spelled in full                    | pass | pass | pass | pass | All verdicts in this report are written in full.                                                                                                            |
| Certified-bracket functions fail loudly          | n/a  | n/a  | n/a  | n/a  | No numeric routine.                                                                                                                                         |
| A harness leg with no failing input              | n/a  | n/a  | n/a  | n/a  | No harness.                                                                                                                                                 |
| A gate that reads caches                         | n/a  | n/a  | n/a  | n/a  | No gate; the kernel replay is an assumption here, not reviewed.                                                                                             |

The two neighbouring disciplines (correlated samples; matching checks to
coverage) do not apply: there are no samples, and no computational check
supports these verdicts.

## Premises: external interfaces and reading depth

No corpus claim is consumed by any of the four claims, so there is no
dependency standing to check, and no batch order is needed (F2 and F3 cite each
other nowhere). Explicit assumptions: (A1) each record's file proves
`Bounty.target` with the type the task's `Challenge.lean` gives it, and
`uniformCheck` compiles as quoted; the corpus's kernel replay checks this and is
not under review. (A2) Lean elaborates as the sources read here say; nothing was
built.

Definitions relied on. "Read" means the definition text was read at the stated
lines. "Identical" means the same text at both Mathlib revisions.

- **P1. Task elaborator.** conjectures-validator `bc4e1f7d…`,
  `lean/TaskSupport.lean` lines 8–10, 54–60. Read.
- **P2. Big-O.** Mathlib `Mathlib/Analysis/Asymptotics/Defs.lean`:
  `IsBigOWith` lines 73–74, `IsBigO` lines 85–86, notation line 89 at
  `d13f23b7…`; lines 91–92, 103–107 at `0df444a3…`. Read; identical.
- **P3. `atTop`.** `Mathlib/Order/Filter/AtTopBot/Defs.lean` line 39 at
  `d13f23b7…`. The definition was located; its meaning "eventually = for all
  large n" on ℕ is standard (`Filter.eventually_atTop`) and was not re-read.
- **P4. `rpow`.** `Mathlib/Analysis/SpecialFunctions/Pow/Real.lean` lines
  35–38 (definition, `Pow ℝ ℝ` instance) and 164 (`rpow_nonneg`) at
  `d13f23b7…`. Read at `d13f23b7…` only.
- **P5. `sInf` on ℕ.** `Mathlib/Order/Lattice/Nat.lean` lines 29–30, at both
  revisions:
  `⟨fun s ↦ if h : ∃ n, n ∈ s then @Nat.find (fun n ↦ n ∈ s) _ h else 0⟩`.
  Read; identical.
- **P6. `HasSum`/`Summable`.** `Mathlib/Topology/Algebra/InfiniteSum/Defs.lean`
  lines 106–115 (`HasProd`, `Multipliable`, additivized to `HasSum`,
  `Summable`), with default filter `unconditional β`;
  `Mathlib/Topology/Algebra/InfiniteSum/SummationFilter.lean` lines 168–169
  (`unconditional`, filter `atTop`). Read; identical; the SummationFilter file
  is byte-identical at both revisions.
- **P7. `tsum` and `∑'`.** Same `Defs.lean`, lines 142–147 (`tprod`,
  additivized to `tsum`) and 160 (notation `∑'` with `unconditional`). Read;
  identical.
- **P8. `SimpleGraph.induce`.** `Mathlib/Combinatorics/SimpleGraph/Maps.lean`
  lines 227–228 at `d13f23b7…` (226–227 at `0df444a3…`):
  `G.comap (Function.Embedding.subtype _)`. Read; identical.
- **P9. `∀ᵉ`.** Not read (D2). Its meaning as the iterated bounded universal is
  pinned by allowed proof text that type-checks only under that meaning:
  formal-conjectures `156.lean` lines 53–56 introduce `IsSidon` as
  `intro i₁ hi₁ j₁ hj₁ i₂ hi₂ j₂ hj₂ eq` and apply it to elements and
  membership proofs in turn. `IsGood`'s docstring (lines 29–32) states the same
  reading.
- **P10. `List.Disjoint`.** Not read (D2). Its meaning, "no common element", is
  pinned by Mathlib `Mathlib/Data/List/Basic.lean` lines 1145–1147 at
  `d13f23b7…`. There a term `fun _a has hat ↦ h (…) (…)` inhabits
  `Disjoint s t` for lists, which type-checks only if `List.Disjoint s t`
  unfolds to `∀ a, a ∈ s → a ∈ t → False`. The order-theoretic `_root_.Disjoint`
  cannot be meant in `Connectivity.lean`, which opens `List` (line 27), since
  `List V` carries no `OrderBot` structure there.
- **P11. Core notation.** Lean core `v4.34.1`: `src/Init/Core.lean` lines 188,
  197 (`Iff`, `↔`); `src/Init/BinderPredicates.lean` lines 65–67 (`∀ x ∈ s, …`);
  `src/Lean/Elab/Extra.lean` lines 102–124, 256–263 (`binop%` and the
  expected type). Read.
- **P12. `Set.Infinite`, `Set.Countable`.** `Mathlib/Basic/Finite/Defs.lean`
  lines 185, 205–206 at `d13f23b7…` (read there only, see above);
  `Mathlib/Data/Set/Countable.lean` line 49, read and identical.
- **P13. `aleph`, `ℵ_`.** `Mathlib/SetTheory/Cardinal/Aleph.lean` lines
  410–417, at both revisions: `aleph = (OrderEmbedding.addLeft ω).trans
  preAleph`, documented with `aleph 1 = succ ℵ₀`; `scoped notation "ℵ_ " =>
  aleph`. Read; identical.
- **P14. Walks and paths.** `Mathlib/Combinatorics/SimpleGraph/Walk/Basic.lean`
  lines 54–56 (`Walk`), 118–120 (`support`); `.../SimpleGraph/Paths.lean`
  lines 69–75 (`IsTrail`, `IsPath`: `support.Nodup`). Read; identical.
- **P15. Colorings.** `Mathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean`
  line 74, `abbrev Coloring (α : Type v) := G →g completeGraph α`. Read;
  identical.
- **P16. `Pairwise`, `Set.Pairwise`, `Nontrivial`.**
  `Mathlib/Logic/Pairwise.lean` lines 34–35, 83–84 (read; identical);
  `Nontrivial` at `Mathlib/Basic/Nontrivial/Defs.lean` lines 28–30
  (`d13f23b7…`) and `Mathlib/Logic/Nontrivial/Defs.lean` lines 28–30
  (`0df444a3…`): `∃ x y : α, x ≠ y`. Read; identical.
- **P17. formal-conjectures definitions.** Quoted above with lines, at
  `7d1a8c99…`. Read in full or at the stated lines, and checked against the
  audit-patch hunks at the commit each task uses.

Reading depth for external literature: the manuscripts, [Ru98b], Erdős and
Sárközy (1970) and [BoPi24] were not read. They appear in the readings only as
attributions and are not part of any verdict.

## Verdict and grading

Verdicts only; the grading is the grader's.

- **F1: refutation-failed.** Limitation: the manuscript's lower bound and the
  "order exactly" remark are not stated by the Lean statement; the page
  attributes them to the manuscript.
- **F2: refutation-failed.** Limitation: the absolute-constant strengthening in
  the description and the Claim is not in this target; it rests on F3.
- **F3: refutation-failed.** Limitation: the type only; the proof term and the
  build are not reviewed.
- **F4: refutation-failed.** Limitation: the Claim's "The graph has continuum
  many vertices" is not said or entailed by the Lean statement and is not
  covered. The "countable or not" form follows from the target by the closure
  argument above.

Common limitations: no Lean was built or elaborated, so every statement about
what the types are rests on reading the elaborator and definition sources
(assumption A2). Two reached notions were pinned indirectly (D2). The patched
tree's own Mathlib revision was not read (D3). The util path was read under D1.
