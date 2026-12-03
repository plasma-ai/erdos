---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_2/review
title: Statement Fidelity of Four Conjectures.io Lean Targets
desc: |
  The reviewer's report of 2026-11-29 comparing four Conjectures.io task
  targets, for Problems 14 (both questions), 354 and 10, with their claim
  pages' readings and their problems' questions: verdict refutation-failed for
  three claims and refuted-as-stated for the Problem 354 claim at one sentence
  of its page's description, with one defect of its assignment disclosed.
created: 2026-11-29T06:30:50Z
updated: 2026-11-29T06:30:50Z
---

# Statement Fidelity of Four Conjectures.io Lean Targets

***

## Subject and independence

**Reviewer.** An independent statement-fidelity reviewer. I worked in a fresh
context and was given only the assignment. I took no part in writing the claim
pages, the problem pages, the records' Lean files or the formal-conjectures
statements, and I had not seen the context in which they were written. Model:
Claude Opus 5.5. A distinct grader grades this report; I do not.

**Date of examination.** 2026-11-29 (UTC).

**Frozen subject.** The text of these six corpus pages as they stood at the
freeze time 2026-11-29T05:35:28Z:

- `wiki/problems/additive_bases/E0014/claims/2026_09_14_jenw1n.md` (claim page
  of F1 and F2)
- `wiki/problems/additive_bases/E0014/_index.md` (Problem 14)
- `wiki/problems/additive_bases/E0354/claims/2026_09_11_jenw1n.md` (claim page
  of F3)
- `wiki/problems/additive_bases/E0354/_index.md` (Problem 354)
- `wiki/problems/additive_bases/E0010/claims/2026_08_06_5gegry_uluscv.md`
  (claim page of F4)
- `wiki/problems/additive_bases/E0010/_index.md` (Problem 10)

I read the subject only through the supplied frozen extraction,
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_2/extraction/`
(files `index.txt` and `01_e0014_claim.txt` to `06_e0010_problem.txt`). What I
read is the frozen text of those paths, less the marked cuts; I did not try to
recover cut text.

**Claim scope.** Four claims, each that the named Lean statement says what the
claim page's reading says (title, description and Claim section; for F1 and F2
also the Reading paragraph, for F3 and F4 also the Covers paragraph) and that
it is the problem page's question, read as its Formulation says, with the
stated answer:

| Claim | Lean statement                                         | Stated answer                               |
| ----- | ------------------------------------------------------ | ------------------------------------------- |
| F1    | type of `Erdos14.erdos_14.parts.i`                     | yes, to the first question                  |
| F2    | negation of the type of `Erdos14.erdos_14.parts.ii`    | no, to the second question                  |
| F3    | type of `Erdos354.erdos_354.parts.i`                   | yes, to the first question only             |
| F4    | type of `Erdos10.erdos_10.variants.grechuk`            | no answer; the result the Claim states      |

The conventions are those the extraction states. The proofs are not under
review, and nothing was built.

**External revisions relied on** (as the assignment gives them):

- formal-conjectures (<https://github.com/google-deepmind/formal-conjectures>)
  at `7d1a8c9912747679d0093f6d1216420c33ee5ffa` (toolchain
  `leanprover/lean4:v4.33.1`, Mathlib
  `0df444a360eaa60ab8c11dca51a86af692955474`, Batteries
  `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d`), and at
  `f7349f32ba6df6e7b7baf77467a3c6c7777a634d` (toolchain
  `leanprover/lean4:v4.27.0`, Mathlib
  `a3a10db0e9d66acbebf76c5e6a135066525ac900`, Batteries
  `b25b36a7caf8e237e7d1e6121543078a06777c8a`).
- The audit patch `tiers/tier-1/formal-conjectures-audit-fixes.patch` of
  conjectures-io/conjectures-tasks at `7af5c26410631a213de97a3d327a5fac8ad9ca14`
  (F1 to F3) and at `2cd3426e862148153a0430f34f96008f3a3c1928` (F4).
- Task folders of conjectures-tasks: `pool/tier-1/erdos-14-parts-i-formalized`,
  `pool/tier-1/erdos-14-parts-ii-counterexample` and
  `pool/tier-1/erdos-354-parts-i-formalized` at
  `275ef4824c41d41f97ac4e9fff95ca471de9341d`;
  `pool/tier-2/erdos-10-variants-grechuk-formalized` at
  `d3801a0b5555de45169a3e7118cdf6af04aa4ed5`.
- `lean/TaskSupport.lean` of conjectures-io/conjectures-validator at
  `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- The replay environment: `leanprover/lean4:v4.34.1`, Mathlib
  `d13f23b723b8a846827a245b89c10fc7d3f11612`, Batteries
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`, option
  `weak.google.answer = "always_true"`, formal-conjectures at `7d1a8c99…` with
  the audit patch of `7af5c264…` and the corpus port diff
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/fc_8432eac9.diff`.

**Allowed material.** The assignment; the seven extraction files; from
formal-conjectures at both commits the three problem files, `lean-toolchain`,
`lake-manifest.json`, `lakefile.toml` and the files under
`FormalConjecturesForMathlib/` and `FormalConjecturesUtil/` that the statements
reach; the two audit patches; `Challenge.lean` and `manifest.json` of the four
task folders; `lean/TaskSupport.lean`; the port diff; Mathlib, Batteries and
Lean core source at the named revisions and tags; three rule pages at the
corpus freeze (`docs/verification.md` in full, `docs/lean_authoring.md` section
"Statement fidelity and validation", `docs/anatomy.md` section "Tiers").

**Material actually read.**

- The assignment and all seven extraction files, in full.
- `docs/verification.md` in full; `docs/lean_authoring.md` section "Statement
  fidelity and validation" (and, by a print range that overlapped it, the first
  ten lines of the shared section "Statement fidelity and data discipline",
  which hold general rules only); `docs/anatomy.md` section "Tiers"; the
  heading lines of all three pages to locate those sections.
- formal-conjectures, both commits: `FormalConjectures/ErdosProblems/14.lean`,
  `354.lean`, `10.lean`; `lean-toolchain`; `lake-manifest.json`;
  `lakefile.toml`; `FormalConjecturesUtil/Answer.lean`;
  `FormalConjecturesUtil/Answer/Syntax.lean`;
  `FormalConjecturesForMathlib/Analysis/Asymptotics/Basic.lean`;
  `FormalConjecturesForMathlib/Combinatorics/Basic.lean`;
  `FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean`; and the
  two root import files `FormalConjecturesUtil.lean` and
  `FormalConjecturesForMathlib.lean` (import lists only; see Assignment
  defects).
- Both audit patches, in full; the four `Challenge.lean` and four
  `manifest.json` files; `lean/TaskSupport.lean`; the port diff, in full.
- Mathlib: the recursive tree listing at `d13f23b7…` (searched only for file
  paths), and at each of `d13f23b7…`, `0df444a3…` and `a3a10db0…` the
  definition lines of `Mathlib/Analysis/Asymptotics/Defs.lean`,
  `Mathlib/NumberTheory/Real/Irrational.lean`, `Mathlib/Data/Set/Card.lean`,
  `Mathlib/Data/Nat/Prime/Defs.lean`, `Mathlib/Algebra/Group/Even.lean`,
  `Mathlib/Data/Finite/Defs.lean` (at `d13f23b7…` a deprecation stub pointing
  to `Mathlib/Basic/Finite/Defs.lean`, which I read there),
  `Mathlib/Algebra/Order/Floor/Defs.lean`, `Mathlib/Analysis/Real/Sqrt.lean`,
  `Mathlib/Analysis/SpecialFunctions/Pow/Real.lean`,
  `Mathlib/CategoryTheory/Category/Basic.lean`,
  `Mathlib/Order/Filter/AtTopBot/Defs.lean`, `Mathlib/Data/Multiset/Defs.lean`,
  `Mathlib/Data/Multiset/MapFold.lean` and
  `Mathlib/Algebra/BigOperators/Group/Multiset/Defs.lean`.
- Batteries `Batteries/Util/ExtendedBinder.lean` at `f2effa3d…`, `4488d40d…`
  and `b25b36a7…`.
- Lean core `src/Init/BinderPredicates.lean` and the `↔` line of
  `src/Init/Core.lean` at tags `v4.34.1`, `v4.33.1` and `v4.27.0`.

**Exclusions kept.** I opened no other corpus file, ran no git command on the
corpus other than the three allowed `git show` commands, read none of the
records' Lean files, and made no web search. I read no issue, pull request,
commit message or other file of formal-conjectures, conjectures-tasks,
conjectures-validator, Mathlib, Lean or Batteries.

**Exposure.** One item. The tool environment loaded the corpus repository's
root agent-instructions file into my context at the start, without my opening
it. It holds repository-wide working rules (build, gate, layout, publication
and tier conventions) and no text about Problems 14, 354 or 10, these claims or
their records. Nothing in this report depends on it. Allowed external files
also carry formal-conjectures category attributes (such as
`category research open`) and the patches change other problems' categories;
I used none of that. No other excluded communication or search exposure
occurred.

**Computation.** None. This review compares statements by reading. No code was
written to the corpus and there is no `util/` folder.

## Shared ground: what each target is in the replay

The following facts are used by all four claims. Lean quoted below from
formal-conjectures, Mathlib and Batteries is under the Apache License 2.0.

**S1. The elaborator copies the declared type.** Each task's `Challenge.lean`
states one target. The four target lines (conjectures-tasks, quoted one line
each) are:

```lean
theorem target : fcTypeOfName% "Erdos14.erdos_14.parts.i" := by
theorem target : ¬ (fcTypeOfName% "Erdos14.erdos_14.parts.ii") := by
theorem target : fcTypeOfName% "Erdos354.erdos_354.parts.i" := by
theorem target : fcTypeOfName% "Erdos10.erdos_10.variants.grechuk" := by
```

each in namespace `Bounty` (lines 4 and 6 of each file). In
conjectures-validator `lean/TaskSupport.lean` (lines 8 to 10 and 56 to 60), the
elaborator whose header line is
`unsafe def elaborateTypeOfName : TermElab := fun stx _expectedType => do`
looks up the named constant in the environment and returns its stored type,
unchanged; it substitutes nothing for the answer marker (the substituting
elaborators in that file are other syntaxes, not used here). So each target's
type is exactly the stored type of the formal-conjectures declaration, negated
for F2.

**S2. The answer marker becomes `True`.** `answer(sorry)` is the syntax of
formal-conjectures `FormalConjecturesUtil/Answer/Syntax.lean` line 27. Its
elaborator (`FormalConjecturesUtil/Answer.lean`, lines 113 to 150, identical at
both commits) reads the option `google.answer`, whose default is `alwaysTrue`
(lines 66 to 67). In that setting, lines 136 to 139:

```lean
    | .alwaysTrue =>
      -- If the answer is a `sorry` of type `Prop` then default to `True` in this setting
      if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
        return .const `True []
```

In `answer(sorry) ↔ P`, `↔` is `infix:20 " ↔ " => Iff` (Lean core
`src/Init/Core.lean` line 197 at `v4.34.1`, line 190 at `v4.27.0`), so the
marker is elaborated as the first explicit argument of `Iff : Prop → Prop →
Prop`, with expected type `Prop`, and it becomes the bare constant `True`, with
no annotation. The replay's option value `always_true` equals the default, so
the result does not depend on whether the option took effect. In the task's
own tree, `lakefile.toml` (lines 64 to 77 at `7d1a8c99…`) also declares a
library `FormalConjecturesAnswerPostpone` that globs the same modules with
`weak.google.answer = "postpone"`; the port diff deletes that library (port
diff, `lakefile.toml` hunk), so in the replay the problem modules are built
only under the default. I establish this by reading the elaborator, not by
building.

**S3. The audit patch and the port touch nothing the statements reach.** Both
audit patches touch only `FormalConjectures/ErdosProblems/` files 1095, 1101,
137, 357, 913, 329, 891 (and, at `2cd3426e…`, also 477 and 539) and
`FormalConjectures/Subsets/FC100OpenSet1.lean`. Neither touches 14, 354 or 10,
any file under `FormalConjecturesForMathlib/` or `FormalConjecturesUtil/`,
`lean-toolchain` or `lake-manifest.json`. So the patched trees' own pins are
the unpatched ones: for F1 to F3, `v4.33.1`, Mathlib `0df444a3…`, Batteries
`4488d40d…`; for F4, `v4.27.0`, Mathlib `a3a10db0…`, Batteries `b25b36a7…`. The
port diff changes nine `FormalConjecturesForMathlib/` files (HasseDeriv,
VCDim, Residue, BusyBeavers, Finset/Powerset, MaxPrimeFac, Prime/Finset,
Sym/Sym2, Cardinal/Arithmetic), all by proof repairs, import changes or
deletion of lemmas, and `FormalConjecturesUtil/Linters/ImportLinter.lean`. None
of these is a definition the four statements reach. It also rewrites
`lean-toolchain` to `v4.34.1` and `lake-manifest.json` to Mathlib `d13f23b7…`,
Batteries `f2effa3d…` and new revisions of plausible, LeanSearchClient,
importGraph, ProofWidgets, aesop, Qq and Cli; those seven packages are tactic,
search, widget and command-line tooling and define no notion the statements
reach.

**S4. Definitions reached and their identity across revisions.** All
formal-conjectures definitions below are at `7d1a8c99…`; I compared each with
`f7349f32…`.

- `FormalConjecturesForMathlib/Combinatorics/Basic.lean` lines 49 to 51
  (identical in both trees; the files differ only in a proof at line 87):

  ```lean
  def allUniqueSums (A : Set α) : Set α :=
    { n | ∃ p : α × α, p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 + p.2 = n ∧
        ∀ a₁ ∈ A, ∀ a₂ ∈ A, a₁ + a₂ = n → (a₁ = p.1 ∧ a₂ = p.2) ∨ (a₁ = p.2 ∧ a₂ = p.1) }
  ```

- `FormalConjecturesForMathlib/Analysis/Asymptotics/Basic.lean` line 24
  (identical in both trees):

  ```lean
  notation f " ≫ " g => Asymptotics.IsBigO Filter.atTop (g : ℕ → ℝ) (f : ℕ → ℝ)
  ```

  Mathlib's category-theory `≫` is `scoped` in `CategoryTheory`
  (`Mathlib/CategoryTheory/Category/Basic.lean` line 139 at `d13f23b7…`, line
  138 at `0df444a3…`), and `14.lean` does not open that namespace.

- `FormalConjecturesForMathlib/NumberTheory/AdditivelyComplete.lean` lines 38
  to 39 and 96 to 97 (identical in both trees; the files differ only in an
  `open Classical` line at 74 used by a lemma):

  ```lean
  def subseqSums' (A : ℕ → M) : Set M :=
    {n | ∃ B : Finset ℕ, n = ∑ i ∈ B, A i}
  def IsAddCompleteNatSeq' (A : ℕ → M) : Prop :=
    ∀ᶠ k in Filter.atTop, k ∈ subseqSums' A
  ```

- Mathlib, same text at `d13f23b7…`, `0df444a3…` and `a3a10db0…` (line numbers
  at `d13f23b7…`): `IsBigOWith c l f g := ∀ᶠ x in l, ‖f x‖ ≤ c * ‖g x‖`,
  `IsBigO l f g := ∃ c : ℝ, IsBigOWith c l f g` and
  `IsLittleO l f g := ∀ ⦃c : ℝ⦄, 0 < c → IsBigOWith c l f g`
  (`Mathlib/Analysis/Asymptotics/Defs.lean` lines 73 to 74, 85 to 86, 169 to
  170); `Irrational x := x ∉ Set.range ((↑) : ℚ → ℝ)`
  (`Mathlib/NumberTheory/Real/Irrational.lean` lines 37 to 38);
  `ncard s := ENat.toNat s.encard` (`Mathlib/Data/Set/Card.lean` line 613);
  `Nat.Prime p := Irreducible p` (`Mathlib/Data/Nat/Prime/Defs.lean` lines 42
  to 43); `Even a` as the additive form of `IsSquare a := ∃ r, a = r * r`, so
  `∃ r, a = r + r` (`Mathlib/Algebra/Group/Even.lean` lines 55 to 57);
  `Set.Infinite s := ¬s.Finite` (`Mathlib/Basic/Finite/Defs.lean` lines 205 to
  206 at `d13f23b7…`; `Mathlib/Data/Finite/Defs.lean` at the other two);
  `Int.floor := FloorRing.floor` with notation `⌊a⌋`
  (`Mathlib/Algebra/Order/Floor/Defs.lean` lines 248 to 249 and 272);
  `Real.sqrt x := NNReal.sqrt (Real.toNNReal x)`
  (`Mathlib/Analysis/Real/Sqrt.lean` lines 112 to 113; at `a3a10db0…` this
  file is at `Mathlib/Data/Real/Sqrt.lean`, but F4 does not use it); real power
  `rpow x y := ((x : ℂ) ^ (y : ℂ)).re` with `Pow ℝ ℝ`
  (`Mathlib/Analysis/SpecialFunctions/Pow/Real.lean` lines 35 to 38);
  `Filter.atTop := ⨅ a, 𝓟 (Ici a)` (`Mathlib/Order/Filter/AtTopBot/Defs.lean`
  lines 39 to 40); `Multiset.card`, `Multiset.map` and `Multiset.sum`
  (`Mathlib/Data/Multiset/Defs.lean` line 223, `MapFold.lean` line 47,
  `Mathlib/Algebra/BigOperators/Group/Multiset/Defs.lean` line 43, the sum as
  the additive form of the product).
- Batteries `Batteries/Util/ExtendedBinder.lean` lines 44 to 55 (identical at
  all three Batteries pins): `∀ᵉ (x pred) (y pred), p` expands to
  `∀ x pred, ∀ y pred, p`; Lean core `src/Init/BinderPredicates.lean` lines 50
  and 55 at `v4.34.1` expand `∀ x > y, p` to `∀ x, x > y → p` (the file at
  `v4.33.1` is identical; at `v4.27.0` it differs only in imports).

## F1: Problem 14, first question

### Restatement

Lean statement (formal-conjectures `FormalConjectures/ErdosProblems/14.lean`
lines 36 to 43 and 51 to 52, identical at both commits apart from one import):

```lean
noncomputable def nonUniqueSumCount (A : Set ℕ) (N : ℕ) : ℝ :=
  ((Set.Icc 1 N) \ (allUniqueSums A)).ncard

noncomputable def almostSquareRoot (ε : ℝ) (N : ℕ) : ℝ :=
  N ^ (1/2 - ε)

theorem erdos_14.parts.i :
    answer(sorry) ↔ ∀ A, ∀ ε > 0, nonUniqueSumCount A ≫ almostSquareRoot ε := by sorry
```

By S1, S2 and S4, the target's type in the replay is `True ↔ Q`, where Q says:
for every set $A$ of natural numbers (0 included) and every real $\epsilon>0$
there are $c\in\mathbb R$ and $N_0$ such that for all $N\ge N_0$,
$N^{1/2-\epsilon}\le c\,E_A(N)$. Here $E_A(N)$ is the number of
$n\in\{1,\dots,N\}$ that do not have exactly one unordered representation
$n=a_1+a_2$ with $a_1,a_2\in A$ and $a_1=a_2$ allowed. The power is the real
power of the real number $N$, and $1/2$ is the real one half, because $\epsilon$
is real. $c$ and $N_0$ may depend on $A$ and $\epsilon$. Proving `True ↔ Q` is
proving Q.

Reading: for every $A\subseteq\{0,1,2,\dots\}$ and every $\epsilon>0$,
$E_A(N)\gg_\epsilon N^{1/2-\epsilon}$, which answers the first question yes,
with $B$ and $E_A$ defined as above. Question: "Let $A\subseteq\mathbb N$ ... Is
it true that for all $\epsilon>0$ and large $N$, $|\{1,\dots,N\}\setminus
B|\gg_\epsilon N^{1/2-\epsilon}$?", read by the Formulation with unordered
pairs, equal summands allowed, exceptions in $\{1,\dots,N\}$, $A$ among subsets
of $\{0,1,2,\dots\}$.

### Checklist

- Quantifiers and scope: pass. `∀ A, ∀ ε > 0` matches "Let $A$ ... for all
  $\epsilon>0$"; `IsBigO atTop` is "for large $N$" with a constant. The
  direction is right: `f ≫ g` unfolds to `IsBigO atTop g f`, so the statement
  bounds $N^{1/2-\epsilon}$ by a multiple of $E_A(N)$. Since
  $N^{1/2-\epsilon}>0$ for $N\ge1$, any witness $c$ is positive, so this is
  $E_A(N)\ge c^{-1}N^{1/2-\epsilon}$ eventually. The case
  $\epsilon\ge1/2$ is in both sides and only asks $E_A(N)\ge$ a positive
  constant eventually.
- Circularity: pass. The reading derives the answer from the target; nothing
  assumes the conclusion.
- Model and convention changes: pass. `allUniqueSums` is exactly "one
  unordered pair, equal summands allowed": a sum $2c$ with $c\in A$ and also
  $a+b$, $a\ne b$, fails the uniqueness clause because $(c,c)$ is neither
  $(a,b)$ nor $(b,a)$. `Set.Icc 1 N` is $\{1,\dots,N\}$, finite, so `ncard` is
  the true count with no junk value. The range of $A$ includes sets containing
  0; a universal statement over the larger range implies the one over subsets
  of the positive integers, so the Formulation's "only strengthens" is right.
- Finite and statistical overreach: pass. Nothing finite stands for the
  asymptotic statement; the "finite obstruction" is a statement for every
  $T\ge10^6$.
- Uniformity: pass. In the Lean statement the constant and threshold may
  depend on $A$ and $\epsilon$. The question fixes $A$ first ("Let $A$"), and
  the subscript in $\gg_\epsilon$ names the extra parameter, so the usual reading
  also lets them depend on $A$. The Claim's uniform bound ($12000$, $N_0=2\cdot
  10^{24}$, independent of $A$) is stronger than the target and is not the
  target.
- Extremal conclusions: pass with a scope note. "Leaves open only the best
  constant, between $1/12000$ and $2^{3/2}$" is right in the setting of the
  Erdős–Freud Remark it follows (one set inside $[1,n]$ for each $n$): for
  $n\ge2\cdot10^{24}$ the least $E_A(n)/\sqrt n$ over such sets lies above
  $1/12000$ by the uniform bound and at most $2^{3/2}$ by Proposition 2 as the
  problem page describes it. For a single infinite $A$ (the problem's own
  setting) the page gives no upper constant, and the sentence does not claim
  one.
- Consequences and composition: pass. Each consequence sentence is checked
  under Weakest steps.
- Computation: not applicable; no computation is in the subject or used.
- Reproduction: not applicable; the replay and rerun text was cut from the
  subject, and the replay is an explicit assumption.
- Source and verdict fidelity: pass. The page's account of `allUniqueSums`,
  the count range and the direction of `≫` matches the definitions in S4. The
  Erdős–Freud description is checked only against the problem page's own
  account of [ErFr91]; the paper and its library page were not in my read set.

Shared canonical modes and named patterns: see the table in "Shared checklist
verdicts", column F1.

### Weakest steps

1. **The answer marker is `True`.** Rederived in S2 from the elaborator source:
   with expected type `Prop` and the term `sorry`, the `alwaysTrue` branch
   returns the constant `True`. The page's "answers the first question yes"
   rests on this. Composition: `True ↔ Q` is provable exactly when Q is.
2. **The uniform bound gives the first answer.** If $12000\,E_A(N)>\sqrt N$ for
   $N\ge2\cdot10^{24}$, then for every $\epsilon>0$ and those $N$,
   $N^{1/2-\epsilon}\le N^{1/2}<12000\,E_A(N)$, so `IsBigO` holds with
   $c=12000$. The "hence" sentence follows.
3. **The finite obstruction gives the uniform bound.** Given $N\ge2\cdot
   10^{24}$, put $u=(N/2)^{1/4}\ge10^6$ and $T=\lfloor u\rfloor\ge10^6$. Then
   $2T^4\le N$, and $E_A$ is non-decreasing in $N$ (it counts a growing range
   minus a fixed set), so $T^2<1000(E_A(N)+1)$. Hence
   $12000\,E_A(N)>12T^2-12000\ge12(u-1)^2-12000$, and
   $12(u-1)^2-12000-\sqrt2\,u^2=(12-\sqrt2)u^2-24u-11988>0$ for $u\ge10^6$,
   while $\sqrt N=\sqrt2\,u^2$. So "both answers follow from one finite
   obstruction" holds whether $T$ ranges over integers or reals. Whether the
   records' lemma says this is outside the review.

### Strongest attack

I tried to show that the statement is weaker than the question through the
range and the implied constant. First, the range: if the problem's
$\mathbb N$ is the positive integers, the Lean statement quantifies over more
sets. A universal claim over more sets implies the claim over fewer, so the
target still answers the question yes. Second, the constant: if $\gg_\epsilon$
were read as uniform in $A$, the Lean statement (constant per $A$) would be
weaker than the question. The attack fails because the Statement fixes $A$
with "Let" before the asymptotic notation, and the subscript lists only
$\epsilon$; the Formulation adopts the reading with $A$ fixed. Third, junk
values: `1/2` might have been natural division (giving 0), and `ncard` is 0 on
infinite sets. Both fail: $\epsilon$ is real, so the whole exponent is real,
and the counted set is a subset of $\{1,\dots,N\}$. Fourth, notation: a
competing `≫` (category composition) is scoped and not opened, and in any case
could not typecheck as a `Prop` here. No difference found.

### Premises

- Consumed corpus claims: none. No claim ledger row is consumed; I read no
  ledger.
- External interfaces and reading depth: formal-conjectures definitions in S4
  and lines above, definitions read in full; `Answer.lean` elaborator read in
  full; Mathlib `IsBigO`, `IsBigOWith`, `Set.ncard`, `Filter.atTop`, real power
  and Lean core `Iff` and binder predicates read at the definition lines only.
  [ErFr91] Proposition 2 and Remark: unread; claims checked against the problem
  page's description only.
- Explicit assumptions: (A1) the record's file proves `Bounty.target` with the
  type its task's `Challenge.lean` gives it in the corpus's replay environment;
  (A2) the kept text's words "replayed" and "the replay" refer to that replay
  and add nothing to it; (A3) the elaboration facts in S1 and S2 are
  established by reading source, not by building; (A4) the records' internal
  lemmas `uniform_sqrt_bound` and `set_scale_obstruction` are taken as the page
  states them, for checking consequence sentences only.
- Batch order: no batch-internal citation; no order is needed.

### Verdict and limitations

**refutation-failed.** The type of `Erdos14.erdos_14.parts.i` in the replay is
`True ↔ Q` with Q as restated, which is what the page's reading says, and Q is
the first question as the Formulation reads it, answered yes. Limitations: the
`True` instantiation is established from source, not by elaboration; the
Erdős–Freud sentences are checked against the problem page's account only.

## F2: Problem 14, second question

### Restatement

Lean statement (`14.lean` lines 42 to 43 and 58 to 60, plus `nonUniqueSumCount`
above):

```lean
noncomputable def squareRoot (N : ℕ) : ℝ :=
  Real.sqrt N

theorem erdos_14.parts.ii :
    answer(sorry) ↔ ∃ (A : Set ℕ), IsLittleO atTop (nonUniqueSumCount A) squareRoot := by
  sorry
```

The target is `¬ (True ↔ R)`, where R says: some set $A$ of natural numbers has
$E_A(N)=o(\sqrt N)$, that is, for every $c>0$, eventually $E_A(N)\le c\sqrt N$.
The target is equivalent to: for every $A\subseteq\{0,1,2,\dots\}$, $E_A(N)$ is
not $o(N^{1/2})$. Reading: "no $A$ has $E_A(N)=o(N^{1/2})$", the answer no to
"Is it possible that $|\{1,\dots,N\}\setminus B|=o(N^{1/2})$?".

### Checklist

- Quantifiers and scope: pass. "Is it possible" is an existential over $A$;
  the negation is universal. `IsLittleO atTop` is the usual $o$.
- Circularity: pass; as F1.
- Model and convention changes: pass. Same `allUniqueSums` and count as F1.
  $N^{1/2}$ is `Real.sqrt` of the real $N$. Over the larger range of $A$, "no
  $A$ works" implies "no $A$ among subsets of the positive integers works", so
  the larger range strengthens the no.
- Finite and statistical overreach: pass; nothing finite stands for the
  asymptotic statement.
- Uniformity: pass. `IsLittleO` quantifies every $c>0$, each with its own
  threshold, as $o(\cdot)$ does.
- Extremal conclusions: pass; same Erdős–Freud check as F1.
- Consequences and composition: pass; see Weakest steps.
- Computation: not applicable.
- Reproduction: not applicable; as F1.
- Source and verdict fidelity: pass; as F1.

Shared canonical modes and named patterns: see column F2 of the shared table.

### Weakest steps

1. **Negating the marked biconditional.** With the marker `True` (S2), the
   target is `¬ (True ↔ R)`, which is equivalent to `¬ R`. This is the stated
   answer no. If the marker were left as a postponed `sorry`, the target would
   not express the answer; S2 rules this out in the replay.
2. **The uniform bound gives the second answer.** If $12000\,E_A(N)>\sqrt N$
   for all $N\ge2\cdot10^{24}$, then with $c=1/24000$ the bound
   $E_A(N)\le c\sqrt N$ fails at every such $N$, so $E_A$ is not $o(\sqrt N)$.
3. **"Neither answer implies the other."** Treat $E_A$ as an arbitrary
   non-decreasing count. $f(N)=\sqrt N/\log(N+2)$ is $\gg_\epsilon
   N^{1/2-\epsilon}$ for every $\epsilon$ yet is $o(\sqrt N)$, so the first
   answer does not give the second. A non-decreasing step function equal to
   $\sqrt{N_k}$ on $[N_k,N_{k+1})$ with $N_{k+1}=N_k^{4}$ is not $o(\sqrt N)$
   yet falls below $N^{1/4}$ just before each $N_{k+1}$, so the second answer
   does not give the first. The sentence holds as a statement about the shapes
   of the two answers; both being true, it cannot mean material implication.
   The Formulation's parenthetical "a negative answer there implies the answer
   no to the second question itself" I checked as well: representations of
   $n\le N$ use only elements at most $N$, so $E_A(N)=E_{A\cap[0,N]}(N)$; for
   $A$ containing 0, the shift $A+1$ gives $E_A(N)\ge E_{A+1}(N)-2$, so the
   finite analogue on $[1,n]$ covers sets containing 0 too.

### Strongest attack

I tried to show that the negated statement is weaker than the answer no
because $A$ could range more narrowly in Lean than in the question, or that the
answer no could hold vacuously. Neither works: the Lean range is the larger one,
so "no $A$" over it implies "no $A$" over positive integers; and the target is
the negation of an existential, not a statement about a particular junk $A$.
I also checked that `Real.sqrt` gives no junk on the domain: its argument is a
cast natural number, so it is the true square root. No difference found.

### Premises

As F1, with `IsLittleO` and `Real.sqrt` added to the Mathlib interfaces read at
the definition lines.

### Verdict and limitations

**refutation-failed.** The target is `¬ (True ↔ R)`, equivalent to "no $A$ has
$E_A(N)=o(N^{1/2})$", which is what the reading says and is the second
question answered no. Limitations as F1.

## F3: Problem 354, first question

### Restatement

Lean statement (formal-conjectures `FormalConjectures/ErdosProblems/354.lean`
lines 27, 30 to 34 and 40 to 41; the declaration is identical at both commits,
which differ in its docstring and in `parts.ii`):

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

The target is `True ↔ C`, where C says: for all reals $\alpha>0$, $\beta>0$
with $\alpha/\beta\notin\mathbb Q$, there is an integer $K$ such that every
integer $k\ge K$ equals $\sum_{i\in I}x_i$ for some finite
$I\subseteq\mathbb N$, where $x_{2s}=\lfloor2^s\alpha\rfloor$ and $x_{2t+1}=\lfloor2^t\beta\rfloor$.

Reading: title "The first question answered yes on a bounty-site Lean proof";
description "shows that the doubling floors of two reals with irrational ratio
form a complete sequence, answering the first question"; Claim "For all
$\alpha,\beta>0$ with $\alpha/\beta$ irrational, every sufficiently large
integer is $\sum_{s\in S}\lfloor2^s\alpha\rfloor+\sum_{t\in
T}\lfloor2^t\beta\rfloor$ for some finite $S,T\subset\mathbb N$", with the
quoted Lean and the account of `interleave`, `subseqSums'` and
`IsAddCompleteNatSeq'`; Covers "the first question only ...". Question: the
first question of the Statement, read by its "That is" clause.

### Checklist

- Quantifiers and scope: pass for the Claim section; fail for the description
  (see Strongest attack). `∀ᶠ k in atTop` over ℤ is "every sufficiently large
  integer", which for large thresholds is "all sufficiently large natural
  numbers". The question's "Let $\alpha,\beta\in\mathbb R_{>0}$" is universal,
  as in Lean.
- Circularity: pass.
- Model and convention changes: pass. Index sets, not values, are used at most
  once, so equal values at different indices count separately (the multiset),
  as the Formulation says. Exponent 0 is included on both sides: the
  Statement's multiset lists $\lfloor\alpha\rfloor$ and
  $\lfloor\beta\rfloor$, so its $\mathbb N$ contains 0. The base is the real 2.
- Finite and statistical overreach: not applicable; no finite or statistical
  evidence is in the subject.
- Uniformity: pass. $K$ may depend on $\alpha,\beta$ on both sides.
- Extremal conclusions: not applicable; no extremal claim.
- Consequences and composition: pass. "A finite index set is exactly a pair
  $(S,T)$" is right: $I\mapsto(\{s:2s\in I\},\{t:2t+1\in I\})$ is a bijection
  between finite subsets of $\mathbb N$ and pairs of finite subsets, and
  `interleave` sends $2s$ to $\lfloor2^s\alpha\rfloor$ ($2s\bmod2=0$,
  $2s/2=s$) and $2t+1$ to $\lfloor2^t\beta\rfloor$ ($(2t+1)/2=t$), so the sums
  agree.
- Computation: not applicable.
- Reproduction: not applicable; replay text cut, replay assumed.
- Source and verdict fidelity: pass for the quotation. The quoted
  `True ↔ ∀ α > 0, ∀ β > 0, Irrational (α / β) → IsAddCompleteNatSeq'
  (Erdos354.FloorMultiples.interleave α β 2)` is the target's type in the
  replay: the marker is `True` (S2), and `∀ᵉ (α > 0) (β > 0), P` expands to
  `∀ α > 0, ∀ β > 0, P` (S4, Batteries lines 48 to 49 and 55), which core
  expands to `∀ α, α > 0 → ∀ β, β > 0 → P` in both. The two texts elaborate
  to the same term, with $\alpha,\beta:\mathbb R$ fixed by `Irrational`.

Shared canonical modes and named patterns: see column F3 of the shared table.

### Weakest steps

1. **The quotation is the target's type.** Derived above from the binder
   macros and S2. The fully qualified name in the quotation is the name the
   source's `FloorMultiples.interleave` resolves to inside `namespace
   Erdos354`.
2. **Completeness over ℤ equals the question's completeness over ℕ.** For an
   integer threshold $K$, "every integer $k\ge K$" and "every natural $n\ge
   \max(K,0)$" are the same condition up to the choice of threshold, and the
   question only asks for some threshold.
3. **Covers.** The target says nothing about strong completeness (deleting
   finitely many terms), nothing about the set of distinct values (a stronger
   requirement that the multiset reading does not imply), nothing about a base
   $\gamma\in(1,2)$, and assumes an irrational ratio, so the rational-ratio
   cases are untouched. Each Covers clause is a true limit of the target.

### Strongest attack

**Succeeded, at the description only.** The description says the Lean proof
"shows that the doubling floors of two reals with irrational ratio form a
complete sequence". It drops the hypothesis $\alpha,\beta>0$, which the Lean
statement carries (`∀ᵉ (α > 0) (β > 0)`). Read as written, the description
states a false proposition. Witness: $\alpha=-1$, $\beta=-\sqrt2$. The ratio
$1/\sqrt2$ is irrational. Every term $\lfloor2^s\cdot(-1)\rfloor=-2^s$ and
$\lfloor-2^t\sqrt2\rfloor$ is negative, so every finite sum is at most 0 and no
positive integer is a sum; the sequence is not complete. The Lean statement
does not cover this case. So the reading's description says something stronger
than the Lean statement, and false. The title, the Claim section, the quoted
Lean, the account of the definitions and the Covers paragraph all carry the
positivity hypothesis or tie the result to the first question, and each of them
agrees with the Lean statement; the target answers the first question yes.
The repair is one word: "two positive reals".

### Premises

- Consumed corpus claims: none.
- External interfaces and reading depth: `FloorMultiples`, `interleave`,
  `subseqSums'`, `IsAddCompleteNatSeq'` read in full; `Answer.lean` read in
  full; Batteries extended binders read in full; Mathlib `Irrational`,
  `Int.floor`, `Filter.atTop` and Lean core binder predicates read at the
  definition lines.
- Explicit assumptions: (A1), (A2) and (A3) as F1.
- Batch order: none needed.

### Verdict and limitations

**refuted-as-stated.** The difference lies in the claim page's description.
The description says the result holds for the doubling floors of any two reals
with irrational ratio. The Lean statement assumes $\alpha>0$ and $\beta>0$, and
the description's proposition is false without them (witness $\alpha=-1$,
$\beta=-\sqrt2$). Everything else under F3 survived: the quoted Lean is the
target's type in the replay, the Claim section and Covers say exactly what it
says, and it is the first question of Problem 354 with the answer yes, and only
that question. Limitations: the `True` instantiation and the binder expansion
are established from source, not by elaboration.

## F4: Problem 10, the Grechuk variant

### Restatement

Lean statement (formal-conjectures `FormalConjectures/ErdosProblems/10.lean`
lines 31 to 33 and 92 to 93; the file is byte-identical at both commits):

```lean
abbrev sumPrimeAndTwoPows (k : ℕ) : Set ℕ :=
  { p + (pows.map (2 ^ ·)).sum | (p : ℕ) (pows : Multiset ℕ) (_ : p.Prime)
    (_ : pows.card ≤ k)}

theorem erdos_10.variants.grechuk :
    Set.Infinite <| {n : ℕ | Even n} \ sumPrimeAndTwoPows 3 := by
```

The target says: infinitely many even natural numbers $n$ are not of the form
$p+2^{e_1}+\dots+2^{e_j}$ with $p$ prime, $0\le j\le3$, exponents $e_i\ge0$ and
repeats allowed. No answer marker occurs. Reading: the Claim's $S_k$ (natural
numbers that are a prime plus at most $k$ powers of 2, with $2^0=1$ and
repeated powers allowed) and "the even numbers outside $S_3$ form an infinite
set"; the quoted `({n | Even n} \ Erdos10.sumPrimeAndTwoPows 3).Infinite`; the
bearing sentences ($k\le3$ fails, any $k$ answering yes is at least 4, a
partial no, no decision for larger $k$); Covers. Question: "Is there some $k$
such that every large integer is the sum of a prime and at most $k$ powers of
2?" (no Formulation).

### Checklist

- Quantifiers and scope: pass. `Set.Infinite` of the difference is "infinitely
  many". The single even number 0 lies outside $S_3$ for a trivial reason
  (every element of $S_3$ is at least 2), but one point cannot make the set
  infinite, so no degenerate case trivialises the statement.
- Circularity: pass.
- Model and convention changes: pass. `2 ^ ·` over ℕ includes $2^0=1$; a
  multiset allows repeats; `card ≤ k` gives "at most $k$". This matches the
  Claim's $S_k$. The Lean convention is the widest natural one (exponent 0 and
  repeats allowed), so the representable set of any narrower reading of the
  question is a subset of $S_k$, and an exception in Lean is an exception in
  every such reading, as Covers says.
- Finite and statistical overreach: pass. The single example `1117175146`
  (a separate declaration) is not used for the infinitude; the target is the
  infinite statement. The docstring's heuristic ("parity considerations ...
  suggest") is motivation in the source and is not offered as proof.
- Uniformity: not applicable; no constants.
- Extremal conclusions: pass. "Any $k$ answering it yes is at least 4" is a
  lower bound checked below; nothing claims 4 suffices.
- Consequences and composition: pass; see Weakest steps.
- Computation: not applicable.
- Reproduction: not applicable; replay text cut, replay assumed.
- Source and verdict fidelity: pass for the quotation, which is the same term
  as the source (`Set.Infinite <| s` is `s.Infinite`; `{n | Even n}` takes
  $n:\mathbb N$ from the difference with a `Set ℕ`). The attribution of the
  variant to the erdosproblems.com commentary is checked only against the
  formal-conjectures docstring (lines 85 to 90), which credits the observation
  and ends in a closing parenthesis; erdosproblems.com was outside my read set.
  The "claim value" that the Claim section mentions was cut with the page
  metadata and is not checked.

Shared canonical modes and named patterns: see column F4 of the shared table.

### Weakest steps

1. **The bearing on the question.** For $k\le3$, $S_k\subseteq S_3$ (a multiset
   with at most $k$ elements has at most 3). An infinite set of natural numbers
   is unbounded, so for every $k\le3$ there are arbitrarily large even numbers
   outside $S_k$, and "every large integer is in $S_k$" fails. Hence no
   $k\le3$ answers the question yes, in Lean's convention and in every narrower
   one. The claim's "any $k$ answering it yes is at least 4", "a partial no,
   the answer no for every $k\le3$" and "it does not decide whether a larger
   $k$ exists" all follow and claim no more.
2. **"Integers" in the description and Covers.** The description and Covers
   say "infinitely many even integers". Read over all of ℤ, that would be
   trivial (no negative integer is a prime plus powers of 2). The page fixes
   the universe: the Claim defines $S_k$ as a set of natural numbers, Covers
   names the catalog's convention, and the problem's own Statement uses
   "integer" for positive integers ("every large integer"). In that stated
   convention the sentences say what the Lean statement says. This is a wording
   finding, not a difference in the reading (contrast F3, where no convention
   supplies the dropped positivity hypothesis).
3. **Two trees.** F4's task pins formal-conjectures `f7349f32…` with the audit
   patch of `2cd3426e…`, on `v4.27.0` with Mathlib `a3a10db0…`; the replay
   used `7d1a8c99…` with the patch of `7af5c264…` and the port, on `v4.34.1`
   with Mathlib `d13f23b7…`. `10.lean` is byte-identical in both; neither
   patch touches it; the port does not touch it. The Mathlib definitions it
   reaches (`Nat.Prime`, `Even`, `Set.Infinite`, `Multiset.card`,
   `Multiset.map`, `Multiset.sum`) have the same text at `a3a10db0…`,
   `0df444a3…` and `d13f23b7…`; `Set.Infinite` moved file at `d13f23b7…`
   without changing its definition. So the statement is the same in both trees.

### Strongest attack

I tried to show that the target is weaker than the claimed bearing because the
question might use a more permissive notion of "powers of 2" or of "integer",
under which the exceptions in Lean's convention could be representable. No such
reading exists among natural ones: Lean already admits exponent 0 and repeated
powers, the prime is a natural prime, and the question's integers are large and
so positive. I also tried the degenerate cases: the even number 0 is a
trivial exception but only one, and "at most $k$" with $k=3$ includes fewer
powers, which only enlarges $S_3$ and so makes the target stronger, not weaker.
No difference found.

### Premises

- Consumed corpus claims: none.
- External interfaces and reading depth: `sumPrimeAndTwoPows` and the
  declaration read in full at both commits; Mathlib `Nat.Prime`, `Even`,
  `Set.Infinite`, `Multiset.card`, `Multiset.map`, `Multiset.sum` read at the
  definition lines at all three Mathlib revisions.
- Explicit assumptions: (A1), (A2) and (A3) as F1.
- Batch order: none needed.

### Verdict and limitations

**refutation-failed.** The type of `Erdos10.erdos_10.variants.grechuk` is
"infinitely many even natural numbers lie outside $S_3$", which is what the
Claim section states, in the convention its Claim and Covers paragraphs give.
It bears on the question exactly as the page says: no $k\le3$ works, and
nothing is decided for $k\ge4$. The declaration and every definition it reaches
are the same in the task's tree and the replay tree. Limitations: the
attribution to the erdosproblems.com commentary and the claim value were not
checkable from my read set.

## Shared checklist verdicts

Verdicts per claim on the shared canonical failure modes and named patterns.
"n/a" means the item does not apply, for the reason given.

| Item                                    | F1   | F2   | F3   | F4   | Reason                                                                                    |
| --------------------------------------- | ---- | ---- | ---- | ---- | ----------------------------------------------------------------------------------------- |
| "almost all" upgraded to "all"          | pass | pass | pass | pass | No almost-all anywhere; eventual quantifiers match on both sides                          |
| Induction presupposing termination      | n/a  | n/a  | n/a  | n/a  | No induction in the subject; proofs not under review                                      |
| Heuristics presented as proofs          | pass | pass | pass | pass | No heuristic is offered as proof; F4's docstring heuristic is only motivation             |
| Circular use of an equivalent statement | pass | pass | pass | pass | Readings derive answers from targets, never the reverse                                   |
| Exceptional sets dropped from density   | pass | pass | pass | pass | F1, F2 count exceptions exactly; F3 keeps "sufficiently large"; F4 keeps the even 0       |
| Finite verification overreach           | pass | pass | n/a  | pass | F3 has no finite evidence; elsewhere nothing finite stands for an infinite statement      |
| Relaxed system for actual objects       | n/a  | n/a  | n/a  | n/a  | No relaxed or averaged system appears                                                     |
| Model-class transport                   | pass | pass | n/a  | pass | Range and convention changes checked by entailment (F1, F2 range of A; F4 convention)     |
| Uniformity from finitely many instances | pass | pass | pass | n/a  | Constants' dependence stated and matched; F4 has no constants                             |
| Extremal claims in own units            | pass | pass | n/a  | pass | F1, F2: best-constant sentence checked as a ratio to the square root; F4: lower bound k≥4 |
| Consequence sentences as claim surfaces | pass | pass | pass | pass | Each "hence" checked separately under Weakest steps                                       |
| Carry hypotheses actually used          | pass | pass | fail | pass | F3's description drops α, β > 0 (the finding)                                             |
| Composition inherits unproved premises  | pass | pass | pass | pass | Answers rest on the targets (A1), not on the unreviewed lemmas                            |
| Reproducibility notes are claims        | n/a  | n/a  | n/a  | n/a  | Rerun and replay text was cut from the subject                                            |
| Verifier quotations are claims          | n/a  | n/a  | n/a  | n/a  | Verifier and standing text is outside the reviewer's subject; the grader checks it        |
| Verdict words spelled in full           | pass | pass | pass | pass | This report writes them in full                                                           |
| Certified-bracket functions fail loudly | n/a  | n/a  | n/a  | n/a  | No numeric routine                                                                        |
| Harness leg with no failing input       | n/a  | n/a  | n/a  | n/a  | No harness                                                                                |
| Gate reads caches                       | n/a  | n/a  | n/a  | n/a  | No gate in the subject; I ran none                                                        |

The two neighbouring disciplines (correlated samples, coverage of each check)
do not arise: no statistics, and no check's coverage is claimed beyond the
statements.

## Findings

1. **F3, refuted-as-stated.** The claim page's description omits
   $\alpha,\beta>0$; as written it is false (witness $\alpha=-1$,
   $\beta=-\sqrt2$). The rest of F3 is faithful. Repair: "two positive reals".
2. **F4 wording.** The description and Covers say "even integers" where the
   Lean statement and the Claim section mean even natural numbers; the page's
   stated convention resolves it, but "even natural numbers" (or "positive
   even integers") would remove the ambiguity.
3. **F1 and F2 wording.** "Neither answer implies the other" is true only as a
   statement about the forms of the two answers; since both answers are
   claimed true, it should say that neither follows from the other by an
   argument about growth rates alone. "The best constant, between $1/12000$ and
   $2^{3/2}$" is right for the Erdős–Freud finite setting in which it is
   placed, not for a single infinite set $A$.
4. **Outside the four claims (flagged, not judged).** At formal-conjectures
   `f7349f32…`, `Erdos354.erdos_354.parts.ii` uses base `2` where it should use
   `γ`; at `7d1a8c99…` it uses `γ`. The main declaration `Erdos10.erdos_10`
   asks for every integer at least 2, not every large integer. In the task
   trees' unported `lakefile.toml`, two libraries glob the same problem modules
   with different answer settings; the port removes the postponing one.

## Assignment defects

1. **Read set and the root import files.** The problem files import
   `FormalConjecturesUtil`, whose source is the root file
   `FormalConjecturesUtil.lean`, which in turn imports the root file
   `FormalConjecturesForMathlib.lean`. Neither root file is "under" the folders
   that section 3.3 item 3 names. I read both, for their import lists only, to
   find which modules supply `≫`, `allUniqueSums` and `IsAddCompleteNatSeq'`.
   The read set should name them.
2. No consumed corpus claim was found; the "none" ledger list stands.

## Exposure

The corpus repository's root agent-instructions file was placed in my context
by the tool environment at the start, without my opening it (see Subject and
independence). It contains general repository rules and nothing about this
subject.
