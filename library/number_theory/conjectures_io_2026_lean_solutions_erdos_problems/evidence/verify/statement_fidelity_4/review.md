---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_4/review
title: "Statement fidelity of four Conjectures.io targets (96, 653, 416, 1062)"
desc: |
  The reviewer's report of 2026-11-29 comparing four Conjectures.io task
  targets, for Problems 96, 653, 416 and 1062, with their claim pages' readings
  and their problems' questions: verdict refutation-failed for each of the four
  claims, with four wording findings left outside its verdicts and two defects
  of its assignment disclosed.
created: 2026-11-29T07:05:43Z
updated: 2026-11-29T07:05:43Z
---

# Statement fidelity of four Conjectures.io targets (96, 653, 416, 1062)

***

## Subject and independence

**Reviewer.** An independent reviewer working in a fresh context, given only
the assignment, isolated from the authors of the claim pages, the problem
pages, the Lean files and the formal-conjectures statements, and from the
context in which they were written. The reviewer took no part in writing any
of them. Model: Claude Opus 5.5. A grader distinct from the reviewer and the
authors grades this report.

**Date of examination.** 2026-11-29 (UTC).

**Frozen subject.** The text of these eight pages as they stood at the corpus
commit of 2026-11-29T05:53:48Z, cut on 2026-11-29 (UTC):

- `wiki/problems/distance_problems/E0096/claims/2026_09_10_kruer_kohlmeyer.md`
  (claim page of F1)
- `wiki/problems/distance_problems/E0096/_index.md` (Problem 96)
- `wiki/problems/distance_problems/E0653/claims/2026_09_15_gus.md` (claim
  page of F2)
- `wiki/problems/distance_problems/E0653/_index.md` (Problem 653)
- `wiki/problems/arithmetic_functions/E0416/claims/2026_09_14_kruer_kohlmeyer.md`
  (claim page of F3)
- `wiki/problems/arithmetic_functions/E0416/_index.md` (Problem 416)
- `wiki/problems/integer_sequences/E1062/claims/2026_09_21_jenw1n.md` (claim
  page of F4)
- `wiki/problems/integer_sequences/E1062/_index.md` (Problem 1062)

I read the subject only through the supplied extraction,
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_4/extraction/`
(its `index.txt` and the eight files `01_e0096_claim.txt` to
`08_e1062_problem.txt`). What I read is the frozen text of those paths, with
the extraction's marked cuts. I did not try to recover cut text.

**Claims and conventions.** Each of F1 to F4 claims that the Lean statement of
its row says what the claim page's reading says, and that it is the problem's
question with the stated answer: F1, `¬` of the type of `Erdos96.erdos_96`,
answer no to Problem 96; F2, the type of `Erdos653.erdos_653`, answer yes to
Problem 653; F3, the type of `Erdos416.erdos_416.parts.i`, answer yes to the
first question of Problem 416 only; F4, the type of
`Erdos1062.erdos_1062.parts.ii`, answer yes to the second question of Problem
1062, and the first only as far as the Scope paragraph says. The meaning of
each Lean statement is fixed by Lean, formal-conjectures, Mathlib and their
dependencies at the revisions below; the readings use the conventions the
extraction states. No convention is added.

**External revisions relied on.**

- formal-conjectures (<https://github.com/google-deepmind/formal-conjectures>)
  at `7d1a8c9912747679d0093f6d1216420c33ee5ffa` (1 September 2026), whose
  `lean-toolchain` reads `leanprover/lean4:v4.33.1` and whose
  `lake-manifest.json` pins Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`
  and Batteries `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d`; and, for the
  comparison in F2 only, at `6fbb54f24ccc2e64dcfaffc28c58950e377110d2`.
- The audit patch `tiers/tier-1/formal-conjectures-audit-fixes.patch` of
  <https://github.com/conjectures-io/conjectures-tasks> at
  `7af5c26410631a213de97a3d327a5fac8ad9ca14`. The tasks' tree, which the task
  manifests call `8432eac998110a563e03df65a28c117e97c8c142`, is the commit
  above with this patch applied (taken from the assignment; see Premises).
- The task folders of conjectures-tasks: `pool/tier-1/erdos-96-counterexample`
  at `c47124e63e99200e48ffde0c00d4754a8cc15f2a`; and
  `pool/tier-1/erdos-653-formalized`,
  `pool/tier-1/erdos-416-parts-i-formalized` and
  `pool/tier-1/erdos-1062-parts-ii-formalized` at
  `275ef4824c41d41f97ac4e9fff95ca471de9341d`.
- `lean/TaskSupport.lean` of
  <https://github.com/conjectures-io/conjectures-validator> at
  `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- The replay environment: `leanprover/lean4:v4.34.1`, Mathlib
  `d13f23b723b8a846827a245b89c10fc7d3f11612`, Batteries
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`, option
  `weak.google.answer = "always_true"`, and the corpus's port diff
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_8432eac9.diff`.
- Lean core source at the tags `v4.34.1` and `v4.33.1` of
  <https://github.com/leanprover/lean4>.

**Proof, code and inputs.** None. The proofs are not under review; this review
compares statements by reading, runs no computation, builds nothing and keeps
no support files. There is no rerun command because there is no computation.

**Material allowed.** Section 3.3 of the assignment: the assignment; the nine
extraction files; the formal-conjectures files named there at the two commits;
the audit patch and the eight task files; the validator's
`lean/TaskSupport.lean`; the port diff; Mathlib, Batteries, other pinned
dependencies and Lean core source at the stated revisions; and three rule
pages of the corpus by `git show` at the commit of 2026-11-29T05:53:48Z.

**Material actually read.**

- The assignment, and the nine extraction files in full.
- `docs/verification.md` in full; `docs/lean_authoring.md`, section
  "Statement fidelity and validation"; `docs/anatomy.md`, section "Tiers"
  (each obtained by the one allowed `git show` command; of the other sections
  I read only the heading lines).
- formal-conjectures at `7d1a8c99…`: `FormalConjectures/ErdosProblems/96.lean`,
  `653.lean`, `416.lean` and `1062.lean` in full; `lean-toolchain`;
  `lake-manifest.json` (its url, name and rev lines); `lakefile.toml` in full;
  `FormalConjecturesUtil/Answer.lean` in full;
  `FormalConjecturesForMathlib/Geometry/Metric.lean` in full;
  `FormalConjecturesForMathlib/Geometry/2d.lean`, lines 1–36, 50–84 and
  205–222 and a search of its declaration lines;
  `FormalConjecturesForMathlib/Geometry/Euclidean.lean` (22 lines, fetched
  while locating the notation `ℝ²`; no statement under review reaches it); and
  the two root modules `FormalConjecturesUtil.lean` (in full, an import list)
  and `FormalConjecturesForMathlib.lean` (searched for its geometry imports
  only). See Assignment defects for the two root modules.
- formal-conjectures at `6fbb54f2…`: `FormalConjectures/ErdosProblems/653.lean`,
  `FormalConjecturesForMathlib/Geometry/Metric.lean`,
  `FormalConjecturesForMathlib/Geometry/2d.lean` and
  `FormalConjecturesUtil/Answer.lean`, each compared line by line with its
  version at `7d1a8c99…`.
- conjectures-tasks: the audit patch in full; the four `Challenge.lean` and
  four `manifest.json` files in full.
- conjectures-validator: `lean/TaskSupport.lean` in full.
- The port diff in full.
- Mathlib at `d13f23b7…` and at `0df444a3…`: the recursive tree listing once
  for each revision; and, at the lines cited below,
  `Mathlib/Analysis/Asymptotics/Defs.lean`,
  `Mathlib/Analysis/Convex/Hull.lean`, `Mathlib/Geometry/Convex/Hull.lean`,
  `Mathlib/Analysis/InnerProductSpace/PiL2.lean`,
  `Mathlib/Data/Finset/Sym.lean`, `Mathlib/Data/Nat/Find.lean`,
  `Mathlib/Data/Nat/Lattice.lean`, `Mathlib/Order/Lattice/Nat.lean`,
  `Mathlib/Data/Nat/Totient.lean` and
  `Mathlib/NumberTheory/Real/Irrational.lean`.
- Lean core at `v4.34.1` and `v4.33.1`: `src/Init/Core.lean` and
  `src/Init/Prelude.lean`, searched for `Iff`, `Not` and `True`.
  `src/Init/Meta.lean` was fetched at both tags and not read.
- Batteries and the other pinned dependencies: not read (no statement under
  review reaches a definition of theirs; see Premises).

**Independence record.** I did not open the claim or problem pages themselves,
any other corpus page, the corpus history, the records' Lean files, any
Conjectures.io or erdosproblems page, or any issue, pull request or discussion.
I did not follow the links the extraction carries. I made no web search and
contacted no one. The frozen subject stayed unchanged: I read only the
extraction. I ran no git command on the corpus other than the three allowed
`git show` commands.

**Exposure.** At the start of the session the working environment loaded two
agent-instruction files into my context without my opening them: the
organization-level instructions and the instructions file at the root of the
corpus working tree. They state repository-wide rules (build and check
commands, binding conventions, private-repository notes, publishing rules).
Neither mentions the four claims, the four problems, Conjectures.io, the
records or any review of them. I disclose them for the grader's ruling. No
other excluded material reached me.

## How each target's type is fixed

This part is shared by the four claims; each claim's parts below cite it.

**The elaborator.** In `lean/TaskSupport.lean` of the validator,
`constantType` (lines 8–10) looks up the named constant and returns its stored
type, and the term elaborator for `fcTypeOfName%` (lines 54–60) returns that
type unchanged. Each `Challenge.lean` declares `Bounty.target` at line 6; the
line for F1 is

```lean
theorem target : ¬ (fcTypeOfName% "Erdos96.erdos_96") := by
```

and the lines for F2, F3 and F4 have the same form without `¬`, naming
`Erdos653.erdos_653`, `Erdos416.erdos_416.parts.i` and
`Erdos1062.erdos_1062.parts.ii`. (conjectures-tasks; one line quoted, the
rest stated in words.) So each target is the elaborated type of its
formal-conjectures declaration, negated for F1. The manifests agree: each names
the same `source_theorem`, `task_mode` is `counterexample` for F1 and
`formalized` for the others.

**The answer marker.** `FormalConjecturesUtil/Answer.lean` at `7d1a8c99…`
(Apache License 2.0) registers the option with default `alwaysTrue`
(lines 66–69) and, in that mode, elaborates `answer(sorry)` as follows
(lines 136–139):

```lean
    | .alwaysTrue =>
      -- If the answer is a `sorry` of type `Prop` then default to `True` in this setting
      if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
        return .const `True []
```

In `erdos_96`, `erdos_653` and `erdos_1062.parts.ii` the marker is an argument
of `Iff`, which takes two `Prop` arguments (`structure Iff (a b : Prop) :
Prop`, `src/Init/Core.lean` line 188 at both Lean tags). So the marker
elaborates to the plain constant `True`, with no annotation left. The replay's
option `always_true` is this default. `erdos_416.parts.i` has no marker. I did
not trace Lean's syntax equality used in the test `a == (← `(term| sorry))`;
as a cross-check, if the test failed the type would contain an annotated
`sorry`, and neither `¬ (sorry ↔ P)` nor `sorry ↔ P` could be proved, which
explicit assumption 1 (Premises) excludes.

**The audit patch.** It changes only
`FormalConjectures/ErdosProblems/1095.lean`, `1101.lean`, `137.lean`, `357.lean`, `913.lean`, `329.lean`, `891.lean` and
`FormalConjectures/Subsets/FC100OpenSet1.lean`. It touches none of the four
problem files, no file under `FormalConjecturesForMathlib/` or
`FormalConjecturesUtil/`, and not `lean-toolchain`, `lake-manifest.json` or
`lakefile.toml`. So the tasks' own tree pins what `7d1a8c99…` pins:
`leanprover/lean4:v4.33.1`, Mathlib `0df444a3…`, Batteries `4488d40d…`.

**The port.** The diff changes nine files under `FormalConjecturesForMathlib/`
(`Algebra/Polynomial/HasseDeriv.lean`, `Combinatorics/Additive/VCDim.lean`,
`Combinatorics/SimpleGraph/Residue.lean`,
`Computability/TuringMachine/BusyBeavers.lean`, `Data/Finset/Powerset.lean`,
`Data/Nat/MaxPrimeFac.lean`, `Data/Nat/Prime/Finset.lean`,
`Data/Sym/Sym2.lean`, `SetTheory/Cardinal/Arithmetic.lean`), one linter under
`FormalConjecturesUtil/Linters/`, `lake-manifest.json`, `lakefile.toml` and
`lean-toolchain`. Of these the statements reach only `Data/Sym/Sym2.lean`,
which `Geometry/Metric.lean` imports; the port deletes two simp lemmas there
(`Sym2.fst_out_mk_self`, `Sym2.snd_out_mk_self`) and no definition. The other
Lean hunks change proofs, imports or delete lemmas. The manifest hunk moves
Mathlib to `d13f23b7…`, Batteries to `f2effa3d…`, and plausible,
LeanSearchClient, importGraph, proofwidgets, aesop, Qq and Cli to new
revisions; the toolchain becomes `v4.34.1`. The lakefile hunk also deletes the
library `FormalConjecturesAnswerPostpone` (see the next paragraph). The port
does not touch the four problem files, `Answer.lean`, `Geometry/Metric.lean` or
`Geometry/2d.lean`, and changes no statement.

**A difference between the tasks' tree and the replay.** The unported
`lakefile.toml` (lines 50–77 at `7d1a8c99…`) declares two libraries with the
same module glob `FormalConjectures.+`; the second sets
`weak.google.answer = "postpone"`, under which `answer(sorry)` becomes an
annotated `sorry` (`Answer.lean` line 117), not `True`. I did not establish by
reading which library's options Lake applies to an imported problem module in
the unported tree. The replay tree has only the first library and the option
`always_true`, so the statements as judged here are unambiguous. This affects
F1, F2 and F4 in the tasks' own tree only.

**Definitions compared at the two Mathlib revisions.** Each line below was
read at both `d13f23b7…` (replay) and `0df444a3…` (tasks' tree); the
definition text is identical at both, and the core definitions are identical
at both Lean tags. Mathlib is Apache License 2.0.

| Notion | File and line (`d13f23b7…` / `0df444a3…`) |
| ------ | ----------------------------------------- |
| `IsBigOWith`, `IsBigO`, `IsLittleO` | `Mathlib/Analysis/Asymptotics/Defs.lean` 73, 85, 169 / 91, 103, 187 |
| `convexHull` (root namespace) | `Mathlib/Analysis/Convex/Hull.lean` 46 / 46 |
| `Convexity.convexHull` (namespaced, not opened) | `Mathlib/Geometry/Convex/Hull.lean` 28 / 28 |
| `EuclideanSpace` as `PiLp 2` | `Mathlib/Analysis/InnerProductSpace/PiL2.lean` 114 / 113 |
| `EuclideanSpace.dist_eq` | same file, 161 / 160 |
| `Finset.sym2` | `Mathlib/Data/Finset/Sym.lean` 41 / 41 |
| `Nat.findGreatest` | `Mathlib/Data/Nat/Find.lean` 165 / 169 |
| `sSup` on `ℕ` | `Mathlib/Order/Lattice/Nat.lean` 33–34 / 33–34 |
| `Nat.totient`, `totient_zero` | `Mathlib/Data/Nat/Totient.lean` 39, 45 / 38, 44 |
| `Irrational` | `Mathlib/NumberTheory/Real/Irrational.lean` 37 / 37 |
| `Iff` | `src/Init/Core.lean` 188 (both tags) |
| `Not`, `True` | `src/Init/Prelude.lean` 308, 269 (v4.34.1) / 317, 278 (v4.33.1) |

`Mathlib/Data/Nat/Lattice.lean` is a deprecated stub at both revisions; the
`sSup` instance lives in `Mathlib/Order/Lattice/Nat.lean`:

```lean
noncomputable instance : SupSet ℕ :=
  ⟨fun s ↦ if h : ∃ n, ∀ a ∈ s, a ≤ n then @Nat.find (fun n ↦ ∀ a ∈ s, a ≤ n) _ h else 0⟩
```

So `sSup s` is the least upper bound of a bounded `s` (the maximum when `s` is
nonempty) and the junk value `0` otherwise; `sSup ∅ = 0`.

The geometric definitions are in formal-conjectures at `7d1a8c99…` (Apache
License 2.0). `FormalConjecturesForMathlib/Geometry/2d.lean` line 31 defines
the notation and lines 77–78 and 217–218 (inside `namespace
EuclideanGeometry`, lines 50–244) define:

```lean
scoped[EuclideanGeometry] notation "ℝ²" => EuclideanSpace ℝ (Fin 2)
```

```lean
def ConvexIndep (S : Set ℝ²) : Prop :=
  ∀ a ∈ S, a ∉ convexHull ℝ (S \ {a})
```

```lean
noncomputable def maximalDistinctDistancesFrom (n : ℕ) : ℕ :=
  sSup {#(X.image (distinctDistancesFrom X)) | (X : Finset ℝ²) (_ : #X = n)}
```

`FormalConjecturesForMathlib/Geometry/Metric.lean` lines 31 and 51–52:

```lean
noncomputable def unitDistNum (s : Finset X) : ℕ := #{p ∈ s.sym2 | dist p.out.1 p.out.2 = 1}
```

```lean
noncomputable def distinctDistancesFrom (points : Finset X) (pt : X) : ℕ :=
  #(points.image fun x => dist x pt)
```

`2d.lean` does not open `Convexity`, so `convexHull` there is the root
`convexHull ℝ`, the smallest convex set containing the given set.

## F1: Problem 96, the negation of `Erdos96.erdos_96`

### Restatement

The Lean statement, from `FormalConjectures/ErdosProblems/96.lean` at
`7d1a8c99…` lines 36–37, 54–55 and 62–64 (Apache License 2.0):

```lean
noncomputable def convexUnitDistanceCounts (n : ℕ) : Set ℕ :=
  {unitDistNum points | (points : Finset ℝ²) (_ : points.card = n) (_ : ConvexIndep points)}
```

```lean
noncomputable def maxConvexUnitDistances (n : ℕ) : ℕ :=
  sSup (convexUnitDistanceCounts n)
```

```lean
theorem erdos_96 :
    answer(sorry) ↔ (fun n => (maxConvexUnitDistances n : ℝ)) =O[atTop] fun n => (n : ℝ) := by
```

In the replay the target is `¬ (True ↔ U =O[atTop] id)`, where `U(n)` is
`maxConvexUnitDistances n` as a real. In my words: for each `n ≥ 0`, let
`U(n)` be the largest number of unordered pairs of distinct points at Euclidean
distance exactly 1 among `n`-point sets in the plane in which no point lies in
the convex hull of the others. The target says that there is no real `C` and
no threshold `n₀` with `U(n) ≤ C·n` for every `n ≥ n₀`; equivalently, `U(n)/n`
is unbounded as `n → ∞`. The claim is that this is what the claim page says
the formal statement is, and that it is the answer no to the Statement "if `n`
points in `ℝ²` form a convex polygon then there are `O(n)` pairs at distance
1".

### Checklist

Erdos audit checklist:

- **Quantifiers and scope: pass.** `=O[atTop]` is "there is `c` with
  `‖U n‖ ≤ c‖n‖` for all large `n`"; with `U(n)` finite for each `n`, this is
  the same as a bound for all `n ≥ 1` with a larger constant. Its negation is
  "for every `C`, `U(n) > C·n` for infinitely many `n`", which is "not
  `O(n)`". The boundary `n = 0` gives `U(0) = 0` and does not matter.
- **Circularity: not applicable.** No proof is reviewed, and no sentence of
  the reading assumes the target to derive it.
- **Model and convention changes: pass.** `ConvexIndep` is "no point lies in
  the convex hull of the others", the claim page's own definition of strictly
  convex position. `unitDistNum` counts elements of `s.sym2` (unordered pairs,
  diagonal included) at distance 1; a diagonal pair has distance 0, so the
  count is of unordered pairs of distinct points, as the page says. `dist` on
  `ℝ²` is Euclidean. If "form a convex polygon" were read to allow points on
  an edge, the class of sets grows and so does the maximum; a set family that
  is not `O(n)` in the strict class is not `O(n)` in the larger class, so the
  answer no holds under either reading. Entailment checked, not wording.
- **Finite and statistical overreach: pass.** The corollary rests on the
  infinite family `d ≥ 2`, not on finite checks or heuristics.
- **Uniformity: pass.** "For every real `C`" is met by a `d` chosen depending
  on `C` (any integer `d > max(2, 4C)`), and the page does not claim a uniform
  constant.
- **Extremal conclusions: pass.** `sSup` here is an attained maximum:
  the set is bounded by `n.choose 2` (`convexUnitDistanceCounts_bddAbove`,
  lines 44–48) and nonempty for every `n` (`n` distinct points on a circle are
  convex-independent, since a point of a circle is an extreme point of its
  closed disc). So the junk value `0` never occurs. The conclusion is checked
  in the claim's own units, unit pairs per point.
- **Consequences and composition: pass.** Checked separately in Weakest steps:
  the corollary from Theorem 1.1 as restated, "so not `O(n)`", and "so the
  negation the file proves is the answer no". The sentence "consistent with
  the upper bound `n log₂ n + 4n` ... and the lower bound `2n − 7`" is
  arithmetically consistent (`d/4 ≤ log₂ N_d + 4` since `log₂ N_d > d^{d+1}`),
  but its attributions are outside my read set.
- **Computation: not applicable.** The subject states no computation and the
  review runs none.
- **Reproduction: not applicable.** The subject keeps no rerun command; the
  kernel replay is an explicit assumption (Premises).
- **Source and verdict fidelity: pass, with limits.** The page's formula
  `True ↔ (fun n => ↑(Erdos96.maxConvexUnitDistances n)) =O[Filter.atTop] fun n => ↑n`
  is the replay form of line 63, in pretty-printed spelling. Its gloss of
  `maxConvexUnitDistances` is right. The attributions to the record's Theorem
  1.1 and Corollary 1.2 and to the literature bounds are not checkable within
  my read set and are not part of the target.

Shared canonical failure modes: "almost all" upgraded to "all" — not
applicable (no almost-all quantifier; the eventual quantifier matches the
reading). Induction presupposing termination — not applicable (no
induction). Heuristics as proofs — not found. Circular use — not found.
Exceptional sets dropped from density arguments — not applicable (no
density). Finite verification overreach — not found. Relaxed system standing
in for the objects — not found (the formal objects are the plane, Euclidean
distance and the actual count).

Named patterns: model-class transport — not applicable as such (no axiom
system); the entailment check between strict and non-strict convex position
is done above. Uniformity from finitely many instances — not found.
Extremal claims in own units — pass. Consequence sentences — each attacked,
pass. Carry hypotheses — pass (boundedness and nonemptiness of the set under
`sSup` are supplied). Composition inherits premises — not applicable to the
target (the record's theorem is outside review; the target alone carries the
answer). Reproducibility notes — not applicable (none in the subject).
Verifier quotations — not applicable (cut from the subject; the grader's
check). Verdict words in full — complied. Certified-bracket functions — not
applicable. Harness leg with no failing input — not applicable. Gate reading
caches — not applicable (no gate in this review).

### Weakest steps

1. **The answer becomes `True`.** Under `always_true` the marker in the first
   argument of `Iff` is elaborated with expected type `Prop`, so the stored
   type is `True ↔ P` and the target is `¬ (True ↔ P)`, which is equivalent to
   `¬ P` because `True ↔ P` is equivalent to `P`. Had the marker stayed an
   annotated `sorry`, the target would not be the answer no; see "How each
   target's type is fixed".
2. **`U(n)` is the true maximum.** Shown under Extremal conclusions. If the
   set were empty for some `n`, `U(n) = 0` would only make the `O(n)` bound
   easier and the negation harder, so even a junk value could not make the
   target say more than the mathematics.
3. **The consequence chain.** From the restated Theorem 1.1 (`|V_d| = N_d`,
   `u(V_d) ≥ (d/4)N_d`, `N_d = 2d^d 2^{d^{d+1}}` strictly increasing), for any
   real `C` and threshold `T` pick an integer `d > max(2, 4C)` with
   `N_d ≥ T`: then `u(V_d) ≥ (d/4)N_d > C·N_d`. If `U(n) ≤ C·n` held for all
   `n ≥ n₀`, the set `V_d` with `N_d ≥ n₀` gives `U(N_d) ≥ u(V_d) > C·N_d`, a
   contradiction. So "not `O(n)`" follows, and by step 1 it is the target.

### Strongest attack

That the target is not the answer no because the answer marker is not `True`:
in the tasks' own unported tree a second library sets the answer option to
`postpone`, under which `answer(sorry)` is an annotated `sorry` and
`¬ (sorry ↔ P)` is not the negation of `P`. The attack fails for the statement
as judged: the replay tree has no such library, the option is `always_true`,
and `Answer.lean` lines 136–139 then give `True`. It leaves a limitation for
the tasks' own tree. A second attack, that the claim page's strict convex
position is stronger than the Statement's "convex polygon", fails because the
answer no transfers from the smaller class to the larger.

### Premises

No corpus claim is consumed. External interfaces and reading depth: the
declarations and definitions above (`erdos_96`, `convexUnitDistanceCounts`,
`maxConvexUnitDistances`, `convexUnitDistanceCounts_bddAbove`, `ConvexIndep`,
`ℝ²`, `unitDistNum`, `Answer.lean`), definition text read at the cited lines;
the Mathlib and core definitions of the table, read at both revisions; the
validator's elaborator, read in full. Explicit assumptions are listed once
under "Premises common to all four claims".

### Verdict and limitations

**refutation-failed.** The target says what the page's Formal statement
section and Claim section say it says, and it is the answer no to the
Statement. Limitations: the statement is judged in the replay tree; which
answer option the tasks' own tree applies is not established here. The phrase
"the task fixed ... with its open answer set to true" credits the task with
what the build option does; the effect is as stated. The record's Theorem 1.1,
its explicit sizes, and the literature bounds are outside this review.

## F2: Problem 653, `Erdos653.erdos_653`

### Restatement

The Lean statement, from `FormalConjectures/ErdosProblems/653.lean` at
`7d1a8c99…` lines 35–36 (Apache License 2.0):

```lean
theorem erdos_653 : answer(sorry) ↔ ∃ o : ℕ → ℝ, o =o[atTop] (1 : ℕ → ℝ) ∧
    ∀ᶠ n in atTop, (1 - o n) * n ≤ maximalDistinctDistancesFrom n := by
```

In the replay it is `True ↔ ∃ o, …`. In my words: for `n ≥ 0` let `G(n)` be
the largest, over sets `X` of `n` distinct points of the plane, of the number
of distinct values of `D_X(x) = #{|y − x| : y ∈ X}` as `x` runs over `X`. The
target says there is a real sequence `o(n) → 0` with `(1 − o(n))·n ≤ G(n)` for
all large `n`. The claim is that this is the page's reading and is the yes
answer to "is `g(n) ≥ (1 − o(1))n`?", where `g(n)` is the maximum number of
distinct values of `R(x_i) = #{|x_j − x_i| : j ≠ i}`.

### Checklist

Erdos audit checklist:

- **Quantifiers and scope: pass.** The target is equivalent to "for every
  `δ > 0`, `G(n) ≥ (1 − δ)n` for all large `n`", the Claim section's form.
  Given `o`, for `δ > 0` eventually `|o(n)| ≤ δ`, so
  `(1 − δ)n ≤ (1 − o(n))n ≤ G(n)`. Conversely, set `o(n) = 1 − G(n)/n` for
  `n ≥ 1` and `o(0) = 0`; then `(1 − o(n))n = G(n)`, and `o(n) → 0` because the
  hypothesis gives `liminf G(n)/n ≥ 1` and `G(n) ≤ n` gives `limsup ≤ 1`.
  "Eventually" versus "for every sufficiently large `n`" agree.
- **Circularity: not applicable.** No proof is reviewed.
- **Model and convention changes: pass, with a note.** For `x ∈ X`,
  `distinctDistancesFrom X x` counts the image of `y ↦ dist y x` over `X`,
  which contains `0` (from `y = x`) and the `R(x)` positive distances, so it is
  `R(x) + 1`, as the page says. The map `r ↦ r + 1` is injective, so the
  number of distinct values over `X` is the number of distinct values of `R`.
  The ordering `R(x_1) ≤ … ≤ R(x_n)` does not change that number. The Lean
  takes `X` a `Finset` with `#X = n`, so the points are distinct. The
  Statement's "`x_1, …, x_n ∈ ℝ²`" does not say so, and the page's "clause for
  clause" does not mention it. Distinct points are the natural reading; and
  if coincident points were allowed, the class only grows, so the yes answer
  transfers. The note does not change the claim.
- **Finite and statistical overreach: not applicable.** No finite case or
  heuristic is used to reach a universal conclusion.
- **Uniformity: pass.** The `o(1)` term is a function of `n` alone; "finitely
  many `n` being absorbable into `o`" is right since `o` is arbitrary on any
  finite set.
- **Extremal conclusions: pass.** The `sSup` in
  `maximalDistinctDistancesFrom` is over a set bounded by `n` (an image of an
  `n`-set has at most `n` elements) and nonempty (there are `n`-point sets in
  the plane), so it is an attained maximum, as the page says. The trivial
  `g(n) ≤ n` is right.
- **Consequences and composition: pass.** "So `g(n) ≥ (1 − o(1))n`; with the
  trivial `g(n) ≤ n` this gives `g(n) = (1 − o(1))n`" follows. "So the formal
  statement is the problem's question clause for clause" follows from the
  listed correspondences, subject to the distinct-points note above. The
  statement at the later commit is equivalent: see Weakest steps 3.
- **Computation: not applicable.** None.
- **Reproduction: not applicable.** No rerun command in the subject.
- **Source and verdict fidelity: pass, with limits.** The page's description of
  the formal statement, of `distinctDistancesFrom` and of its file is right
  (`Metric.lean` lines 51–52 at `7d1a8c99…`). The page's claim that the patch
  and the port touch neither `653.lean` nor the definitions it reaches is right
  for the formal-conjectures files; the port does move the Mathlib pin, and the
  Mathlib definitions the statement reaches that I read are unchanged. The
  dates the page gives to formal-conjectures commits (2 September 2026 for the
  change, 2026-09-18 for `6fbb54f2…`) and "the proof file proves this
  equality" are outside my read set.

Shared canonical failure modes: "almost all" upgraded to "all" — not
applicable (no almost-all quantifier). Induction presupposing termination —
not applicable. Heuristics as proofs — not found. Circular use — not found.
Exceptional sets dropped from density arguments — not applicable (no
density). Finite verification overreach — not found. Relaxed system standing
in for the objects — not found (the `+1` shift is proved exact, not
approximated).

Named patterns: model-class transport — not applicable (no axiom system);
entailment between the two counts checked. Uniformity from finitely many
instances — not found. Extremal claims in own units — pass (distinct-value
counts). Consequence sentences — each attacked, pass. Carry hypotheses —
pass (boundedness and nonemptiness under `sSup` supplied). Composition
inherits premises — not applicable to the target. Reproducibility notes — not
applicable. Verifier quotations — not applicable (the grader's check).
Verdict words in full — complied. Certified-bracket functions — not
applicable. Harness leg with no failing input — not applicable. Gate reading
caches — not applicable.

### Weakest steps

1. **The self-distance shift.** `distinctDistancesFrom X x = R(x) + 1` holds
   for `x ∈ X` because `0` is in the image exactly once as a value and every
   other value is a positive distance; the definition of
   `maximalDistinctDistancesFrom` applies it only to `x ∈ X`
   (`X.image (distinctDistancesFrom X)`). The shift is injective, so the
   number of distinct values is unchanged.
2. **The `o`-form is the asymptotic question.** Both directions are shown
   under Quantifiers and scope. The `o` cannot trivialize the statement,
   because it must tend to `0`.
3. **The later commit.** At `6fbb54f2…`, `distinctDistancesFrom` reads
   `#((points.erase pt).image fun x => dist x pt)` (`Metric.lean` lines 61–62,
   Apache License 2.0), which is `R(x)`; `653.lean` lines 38–39 have the same
   statement text; `maximalDistinctDistancesFrom` has the same text
   (`2d.lean` lines 211–212); and `Answer.lean` is identical. So the two
   statements differ only by `R + 1` versus `R` inside a count of distinct
   values, and they are equivalent, as the page says. I did not read the later
   commit's own Mathlib pin.

### Strongest attack

That the formal count is not `R(x_i)`: at `7d1a8c99…` it includes the point
itself. The attack fails because the extra value `0` is the same for every
point and distinct from every positive distance, so the count is `R(x) + 1`
at every point and the number of distinct values is the same. A second attack,
that the Lean requires distinct points while the Statement does not, fails
for the yes answer because the Lean family is the smaller one.

### Premises

No corpus claim is consumed. External interfaces and reading depth:
`erdos_653`, `maximalDistinctDistancesFrom`, `distinctDistancesFrom`, `ℝ²` and
`Answer.lean` at `7d1a8c99…` (definition text read at the cited lines); the
same at `6fbb54f2…` (compared line by line); the Mathlib and core definitions
of the table, read at both revisions; the validator's elaborator, read in
full. Explicit assumptions: see "Premises common to all four claims".

### Verdict and limitations

**refutation-failed.** The target says what the page's Claim section and "The
formal statement" section say, it is the yes answer to the Statement, and the
page describes the definition and its change between the two commits rightly.
Limitations: "clause for clause" leaves the distinct-points convention
implicit; the commit dates and the remark on what the proof file proves are
outside the read set; the later commit's Mathlib pin was not read.

## F3: Problem 416, `Erdos416.erdos_416.parts.i`

### Restatement

The Lean statement, from `FormalConjectures/ErdosProblems/416.lean` at
`7d1a8c99…` lines 31–33 and 39–40 (Apache License 2.0):

```lean
noncomputable abbrev V (x : ℝ) : ℝ :=
  open scoped Classical in
  (Finset.Icc 1 ⌊x⌋₊ |>.filter (fun n => ∃ (m : ℕ), m.totient = n)).card
```

```lean
theorem erdos_416.parts.i :
    Filter.Tendsto (fun x => (V (2 * x) / V (x))) Filter.atTop (𝓝 2) := by
```

In my words: for real `x`, `V(x)` is the number of integers `n` with
`1 ≤ n ≤ ⌊x⌋` (and `0` for `x < 1`) such that `φ(m) = n` for some natural `m`.
The target says `V(2x)/V(x) → 2` as real `x → +∞`. There is no answer marker,
so the replay changes nothing. The claim is that this is the page's reading
and the yes answer to the Statement's first question, and to no other.

### Checklist

Erdos audit checklist:

- **Quantifiers and scope: pass.** The limit is along real `x → ∞`, as the
  page and the Formulation say. Restricting a real limit along the natural
  numbers gives the integer version, so "the integer version follows" is
  right. For `x < 1`, `V(x) = 0` and Lean's division gives `0`, which does not
  affect a limit at `+∞`.
- **Circularity: not applicable.** No proof is reviewed.
- **Model and convention changes: pass.** `Nat.totient` is the usual `φ` on
  positive integers and `φ(0) = 0` (`totient_zero`). `n` starts at `1`, so
  the value `0` that `m = 0` gives is excluded, exactly as the page says
  ("preimages unrestricted, `m = 0` contributing only the excluded value 0").
  If one counted `n = 0` as well, `V` would change by `1`; since `V(x) → ∞`
  (every `p − 1` with `p` prime is a value), the ratio's limit is unchanged.
- **Finite and statistical overreach: not applicable.** None used.
- **Uniformity: pass.** The iteration in Covers uses finitely many factors for
  each fixed `j`; no uniformity in `j` is claimed.
- **Extremal conclusions: not applicable.** No extremum in the statement.
- **Consequences and composition: pass, with a note.** Covers is checked in
  Weakest steps 1 and 2. "It gives no limit `V(cx)/V(x) → c` for any `c` that
  is not an integer power of 2" is meant for scales `c > 0`; for `c = 0` the
  limit `V(0)/V(x) = 0 → 0` holds trivially. "No asymptotic formula for
  `V(x)`" and "the second question is not touched" are right: the target says
  nothing about `V(x)` beyond the ratio. The Formulation's sentence that
  `erdos_416.parts.ii` is satisfied by `f = V` is right: with the answer slot
  filled by `V`, `V(x)/V(x) = 1` for `x ≥ 1`.
- **Computation: not applicable.** None.
- **Reproduction: not applicable.** None.
- **Source and verdict fidelity: pass, with limits.** The page's description of
  `V` matches lines 31–33. The line count, the write-up's authors and date,
  and the account of the proof are outside my read set.

Shared canonical failure modes: "almost all" upgraded to "all" — not
applicable (no almost-all quantifier). Induction presupposing termination —
not applicable (the iteration is a finite product for each `j`). Heuristics as
proofs — not found. Circular use — not found. Exceptional sets dropped from
density arguments — not applicable (no density). Finite verification
overreach — not found. Relaxed system standing in for the objects — not found.

Named patterns: model-class transport — not applicable. Uniformity from
finitely many instances — not found. Extremal claims in own units — not
applicable. Consequence sentences — each attacked, pass. Carry hypotheses —
pass (the iteration's use of `V(x) > 0` for large `x` is stated below).
Composition inherits premises — not applicable to the target. Reproducibility
notes — not applicable. Verifier quotations — not applicable (the grader's
check). Verdict words in full — complied. Certified-bracket functions — not
applicable. Harness leg with no failing input — not applicable. Gate reading
caches — not applicable.

### Weakest steps

1. **Scales `2^j` follow.** `V(x) ≥ 1` for `x ≥ 1` because `φ(1) = 1`. For
   `j ≥ 1`, `V(2^j x)/V(x)` is the product of `V(2^{i+1}x)/V(2^i x)` for
   `0 ≤ i < j`, each tending to `2` because `2^i x → ∞`; so the product tends
   to `2^j`. For `j = −k < 0`, put `y = 2^{−k}x → ∞`: then
   `V(2^{−k}x)/V(x) = 1/(V(2^k y)/V(y)) → 2^{−k}`. `j = 0` is trivial.
2. **No other scale follows.** I read this as "the target does not entail
   `V(cx)/V(x) → c` for `c > 0` not a power of 2". Witness: the nondecreasing,
   integer-valued `W(x) = 2^{⌊log₂ x⌋}` for `x ≥ 1` satisfies `W(2x) = 2W(x)`,
   so `W(2x)/W(x) → 2`, while for `c = 3/2`, `W(cx)/W(x)` equals `1` at
   `x = 2^k` and `2` at `x = 1.4·2^k`, so it has no limit. The same holds with
   a smooth factor of Ford's shape times `1 + ε sin(2π log₂ x)` for small
   `ε`, so even known order-of-magnitude results for `V` do not close the gap.
3. **The definition of `V` against the Statement.** Shown under Model and
   convention changes; the real-`x` reading is the Formulation's.

### Strongest attack

That "no other scale follows" is false because monotonicity of `V`, or the
known order of magnitude of `V`, together with the scale-2 limit, forces every
scale. The witness in Weakest steps 2 is nondecreasing, integer-valued and
satisfies the scale-2 limit exactly, yet has no limit at scale `3/2`; so the
attack fails. The degenerate scale `c = 0`, where the limit holds trivially,
is outside the sentence's evident meaning (dilations `c > 0`) and does not
refute it.

### Premises

No corpus claim is consumed. External interfaces and reading depth:
`erdos_416.parts.i`, `V` and `erdos_416.parts.ii` at `7d1a8c99…` (read in
full); `Nat.totient`, `totient_zero`, read at both revisions; `Nat.floor`,
`Finset.Icc`, `Finset.filter`, `Finset.card`, `Filter.Tendsto` and `𝓝`
taken at their standard meaning (not read). Explicit assumptions: see
"Premises common to all four claims".

### Verdict and limitations

**refutation-failed.** The target is `V(2x)/V(x) → 2` for the page's `V`, the
yes answer to the first question and to that one only; the Covers sentences
hold. Limitations: "no other scale follows" is true as non-entailment for
scales `c > 0`; the proof's own content and the record's authorship are
outside this review.

## F4: Problem 1062, `Erdos1062.erdos_1062.parts.ii`

### Restatement

The Lean statement, from `FormalConjectures/ErdosProblems/1062.lean` at
`7d1a8c99…` lines 32–33, 37–39 and 46–47 (Apache License 2.0):

```lean
def ForkFree (A : Set ℕ) : Prop :=
  ∀ a ∈ A, ({b | b ∈ A \ {a} ∧ a ∣ b} : Set ℕ).Subsingleton
```

```lean
noncomputable def f (n : ℕ) : ℕ :=
  open scoped Classical in
  Nat.findGreatest (fun k => ∃ A ⊆ Set.Icc 1 n, ForkFree A ∧ A.ncard = k) n
```

```lean
theorem erdos_1062.parts.ii :
    (∃ l, Tendsto (fun n => (f n : ℝ) / n) atTop (𝓝 l) ∧ Irrational l) ↔ answer(sorry) := by
```

In the replay it is `(∃ l, …) ↔ True`. In my words: let `f(n)` be the
largest size of a set `A ⊆ {1, …, n}` such that no element of `A` divides two
distinct other elements of `A`. The target says there is a real `l` with
`f(n)/n → l` and `l` irrational. The claim is that this is the page's reading,
that it is the yes answer to "is `lim f(n)/n` irrational?", and that it
answers "how large can `f(n)` be?" only as far as the Scope paragraph says.

### Checklist

Erdos audit checklist:

- **Quantifiers and scope: pass.** The target asserts existence of the limit
  and its irrationality; limits in `ℝ` are unique, so "the limit is
  irrational" and "some `l` with `f(n)/n → l` is irrational" agree. At
  `n = 0` Lean's division gives `0`, irrelevant to the limit.
- **Circularity: not applicable.** No proof is reviewed.
- **Model and convention changes: pass.** `ForkFree A` fails exactly when some
  `a ∈ A` has two distinct `b, c ∈ A \ {a}` with `a ∣ b` and `a ∣ c`, that is,
  when there are three distinct elements `a, b, c` of `A` with `a ∣ b` and
  `a ∣ c`, the Statement's condition. `A ⊆ Set.Icc 1 n` is finite, so `ncard`
  is its size (its junk value `0` for infinite sets cannot occur).
- **Finite and statistical overreach: not applicable.** None used.
- **Uniformity: pass.** `f(n) = (l + o(1))n` is a statement about one `l`;
  no uniformity is claimed.
- **Extremal conclusions: pass.** `Nat.findGreatest P n` is the largest
  `k ≤ n` with `P k`, or `0` if none (`Mathlib/Data/Nat/Find.lean` lines
  165–167 at `d13f23b7…`). `P 0` holds with `A = ∅`, and every fork-free
  `A ⊆ {1, …, n}` has size at most `n`, so the bound `n` cuts nothing off and
  `f(n)` is the true maximum. The junk branch never applies.
- **Consequences and composition: pass, with a finding.** "It settles the
  second question exactly: the limit exists and is irrational" follows.
  "It answers the first question only in asymptotic form, `f(n) = (l + o(1))n`
  for that irrational `l`, with no bound on the error term" follows from
  `f(n)/n → l`. The Scope paragraph's opening, "Full for the erdosproblems.com
  wording", is not supported by the target: the target does not determine
  `l`. Within formal-conjectures one gets only `l ∈ [2/3, 1]`, from
  `erdos_1062.variants.lower_bound` (line 52, `⌈2n/3⌉ ≤ f n`) and `f(n) ≤ n`.
  Any determination of the size beyond existence of the limit rests on the
  record's other theorems (the exact formula and the series), which are
  outside this review. The paragraph's own next sentences state the target's
  reach correctly, so this is a finding about the label, not a difference
  between the target and the reading's account of it.
- **Computation: not applicable.** None in the review. The page's value
  `0.6729656511994…` lies inside `[0.6725, 0.6736]`, as it says; its
  identification as the limit is the record's theorem, outside review.
- **Reproduction: not applicable.** None.
- **Source and verdict fidelity: pass, with limits.** The page's account of the
  formal statement is right. The curator's remark of 4 May 2026, the
  statement that the problem page states the formula, series and proof steps
  in full (cut from my extraction), and the description of the proof are
  outside my read set.

Shared canonical failure modes: "almost all" upgraded to "all" — not
applicable (no almost-all quantifier). Induction presupposing termination —
not applicable. Heuristics as proofs — not found. Circular use — not found.
Exceptional sets dropped from density arguments — not applicable: `f(n)/n` is
a density of an extremal set, not an almost-all statement, and no exceptional
set occurs. Finite verification overreach — not found. Relaxed system
standing in for the objects — not found.

Named patterns: model-class transport — not applicable. Uniformity from
finitely many instances — not found. Extremal claims in own units — pass.
Consequence sentences — each attacked; the label "Full" is unsupported by the
target (finding above). Carry hypotheses — pass. Composition inherits premises
— not applicable to the target; the "Full" label inherits the record's other
theorems, outside review. Reproducibility notes — not applicable. Verifier
quotations — not applicable (the grader's check). Verdict words in full —
complied. Certified-bracket functions — not applicable. Harness leg with no
failing input — not applicable. Gate reading caches — not applicable.

### Weakest steps

1. **`f` is the true maximum.** Shown under Extremal conclusions.
2. **The answer on the right of `Iff`.** The marker is the second argument of
   `Iff`, so its expected type is `Prop` and it becomes `True`; `P ↔ True` is
   equivalent to `P`. See "How each target's type is fixed".
3. **What the target says about the first question.** `f(n)/n → l` is
   equivalent to `f(n) = (l + o(1))n`; nothing in the target gives the value of
   `l` or a rate.

### Strongest attack

That the Scope paragraph claims more than the target: "Full for the
erdosproblems.com wording" presents the first question, "how large can `f(n)`
be?", as answered, while the target leaves `l` undetermined within `[2/3, 1]`.
The attack shows the label is not a property of the target. It does not
refute the claim as the assignment frames it, because the same paragraph says
the target answers the first question "only in asymptotic form", which is
exactly what the target gives, and the stated answer for F4 limits the first
question to what the Scope paragraph says.

### Premises

No corpus claim is consumed. External interfaces and reading depth:
`erdos_1062.parts.ii`, `ForkFree`, `f`, `erdos_1062.variants.lower_bound`
(statement only) at `7d1a8c99…`; `Nat.findGreatest` and `Irrational`, read at
both revisions; `Set.ncard`, `Set.Icc`, `Set.Subsingleton`, `Tendsto` taken at
their standard meaning (not read). Explicit assumptions: see "Premises common
to all four claims".

### Verdict and limitations

**refutation-failed.** The target is "`f(n)/n` converges to an irrational
limit", as the page reads it; it is the yes answer to the second question and
answers the first only in the asymptotic form the Scope paragraph names.
Limitations: the Scope paragraph's word "Full" is not supported by the target
and rests on the record's other theorems, outside this review; the curator's
remark is not checked.

## Premises common to all four claims

- **Consumed corpus claims: none.** The subject names no L-number, and the Lean
  statements belong to external developments. The cited library cards and
  the cut sentence on another claim's standing are not consumed premises. No
  batch acceptance order is needed, since no claim of the batch cites another.
- **Explicit assumption 1.** Each record's file proves `Bounty.target` with
  the type that the task's `Challenge.lean` gives it in the corpus's replay
  environment; the corpus's kernel replay is the check of that.
- **Explicit assumption 2.** The kept text's words "the replay", "replayed"
  and "accepted" refer to that replay and to the bounty site's taking of the
  record, and add nothing to either.
- **Taken from the assignment, not checked.** That the tasks' tree is
  `7d1a8c99…` with the audit patch applied (its id does not resolve
  publicly); that the replay applied the port diff and the option
  `always_true` (the option does not appear in the diff; it equals the
  default in `Answer.lean` line 67).
- **External interfaces.** formal-conjectures declarations and definitions at
  `7d1a8c99…` (and four files at `6fbb54f2…` for F2), definition text read at
  the cited lines; the audit patch, the port diff, the task files and the
  validator's support file, read in full; the Mathlib and Lean core
  definitions of the table, definition text read at both revisions.
  Batteries and the other pinned dependencies: no definition of theirs was
  found on the statements' paths; not read.

## Assignment defects

1. **No route to find formal-conjectures files.** Section 3.3 allows a tree
   listing for Mathlib only. To find where `ℝ²`, `ConvexIndep` and
   `maximalDistinctDistancesFrom` are defined I followed the imports, reading
   the root modules `FormalConjecturesUtil.lean` (an import list, in full) and
   `FormalConjecturesForMathlib.lean` (searched for geometry imports). They
   are what the problem files import, but they are not under the two folders
   section 3.3 names. I also fetched `Geometry/Euclidean.lean`, under an
   allowed folder but not reached by any statement. None of these holds text
   about the subject.
2. **The answer option in the tasks' own tree is not determined by the allowed
   material.** The unported lakefile declares a second library over the same
   modules with the answer option `postpone`. The assignment asks to say where
   the tasks' tree differs from the replay; I can say that it differs in the
   lakefile, but not, without building, which option governs there.

No consumed ledger row was omitted.

## Summary of verdicts

| Claim | Verdict |
| ----- | ------- |
| F1, Problem 96 | refutation-failed |
| F2, Problem 653 | refutation-failed |
| F3, Problem 416, first question | refutation-failed |
| F4, Problem 1062, second question and the Scope paragraph | refutation-failed |

The grading is the grader's.
