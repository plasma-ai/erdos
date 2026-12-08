---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2/review
title: "Statement-fidelity review of the second-question Lean target for Problem 1132"
desc: |
  The reviewer's report of 2026-12-07 on whether the corpus's statement of
  the second-question theorem says what Problem 1132's second question and
  part (ii) of Gu's claim say: verdict refutation-failed, with a finding on
  each row and each Covers sentence and an optional rewording of one Claim
  sentence.
created: 2026-12-07T21:54:02Z
updated: 2026-12-07T21:54:02Z
---

# Statement-fidelity review of the second-question Lean target for Problem 1132

***

Verdict on the claim's part (ii) as it bears on the second question:
**refutation-failed**. The Lean target `Erdos1132.nested_sharp_limsup` states the
second question of the problem's Statement as the Statement poses it, it is the
claim's part (ii) read for the rows of one sequence, and both sentences of the
Covers paragraph survived the attacks below. One sentence of the Claim paragraph
that bears on part (ii) is loosely worded; an exact replacement is offered under
"Findings by row and by sentence". It does not change the verdict.

## Subject and independence

### Reviewer

The reviewer is a Claude Opus 5.5 agent, acting as the statement-fidelity
reviewer under a charge to refute. It ran in a fresh context. It was given only
the assignment file and operating instructions that say where the files are and
how to run the tools. It took no part in writing the claim, the problem page,
the Lean development or the corpus's statement file, and it has not seen the
context in which any of them was written. It had no contact with the authors,
the grader or anyone else during the examination. A distinct grader grades this
report.

Date of the examination: 2026-12-07 (UTC).

### Subject

The corpus subject, frozen as of 2026-12-06T06:59:01Z:

- `library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/assets/second_question/mathematical_subject.md`:
  the problem's Statement and Formulation and the claim's Claim and Covers
  paragraphs.
- `library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/assets/second_question/SecondQuestionChallenge.lean`:
  the corpus's statement file, holding the definition `Erdos1132.lebesgue` and
  the target statement `Erdos1132.nested_sharp_limsup` (with a deliberate
  `sorry`).

The assignment file in the same folder governed the review.

### External source

The Lean development is the public repository `plasma-ai/erdos-1132` at commit
`62bb47d2a37462e6416a67465f900bfda8cbbb60`, on Lean and Mathlib `v4.35.0`. This
review relies on that exact content. It read an extracted, built copy of that
tree. The copy also holds the corpus statement file as
`Erdos1132/SecondQuestionChallenge.lean`.

### Claim scope and convention

The claim under review is part (ii) of the write-up's Theorem 1 as the Claim
paragraph states it, read for the prefix rows $x_1,\ldots,x_n$ of one infinite
sequence, together with the Covers paragraph's sentences, against the
Statement's second question. Part (ii) for non-nested arrays, part (i), the
dense-set result and the companion note carry no Lean target and are outside
this review. The conventions are those the Lean files fix; the assignment adds
none. Whether the target's proof is correct is not reviewed: a separate
mechanical record covers the build and the kernel.

### Allowed material and actual reading

Allowed: the assignment; the two subject files above; in the external tree, the
three files `Erdos1132/SecondQuestionChallenge.lean`,
`Erdos1132/SecondQuestion.lean` and `Erdos1132/Statement.lean`; the Mathlib and
Lean core sources at the pinned revisions, for the names the target reaches; and
the rule pages `docs/verification.md` (in full), `docs/anatomy.md` (sections
"Tiers" and "Problems and claims") and `docs/lean_authoring.md` (sections
"Statement fidelity and data discipline" and "Statement fidelity and
validation"), each at the corpus commit of 2026-12-06T06:59:01Z, printed by
`git show` with a path.

Actually read:

- The assignment, in full, first.
- Both subject files, in full.
- The three permitted tree files, in full (statements, definitions, module
  documentation and the one visible proof line, which was not audited).
- `docs/verification.md` in full. For `docs/anatomy.md` and
  `docs/lean_authoring.md`, the list of section headings (to locate the
  sections) and the named sections only.
- Mathlib sources, under the tree's package folder `.lake/packages/mathlib/`.
  The files and declarations are listed under "Premises". No Lean core source was
  needed: the meaning of the core names involved (`Fin`, `Fin.val`, `Nat.cast`)
  is fixed by the elaborated output and the support proofs.

### Exclusions and exposure

No excluded mathematical material reached the review. The following minor reads
fell outside the permitted list; none bears on the mathematics, and the grader
rules on them:

1. A directory listing of the external tree's top folder and of its
   `Erdos1132/` folder. It showed file and folder names only (for example
   `Challenge.lean`, `Solution.lean`, `blueprint`, `paper`, `vendor`, and module
   names such as `NestedDensity.lean` and `SineRigidity.lean`). No file was
   opened.
2. The one-line toolchain pin `lean-toolchain` of the tree, printed while
   locating the toolchain. It read `leanprover/lean4:v4.35.0`, which the
   assignment already states.
3. The rule pages `docs/anatomy.md` and `docs/lean_authoring.md` were saved
   whole to a scratch file by the `git show` command; only their heading lists and
   the named sections were displayed and read.

Links in the subject, in the tree's module documentation (a forum thread and an
archive DOI) and in Mathlib comments were not followed. No web request of any
kind was made. No message was sent or received. No git command other than
`git show <commit>:<path>` for the three rule pages was run on the corpus, and no
git command that writes was run anywhere.

The subject files were not changed during the examination. Their modification
times precede its start, and copies taken during the examination were
byte-identical to the files at its end. The assignment permits `git show` only
for the rule pages, so the subject files were not compared with the corpus
commit; they are taken as the frozen extraction the assignment names.

The corpus statement file and the tree's copy
`Erdos1132/SecondQuestionChallenge.lean` were byte-identical during the
examination (`diff` reported no difference). This agrees with the second
explicit assumption of the assignment, which remains an assumption as to
provenance.

### Independent reasoning and code

The reasoning is in this report. The support files are Lean files under
`library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/second_question/statement_fidelity/util/`.
Each command below runs from the folder of the extracted, built tree (written
`<tree>`), with `<util>` for the folder just named, given as an absolute path.
No command builds, fetches or changes the tree; `lake env lean` elaborates a
single file and writes nothing.

1. `util/TargetMeaning.lean` imports the corpus statement module
   `Erdos1132.SecondQuestionChallenge` from the built tree (and
   `Mathlib.Data.Fin.Tuple.Sort` for sorting). It proves facts about the
   definitions the target uses, without using the target's proof: it unfolds
   `Erdos1132.lebesgue` to the textbook formula, shows reordering invariance and
   the sorted reordering, checks the conventions for rows 0 and 1, the logarithm,
   π, the `EReal` limsup, the measure and "almost every", proves the whole target
   type equivalent to a textbook statement (`target_iff_unfolded`, which reads
   the target's type through `type_of%`), and checks that the hypotheses can be
   met, that "almost every" cannot become "every" and that the quantifiers cannot
   be swapped.
   Command: `cd <tree> && lake env lean <util>/TargetMeaning.lean`.
   It printed, and exited 0:

   ```text
   'E1132Q2Review.target_iff_unfolded' depends on axioms: [propext, Classical.choice, Quot.sound]
   'E1132Q2Review.sorted_row' depends on axioms: [propext, Classical.choice, Quot.sound]
   'E1132Q2Review.every_point_version_fails' depends on axioms: [propext, Classical.choice, Quot.sound]
   'E1132Q2Review.swapped_order_fails' depends on axioms: [propext, Classical.choice, Quot.sound]
   ```

   No `sorryAx` appears, so none of these depends on the target's proof hole.

2. `util/print_suffix.lean` is three commands that print, with `pp.all` (every
   implicit argument, instance and universe shown), the type of
   `Erdos1132.nested_sharp_limsup` and the definition of `Erdos1132.lebesgue`. It
   is appended to each of the two statement sources and the result is elaborated
   from source:

   ```text
   cd <tree>
   cat Erdos1132/SecondQuestionChallenge.lean <util>/print_suffix.lean | lake env lean --stdin > challenge_print.txt
   cat Erdos1132/SecondQuestion.lean <util>/print_suffix.lean | lake env lean --stdin > tree_print.txt
   diff <(tail -n +2 challenge_print.txt) tree_print.txt
   ```

   Both runs exited 0. The first line of `challenge_print.txt` is
   ``<stdin>:45:8: warning: declaration uses `sorry` `` (the deliberate hole). The
   `diff` of the rest against `tree_print.txt` was empty: the two elaborated
   statements and the two elaborated definitions are identical, term for term.
   The printed type and definition are reproduced under "Restatement".

3. `util/CopyAgreement.lean` imports the development module
   `Erdos1132.SecondQuestion`. In its own namespace it holds the corpus file's
   definition and target statement, copied character for character, and proves
   that statement by applying `Erdos1132.nested_sharp_limsup` with no other step.
   It also proves by `rfl` that the copied definition is the development's
   `Erdos1132.lebesgue`.
   Command: `cd <tree> && lake env lean <util>/CopyAgreement.lean`. It exited 0
   and printed:

   ```text
   E1132Q2Copy.nested_sharp_limsup : ∀ (nodes : ℕ → ℝ),
     Function.Injective nodes →
       (∀ (i : ℕ), nodes i ∈ Set.Icc (-1) 1) →
         ∀ᵐ (x : ℝ) ∂MeasureTheory.MeasureSpace.volume.restrict (Set.Ioo (-1) 1),
           ↑(2 / Real.pi) ≤
             Filter.limsup (fun n => ↑(E1132Q2Copy.lebesgue (fun i => nodes ↑i) x / Real.log ↑n)) Filter.atTop
   ```

4. `util/CopyAgreementMutant.lean` is `CopyAgreement.lean` with `Set.Ioo` in
   the measure replaced by `Set.Icc`. It must fail, and it shows that the
   agreement check of item 3 has a failing input.
   Command: `cd <tree> && lake env lean <util>/CopyAgreementMutant.lean`. It
   exited 1 and printed (path shortened to the file name):

   ```text
   CopyAgreementMutant.lean:28:2: error: Type mismatch
     Erdos1132.nested_sharp_limsup nodes hdistinct hbounds
   has type
     ∀ᵐ (x : ℝ) ∂volume.restrict (Set.Ioo (-1) 1),
       ↑(2 / Real.pi) ≤ limsup (fun n => ↑(Erdos1132.lebesgue (fun i => nodes ↑i) x / Real.log ↑n)) atTop
   but is expected to have type
     ∀ᵐ (x : ℝ) ∂volume.restrict (Set.Icc (-1) 1),
       ↑(2 / Real.pi) ≤ limsup (fun n => ↑(lebesgue (fun i => nodes ↑i) x / Real.log ↑n)) atTop
   ```

5. The three permitted tree files were also elaborated from source, one at a
   time: `cd <tree> && lake env lean Erdos1132/Statement.lean` (no output, exit
   0), `lake env lean Erdos1132/SecondQuestion.lean` (no output, exit 0) and
   `lake env lean Erdos1132/SecondQuestionChallenge.lean` (only the warning
   ``declaration uses `sorry` `` at line 45, exit 0).

A plain `#print` from a file that imports the compiled module omits the
`@[expose]` mark that the `--stdin` runs show; otherwise the outputs of items 2
and 3 agree with the compiled modules. The mark only controls visibility of the
definition's body under Lean's module system and does not change its meaning;
the `rfl` of item 3 shows the body is visible and equal.

## Restatement

### Definitions unfolded to imported names

The target uses one local definition and these imported names (files are under
`.lake/packages/mathlib/`):

- `Erdos1132.lebesgue nodes t := ∑ i : Fin n, |(Lagrange.basis Finset.univ nodes i).eval t|`,
  for `nodes : Fin n → ℝ`. The definition text is identical in the corpus
  statement file and in the tree's `Erdos1132/Statement.lean`, and the
  elaborated bodies are identical (support items 2 and 3).
- `Lagrange.basis s v i := ∏ j ∈ s.erase i, Lagrange.basisDivisor (v i) (v j)` and
  `Lagrange.basisDivisor x y := C (x - y)⁻¹ * (X - C y)`
  (`Mathlib/LinearAlgebra/Lagrange.lean`). Evaluating at `t` gives
  $\prod_{j\ne i}(t-v_j)/(v_i-v_j)$, with Lean's inverse sending `0` to `0`.
  `TargetMeaning.lean` proves
  `lebesgue v t = ∑ k, |(∏ i ∈ univ.erase k, (t - v i)) / (∏ i ∈ univ.erase k, (v k - v i))|`
  for every `v` (`lebesgue_eq_formula`), and that no denominator is zero when `v`
  is injective (`denominator_ne_zero`). A computed value: for nodes `0, 1/2` at
  `t = -1` the function is `3 + 2 = 5` (`lebesgue_example`); without the absolute
  values it would be `1`.
- `Real.log x := if x = 0 then 0 else expOrderIso.symm ⟨|x|, _⟩`
  (`Mathlib/Analysis/SpecialFunctions/Log/Basic.lean`): the natural logarithm of
  `|x|`, and `0` at `0`. `Real.log 1 = 0`. `Real.log (Real.exp y) = y`
  (`log_is_natural`).
- `Real.pi := 2 * Classical.choose exists_cos_eq_zero`, twice the zero of the
  cosine in `[1, 2]` (`Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean`).
  `cos (π / 2) = 0` and `2 ≤ π ≤ 4` (`pi_checks`), which leaves only π.
- Division on `ℝ` is `a / b = a * b⁻¹` with `0⁻¹ = 0`, so `a / 0 = 0` (`div_zero`,
  `Mathlib/Algebra/GroupWithZero/Basic.lean`).
- `EReal := WithBot (WithTop ℝ)`, the extended reals, with the coercion
  `Real.toEReal` (`Mathlib/Data/EReal/Basic.lean`).
- `Filter.limsup u f := limsSup (map u f)`, and `limsSup f := sInf {a | ∀ᶠ n in f, n ≤ a}`
  (`Mathlib/Order/LiminfLimsup.lean`). On `ℕ` with `atTop` this equals
  $\inf_N\sup_{n\ge N}u_n$ (`limsup_eq_iInf_iSup_of_nat`; `limsup_eq_inf_sup`). In
  the complete lattice `EReal` this is the ordinary extended-real limit superior:
  an unbounded sequence has limsup `⊤` (`limsup_natCast`), with no junk value.
- `MeasureTheory.ae μ` is the filter of sets whose complement is `μ`-null, and
  `∀ᵐ x ∂μ, p x` is `Filter.Eventually p (ae μ)`; `ae_iff` says this holds iff
  `μ {x | ¬ p x} = 0` (`Mathlib/MeasureTheory/OuterMeasure/AE.lean`).
- `Measure.restrict μ s` with `restrict_apply'`: for measurable `s`,
  `μ.restrict s t = μ (t ∩ s)` for every set `t`
  (`Mathlib/MeasureTheory/Measure/Restrict.lean`).
- `volume : Measure ℝ` is `Real.measureSpace`, the Haar measure of the standard
  orthonormal basis (`Mathlib/MeasureTheory/Measure/Haar/OfBasis.lean`), which
  equals the Stieltjes measure of the identity, that is, Lebesgue measure
  (`Real.volume_eq_stieltjes_id`, `Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean`;
  `volume_is_lebesgue`). The interval `(-1, 1)` has volume `2`
  (`volume_Ioo_neg_one_one`).
- `Set.Icc (-1) 1` is the closed interval $[-1,1]$, `Set.Ioo (-1) 1` the open
  interval $(-1,1)$, `Function.Injective` is pairwise distinctness, `Fin.val`
  the index in $\{0,\ldots,n-1\}$, and `(n : ℝ)` the cast of a natural number.

The elaborated target, as both statement sources print it with `pp.all`
(support item 2), is:

```text
Erdos1132.nested_sharp_limsup : ∀ (nodes : Nat → Real) (hdistinct : @Function.Injective.{1, 1} Nat Real nodes)
  (hbounds :
    ∀ (i : Nat),
      @Membership.mem.{0, 0} Real (Set.{0} Real) (@Set.instMembership.{0} Real)
        (@Set.Icc.{0} Real Real.instPreorder
          (@Neg.neg.{0} Real Real.instNeg (@OfNat.ofNat.{0} Real (nat_lit 1) (@One.toOfNat1.{0} Real Real.instOne)))
          (@OfNat.ofNat.{0} Real (nat_lit 1) (@One.toOfNat1.{0} Real Real.instOne)))
        (nodes i)),
  @Filter.Eventually.{0} Real
    (fun (x : Real) =>
      @LE.le.{0} EReal (@Preorder.toLE.{0} EReal (@PartialOrder.toPreorder.{0} EReal instPartialOrderEReal))
        (Real.toEReal
          (@HDiv.hDiv.{0, 0, 0} Real Real Real (@instHDiv.{0} Real (@DivInvMonoid.toDiv.{0} Real Real.instDivInvMonoid))
            (@OfNat.ofNat.{0} Real (nat_lit 2)
              (@instOfNatAtLeastTwo.{0} Real (nat_lit 2) Real.instNatCast
                (@Nat.instAtLeastTwoHAddOfNat (@OfNat.ofNat.{0} Nat (nat_lit 1) (instOfNatNat (nat_lit 1)))
                  (@Nat.instNeZeroSucc (@OfNat.ofNat.{0} Nat (nat_lit 0) (instOfNatNat (nat_lit 0)))))))
            Real.pi))
        (@Filter.limsup.{0, 0} EReal Nat
          (@ConditionallyCompleteLinearOrder.toConditionallyCompleteLattice.{0} EReal
            (@ConditionallyCompleteLinearOrderBot.toConditionallyCompleteLinearOrder.{0} EReal
              (@CompleteLinearOrder.toConditionallyCompleteLinearOrderBot.{0} EReal instCompleteLinearOrderEReal)))
          (fun (n : Nat) =>
            Real.toEReal
              (@HDiv.hDiv.{0, 0, 0} Real Real Real
                (@instHDiv.{0} Real (@DivInvMonoid.toDiv.{0} Real Real.instDivInvMonoid))
                (@Erdos1132.lebesgue n (fun (i : Fin n) => nodes (@Fin.val n i)) x)
                (Real.log (@Nat.cast.{0} Real Real.instNatCast n))))
          (@Filter.atTop.{0} Nat Nat.instPreorder)))
    (@MeasureTheory.ae.{0, 0} Real
      (@MeasureTheory.Measure.{0} Real (@MeasureTheory.MeasureSpace.toMeasurableSpace.{0} Real Real.measureSpace))
      (@MeasureTheory.Measure.instFunLike.{0} Real
        (@MeasureTheory.MeasureSpace.toMeasurableSpace.{0} Real Real.measureSpace))
      (@MeasureTheory.Measure.instOuterMeasureClass.{0} Real
        (@MeasureTheory.MeasureSpace.toMeasurableSpace.{0} Real Real.measureSpace))
      (@MeasureTheory.Measure.restrict.{0} Real
        (@MeasureTheory.MeasureSpace.toMeasurableSpace.{0} Real Real.measureSpace)
        (@MeasureTheory.MeasureSpace.volume.{0} Real Real.measureSpace)
        (@Set.Ioo.{0} Real Real.instPreorder
          (@Neg.neg.{0} Real Real.instNeg (@OfNat.ofNat.{0} Real (nat_lit 1) (@One.toOfNat1.{0} Real Real.instOne)))
          (@OfNat.ofNat.{0} Real (nat_lit 1) (@One.toOfNat1.{0} Real Real.instOne)))))
@[expose] def Erdos1132.lebesgue : {n : Nat} → (nodes : Fin n → Real) → (t : Real) → Real :=
fun {n : Nat} (nodes : Fin n → Real) (t : Real) =>
  @Finset.sum.{0, 0} (Fin n) Real Real.instAddCommMonoid (@Finset.univ.{0} (Fin n) (Fin.fintype n)) fun (i : Fin n) =>
    @abs.{0} Real Real.lattice Real.instAddGroup
      (@Polynomial.eval.{0} Real
        (@CommSemiring.toSemiring.{0} Real
          (@Semifield.toCommSemiring.{0} Real (@Field.toSemifield.{0} Real Real.instField)))
        t
        (@Lagrange.basis.{0, 0} Real Real.instField (Fin n) (instDecidableEqFin n)
          (@Finset.univ.{0} (Fin n) (Fin.fintype n)) nodes i))
```

The constant `Erdos1132.lebesgue` in the development's theorem is the one from
`Erdos1132/Statement.lean`, not a name captured by the module's
`open Anonymous1132`: the printed type names `Erdos1132.lebesgue`, and its body
is the body above.

### The target in ordinary words

For every sequence $y_0,y_1,y_2,\ldots$ of pairwise distinct real numbers in the
closed interval $[-1,1]$, there is a set $E\subset(-1,1)$ of Lebesgue measure
zero such that for every $x\in(-1,1)\setminus E$,

$$
\limsup_{n\to\infty} Q_n(x)\ \ge\ \frac2\pi,
$$

the limit superior taken in $[-\infty,+\infty]$, where $Q_0(x)=Q_1(x)=0$ and, for
$n\ge2$, $Q_n(x)=\Lambda_n(x)/\ln n$ with

$$
\Lambda_n(x)=\sum_{k=0}^{n-1}\left|\prod_{\substack{0\le i<n\\ i\ne k}}\frac{x-y_i}{y_k-y_i}\right| .
$$

`target_iff_unfolded` proves that the target's type is equivalent to this
statement, written with $\inf_N\sup_{n\ge N}$ and the product formula, and with
the a.e. clause as "the set of $x\in(-1,1)$ where the inequality fails has
Lebesgue measure zero". The values $Q_0=Q_1=0$ come from `lebesgue` being `0`
on the empty row and `1` on a one-node row, and from `Real.log 0 = Real.log 1 = 0`
with division by zero giving `0` (`lebesgue_row_zero`, `lebesgue_row_one`,
`quotient_rows_zero_one`). For $n\ge2$, $\ln n>0$ (`log_pos_of_two_le`), so
$Q_n$ is the ordinary quotient. The limsup depends only on the tail $n\ge2$
(`limsup_tail`). So the junk values never affect the conclusion.

### The Statement's second question

The Statement takes an infinite sequence $x_1,x_2,\ldots\in[-1,1]$, defines
$l_k$ for $x_1,\ldots,x_n$ by the displayed product formula with
$l_k(x_k)=1$ and $l_k(x_i)=0$ for $i\ne k$, and sets
$L_n(x)=\sum_{1\le k\le n}|l_k(x)|$. It asks whether
$\limsup_{n\to\infty}L_n(x)/\log n\ge\frac2\pi$ for almost all $x\in(-1,1)$.
The sequence is introduced by "Let", so the question is asked of an arbitrary
sequence, and its affirmative answer reads: for every such sequence, for almost
every $x\in(-1,1)$, the inequality holds. The formula for $l_k$ and the stated
values $l_k(x_k)=1$, $l_k(x_i)=0$ need $x_1,\ldots,x_n$ distinct; with a
repeated term, $L_n$ is undefined for every $n$ past the repetition. So the
question concerns sequences of distinct terms. The logarithm is the natural
one: $\frac2\pi\ln n$ is the classical size of Lebesgue constants, and the
constant $\frac2\pi$ makes sense only with it.

With $y_{k}=x_{k+1}$ (the Lean index starts at zero), the Lean row $n$ is
$\{x_1,\ldots,x_n\}$ and $\Lambda_n=L_n$ for every $n\ge1$. The target is the
affirmative answer to the second question, word for word, with the implicit
distinctness made explicit.

### The claim's part (ii), read for one sequence

Part (ii) says: for every triangular array $x_{1,n}<\cdots<x_{n,n}$ of distinct
nodes in $[-1,1]$, with Lebesgue function $\lambda_n$, for Lebesgue almost every
$x\in(-1,1)$, $\limsup_n\lambda_n(x)/\log n\ge\frac2\pi$. For one sequence of
distinct terms, take row $n$ to be $x_1,\ldots,x_n$ sorted increasingly. This is
an array in the claim's sense, and its $\lambda_n$ equals $L_n$, because the
Lebesgue function does not depend on the order of the nodes. `sorted_row` proves
that every injective row has a strictly increasing reordering with the same
`lebesgue` (through `lebesgue_perm`). So part (ii), applied to that array, gives
exactly the target's conclusion for that sequence.

### Clause-by-clause comparison

| Element | Statement, second question | Claim, part (ii) for one sequence | Lean target | Agreement |
| --- | --- | --- | --- | --- |
| Object | $L_n=\sum_{k\le n}\lvert l_k\rvert$ for $x_1,\ldots,x_n$ | $\lambda_n$ of the sorted prefix rows | `lebesgue (fun i : Fin n => nodes i.val)` | Same (`lebesgue_eq_formula`, `sorted_row`) |
| Nodes | infinite sequence in $[-1,1]$, distinct as the definition needs | distinct nodes in $[-1,1]$ | `nodes : ℕ → ℝ`, `Function.Injective`, `∀ i, nodes i ∈ Set.Icc (-1) 1` | Same |
| Row $n$ | first $n$ terms | $n$ nodes | `nodes 0, …, nodes (n - 1)` | Same, index shifted by one |
| Normalization | $\log n$ | $\log n$ | `Real.log (n : ℝ)`, natural; junk only at $n\le1$ | Same on the tail; limsup tail-invariant |
| Limit | $\limsup_{n\to\infty}$, extended real | same | `Filter.limsup … atTop` in `EReal` | Same (`limsup_eq_inf_sup`, `limsup_natCast`) |
| Constant | $\frac2\pi$ | $\frac2\pi$ | `((2 / Real.pi : ℝ) : EReal)` | Same |
| Inequality | $\ge$, weak | $\ge$, weak | `2/π ≤ limsup` | Same |
| Points | almost all $x\in(-1,1)$ | Lebesgue almost every $x\in(-1,1)$ | `∀ᵐ x ∂volume.restrict (Set.Ioo (-1) 1)` | Same (`ae_restrict_Ioo_iff`, `volume_is_lebesgue`) |
| Quantifier order | sequence first, then a.e. $x$ | array first, then a.e. $x$ | `∀ nodes, …, ∀ᵐ x` | Same; the swapped order is false (`swapped_order_fails`) |
| Exceptional set | null, depends on the sequence | null, depends on the array | null, depends on `nodes`, contains every node in $(-1,1)$ (`limsup_at_node`) | Same |
| Polarity | yes or no question | answers yes | asserts the yes answer | Same |

## Findings by row and by sentence

**Row 1: part (ii) read for the rows $x_1,\ldots,x_n$ of one sequence; target
`Erdos1132.nested_sharp_limsup`.** Faithful. The target states the second
question as the Statement poses it, for the prefixes of one sequence, and it is
the claim's part (ii) for such rows. The only hypothesis beyond the Statement's
words is injectivity, which the Statement's own definition of $l_k$ requires and
the claim's "distinct nodes" states. Without it the Lean statement would be
false for a junk reason (a constant sequence makes every `Lagrange.basis` of a
row with two or more nodes the zero polynomial, so `lebesgue` is `0` from row 2
on and the limsup is `0`), so including it is right.

**Row 2: part (ii) for triangular arrays whose rows are not nested.** No Lean
statement carries it. Outside this review.

**Row 3: part (i), the dense set with a point-dependent constant, and the
companion note.** No Lean statement carries them. Outside this review.

**Row 4: the Covers paragraph's first sentence, against the Statement's second
question.** Faithful, with nothing left over. The second question ranges over
all sequences in $[-1,1]$ for which $L_n$ is defined, that is, all sequences of
distinct terms, and over almost all $x\in(-1,1)$ with Lebesgue measure. The
target covers every injective sequence in $[-1,1]$ and asserts the inequality
off a Lebesgue-null subset of $(-1,1)$ that may depend on the sequence. No case
of the question is excluded and no stronger or weaker form is substituted.

**Covers, sentence 1.** "The second question: $\limsup_n L_n(x)/\log n\ge2/\pi$
for almost every $x\in(-1,1)$." Accurate of the target. The sentence names the
question by its display and inherits the question's quantifier over sequences;
the target asserts the affirmative answer for every admissible sequence.

**Covers, sentence 2, first clause.** "It does not cover the first question as
the problem page's Formulation reads it, with one absolute constant". Accurate
as far as the target goes, and it does not say less than it should: the target
does not entail the first question in either reading. Witness of the
non-entailment: a sequence with $L_n(x)=\frac2\pi\ln n-\sqrt{\ln n}$ for all
large $n$ and all $x$ off a null set would satisfy the target's conclusion
(the ratio tends to $\frac2\pi$) while violating
$L_n(x)>\frac2\pi\log n-c$ for every constant $c$, even a point-dependent one,
for all large $n$. This shows only that the implication fails as a matter of
logic; it does not claim such a sequence exists.

**Covers, sentence 2, second clause.** "Theorem 1(i) gives only the variant
whose constant depends on the point and the sequence." This is about part (i),
which no Lean statement carries. Outside this review. It agrees with the Claim
paragraph's own account of part (i), whose constant $C(x)$ depends on $x$ and
the array.

**Claim paragraph, sentences that bear on part (ii).**

- "Let $x_{1,n}<\cdots<x_{n,n}$ be any triangular array of distinct nodes in
  $[-1,1]$, with rows that need not be nested, and let
  $\lambda_n(x)=\sum_k\lvert\ell_{k,n}(x)\rvert$ be its Lebesgue function."
  Accurate setting.
- "The $L_n$ of Problem 1132 is the Lebesgue function of the nested rows
  $x_1,\ldots,x_n$ of one infinite sequence, a special case of such an array."
  Accurate. It uses two implicit steps, both checked: the terms are distinct
  (forced by the Statement's definition), and each prefix row, once sorted, is a
  row of an array with the same Lebesgue function (`sorted_row`).
- Part (ii) as displayed. Matches the target for one sequence, clause by clause
  (table above).
- "Both parts apply to the Statement's setting, since a sequence is a special
  array." Accurate for part (ii), with the same two implicit steps.
- "Part (ii) is the second question of the problem as asked." Loosely worded
  but not false in context. Part (ii) is a theorem about all triangular arrays,
  strictly more general than the question; it is its specialization to one
  sequence that answers the second question, in the affirmative, as asked. The
  target supports that reading exactly. Exact replacement, offered for the
  grader's ruling: "Part (ii), read for the rows of one sequence, answers the
  second question of the problem as asked, in the affirmative."
- "In the reading the problem page's Formulation records, it would settle the
  second question only, so this page records it as partial." Consistent with
  the target, which settles the second question and says nothing about the
  first.

## Checklist

### Erdos audit checklist

- **Quantifiers and scope.** Pass. The target keeps "almost every" with Lebesgue
  measure on $(-1,1)$; it is not upgraded to "every" and not weakened to "some"
  or "a set of positive measure". "Every" is false for every admissible sequence:
  an injective sequence in $[-1,1]$ has at most two terms at $\pm1$, so some node
  lies in $(-1,1)$, and at a node the limsup is `0` (`limsup_at_node`;
  `every_point_version_fails` for a sample sequence). The order is "every
  sequence, then almost every $x$"; the swapped order is false, since every
  $x\in(-1,1)$ is the first node of some admissible sequence
  (`swapped_order_fails`). The statement uses limit superior, as the question
  does, not limit inferior or "eventually". Boundary cases: rows $0$ and $1$ are
  junk and inert (tail invariance); the endpoints $\pm1$ are excluded from the
  points, as in the Statement, and are null anyway.
- **Circularity.** Pass for the statement. The target's hypotheses are only
  injectivity and the bounds; neither assumes the conclusion or an equivalent.
  The corpus file's proof is a deliberate `sorry`. The development's proof
  applies a vendored theorem; it was not audited (out of scope; the mechanical
  record covers it).
- **Model and convention changes.** Pass. The target speaks of the actual
  Lagrange basis polynomials of the actual prefix rows, not of a relaxed or
  limiting model. The one transfer between objects, from the claim's sorted
  arrays to the nested prefix rows, is proved (`sorted_row`, `lebesgue_perm`).
  Each Lean convention was compared by entailment: division by zero, logarithm at
  `0` and `1`, empty sum and empty product, index from `0`, the `ℕ → ℝ → EReal`
  coercions, the `EReal` limsup, the closed and open intervals, the measure and
  its restriction, and the `atTop` and a.e. filters.
- **Finite and statistical overreach.** Pass. No finite case or sample stands
  for a universal claim. The one computed value (`lebesgue_example`) only
  illustrates the general identity `lebesgue_eq_formula`, which is proved for all
  rows. No statistics are used.
- **Uniformity.** Pass. The constant $\frac2\pi$ is absolute. The exceptional
  null set depends on the sequence, as in the Statement and the claim; the target
  claims no uniformity over sequences. There is no error term, rate or exchange
  of limits in the statement.
- **Extremal conclusions.** Pass. The target asserts a lower bound on a limit
  superior and nothing about optimality. The word "sharp" in the declaration
  name and in the write-up's title is not part of any statement here, and
  neither part (ii) nor the Covers paragraph claims that $\frac2\pi$ cannot be
  improved. The comparison is made in the claim's own units: the ratio
  $L_n/\ln n$ against $\frac2\pi$, with the natural logarithm, in the extended
  reals, where the limsup exists for every sequence.
- **Consequences and composition.** Pass, with one wording note. Each asserting
  sentence of the Covers paragraph and each Claim sentence that bears on part
  (ii) was checked separately (above). The composition "part (ii) for arrays,
  hence the second question" is supplied at full strength by `sorted_row`. The
  sentence "Part (ii) is the second question of the problem as asked" is loose;
  a replacement is given.
- **Computation.** Pass. All computation is Lean proof, checked exactly by the
  kernel; there is no floating point and no enclosure. Each check has a failing
  input (see the named pattern on harness legs). A failed check makes `lake env
  lean` exit nonzero, as the mutant shows (exit 1).
- **Reproduction.** Pass for this review's own checks, which were rerun from
  their final location with the commands given. The subject's only
  reproducibility sentence is the corpus file's statement that Comparator and
  the kernel replay check the development's theorem against that file; that run
  is the separate mechanical record, which this review did not read or rerun.
  The statement-agreement half of it was checked independently (support items 2
  and 3).
- **Source and verdict fidelity.** Pass within reach. The Claim and Covers
  paragraphs are the claim, so they were not checked against the write-up, which
  is excluded. The module documentation of the corpus file was checked: its
  descriptions of rows, of the junk rows, of the tail, of the `EReal` limsup and
  of the measure are correct (`quotient_rows_zero_one`, `log_pos_of_two_le`,
  `limsup_tail`, `limsup_natCast`, `ae_restrict_Ioo_iff`). Its sentence that
  the definition of `lebesgue` is the one in `Erdos1132/Statement.lean` is
  correct; the same sentence's mention of the tree's `Challenge.lean`, and its
  remark that `Challenge.lean` states only the first-question theorem, could not
  be checked because that file is excluded. Neither is load-bearing: the target's
  meaning is fixed by the corpus file's own definition, and the agreement with
  the development's theorem was checked directly.

### Shared canonical failure modes

- **"Almost all" quietly upgraded to "all".** Not present. See "Quantifiers and
  scope": the target keeps a.e., and the "all" version is false.
- **Induction that presupposes termination.** Not applicable: the statement
  contains no induction, and proofs are not reviewed.
- **Probabilistic or averaging heuristics presented as proofs.** Not present.
  The target is a pointwise almost-everywhere statement, not an average or
  integral bound, and no heuristic is offered as proof.
- **Circular use of a statement equivalent to the claim.** Not present in the
  statement (see "Circularity").
- **Exceptional sets dropped from density arguments.** Not present. The
  exceptional null set is kept by the a.e. filter, and it is genuinely nonempty
  (it contains the nodes in $(-1,1)$).
- **Finite verification cited as more than base-case coverage.** Not present.
  The finite example illustrates a general proved identity.
- **Convergence of a relaxed or averaged system standing in for the actual
  objects.** Not present. The target is about the actual polynomials of the
  actual rows.

### Named patterns

- **Model-class transport instead of entailment.** Not applicable in its
  literal sense: no axiom system or certificate class is classified. The
  entailment discipline it asks for was applied: agreement between the corpus
  statement, the development's theorem and the textbook statement was shown by
  proof and term identity, not by similar notation.
- **Uniformity over an infinite family asserted from finitely many instances.**
  Not present. The target quantifies over all sequences, proved for none here
  and asserted by no finite check. Constants: $\frac2\pi$ does not depend on the
  sequence; the null set does, as stated.
- **Extremal claims are audited in the claim's own units.** Applied; pass (see
  "Extremal conclusions").
- **Consequence sentences are claim surfaces.** Applied; pass, with the wording
  note on "Part (ii) is the second question of the problem as asked".
- **Carry hypotheses actually used by a quantified argument.** Pass. The
  hypotheses the claim uses for part (ii), distinct nodes in $[-1,1]$, are both
  in the target. The claim's increasing order of each row is not needed for one
  sequence, because reordering does not change the Lebesgue function.
- **A composition inherits its unproved premises.** Pass for the statement. The
  step from part (ii) to the target is proved here. The truth of the target
  rests on the development's proof, which is outside this review and recorded
  under "Premises".
- **Reproducibility notes are claims.** Applied. This report's commands were
  rerun verbatim from the files' final location, with the outputs quoted. The
  corpus file's replay sentence is the separate record's (see "Reproduction").
- **Verifier quotations are claims.** Not applicable to the reviewer: the
  subject quotes no verifier ruling of this corpus, and the check belongs to the
  grader.
- **Verdict words spelled in full.** Applied: the verdict is written
  refutation-failed, in full, everywhere it appears.
- **Certified-bracket functions fail loudly.** Not applicable: no numerical
  routine, bracket or iteration cap is used.
- **A harness leg with no failing input is decoration.** Each leg has a named
  failing input. The source-elaboration comparison fails if any constant,
  instance, interval or coercion differs between the two statements.
  `CopyAgreement.lean` fails on the mutant of `CopyAgreementMutant.lean`
  (`Set.Icc` for `Set.Ioo`), and would fail if the development's `lebesgue`
  differed (`rfl`). `lebesgue_example` fails for a definition without absolute
  values (value `1`, not `5`). `not_le_limsup_zero` fails if the conclusion were
  automatic. `every_point_version_fails` and `swapped_order_fails` fail if the
  a.e. quantifier or the quantifier order were vacuous.
- **A gate that reads caches instead of re-running is defective.** Addressed.
  The two statements were compared after elaborating both sources from their
  text (`--stdin`), not from compiled modules, and the three read files were
  each elaborated from source. Compiled Mathlib modules and the compiled
  `Erdos1132.Statement` and vendored modules were used as the built tree gives
  them; the build itself is the separate record's.

The two neighbouring disciplines: no statistical inference is made, so
correlated samples do not arise; and each check's coverage is stated where it is
described.

## Weakest steps

1. **That `Erdos1132.lebesgue` on the Lean row is the Statement's $L_n$.**
   `Lagrange.basis Finset.univ v k` is the product over $i\ne k$ of
   `C (v k - v i)⁻¹ * (X - C (v i))`. Evaluating at $t$ and using
   $\prod a_i^{-1}=(\prod a_i)^{-1}$ gives
   $\prod_{i\ne k}(t-v_i)\big/\prod_{i\ne k}(v_k-v_i)$, which is the Statement's
   $l_k(t)$ when the denominators are nonzero, as they are for distinct nodes.
   Summing absolute values gives $L_n$. The Lean row $n$ is `nodes 0, …,
   nodes (n - 1)`, which is $x_1,\ldots,x_n$ after the shift $x_{k+1}=y_k$, so the
   same $n$ appears in the row and in $\log n$. Proved in `lebesgue_eq_formula` and
   `denominator_ne_zero`; checked on a value in `lebesgue_example`. This step
   composes with the next: the quotient is formed from this $L_n$.
2. **That the normalization and the limsup are the intended ones.** The quotient
   is a real number for each $n$. For $n\ge2$ it is $L_n(x)/\ln n$ with
   $\ln n>0$; for $n\le1$ it is `0`, an artifact of $\log 0=\log 1=0$ and $a/0=0$.
   The limsup is taken in $[-\infty,+\infty]$, equals $\inf_N\sup_{n\ge N}$, does
   not depend on finitely many terms, and is $+\infty$ for an unbounded sequence.
   So the Lean limsup equals the Statement's $\limsup_{n\to\infty}L_n(x)/\log n$
   at every $x$. Had the limsup been taken in `ℝ`, Mathlib's value for an
   unbounded sequence would be a junk `sInf ∅`, and the statement would be wrong
   at such $x$; the corpus file avoids this. `target_iff_unfolded` composes steps
   1 and 2 with the measure clause into one textbook statement.
3. **That the measure clause and the specialization from part (ii) are right.**
   `∀ᵐ x ∂volume.restrict (Ioo (-1) 1), P x` holds iff the set of
   $x\in(-1,1)$ where $P$ fails has Lebesgue outer measure zero. Lebesgue outer
   measure zero is exactly Lebesgue-null, whether one has the Borel or the
   completed Lebesgue measure in mind; the arcsine (Chebyshev) measure on
   $(-1,1)$ has the same null sets, so no other natural reading of "almost all"
   changes the meaning. For part (ii), a sequence's prefix rows, sorted, form a
   triangular array of distinct nodes in $[-1,1]$ whose $\lambda_n$ equals $L_n$
   (`sorted_row`); part (ii) for that array is then the target for that sequence.
   This is the step that makes the target "the claim's part (ii) for the rows of
   one sequence".

## Strongest attack

The strongest attack tried to show that the target is weaker than the second
question as the corpus poses it, so that the Covers paragraph's first sentence
would claim too much. It had two arms.

The first arm read the second question in the generality of arbitrary
triangular arrays. The Formulation says that "both sources pose the question for
an arbitrary triangular array, of which the Statement's single sequence is a
special case". If that applied to the second question, the target, which covers
nested rows only, would leave non-nested arrays uncovered, and the Covers
sentence "The second question: …" would overstate. The attack fails on the
text. That sentence of the Formulation sits inside its reading of the first
question ("This page reads the first question so: …", followed by the companion
note's answer for non-nested arrays, which concerns the additive constant). The
Statement poses the second question for one infinite sequence, and the
Formulation records no other reading of it. Claims are scoped against the
Statement the problem page shows. The array form of part (ii) is more than the
second question asks; it has no target, and the Covers paragraph does not claim
it.

The second arm attacked the hypotheses and conventions: that injectivity narrows
the question, that the junk rows or the `EReal` limsup change the value, that the
measure or the interval differs, or that the quantifiers could be ordered so as
to make the target weaker. Each part failed with a proof. Injectivity is forced
by the Statement's own definition, and without it the Lean statement is false
for junk reasons, so it is not a narrowing. The junk rows are inert
(`quotient_rows_zero_one`, `limsup_tail`). The `EReal` limsup is the true one
(`limsup_eq_inf_sup`, `limsup_natCast`). The measure is Lebesgue measure on the
open interval (`volume_is_lebesgue`, `ae_restrict_Ioo_iff`). The only
meaningful quantifier order is the target's, since the swapped order is false
(`swapped_order_fails`) and "every $x$" is false (`limsup_at_node`). Finally,
the target is not empty of content: its hypotheses can be met
(`hypotheses_satisfiable`), and its conclusion fails at the nodes, so it is a
genuine almost-everywhere assertion.

A last check attacked the link between the corpus file and the development:
that `Erdos1132/SecondQuestion.lean` might prove a different statement, through
a different `lebesgue` or a name captured by `open Anonymous1132`. The two
statements elaborate to identical terms from source, the development's theorem
proves the verbatim copy with no other step, and the copied definition is the
development's by `rfl`. The attack failed.

## Premises

**Consumed corpus claims.** None. The subject names no L-numbered claim, and
none is consumed by part (ii) or by the target. The library card the Claim
paragraph links concerns the proof of part (i) and is not consumed here. No
dependency standing applies, and the claim ledger was not read. This is not a
batch, so there is no acceptance order.

**External source and reading depth.** The development
`plasma-ai/erdos-1132` at commit `62bb47d2a37462e6416a67465f900bfda8cbbb60`,
Lean and Mathlib `v4.35.0`:

- `Erdos1132/SecondQuestionChallenge.lean`: `Erdos1132.lebesgue` (definition
  read), `Erdos1132.nested_sharp_limsup` (statement read; its proof is a
  deliberate `sorry`).
- `Erdos1132/SecondQuestion.lean`: `Erdos1132.nested_sharp_limsup` (statement
  read and compared; proof unread beyond its single visible line, not audited).
- `Erdos1132/Statement.lean`: `Erdos1132.lebesgue` (definition read).

The truth of the target rests on the development's proof, which this review
takes as the separate mechanical record's subject and does not assess.

**Mathlib declarations relied on**, with files relative to the package folder
`.lake/packages/mathlib/`:

- `Mathlib/LinearAlgebra/Lagrange.lean`: `Lagrange.basisDivisor`,
  `Lagrange.basis` (definitions read); `Lagrange.eval_basis_self`,
  `Lagrange.eval_basis_of_ne` (statements read).
- `Mathlib/Analysis/SpecialFunctions/Log/Basic.lean`: `Real.log` (definition
  and documentation read); `Real.log_zero`, `Real.log_one`, `Real.log_pos`,
  `Real.tendsto_log_atTop` (statements read or located).
- `Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean`: `Real.pi`
  (definition and documentation read); `Real.cos_pi_div_two`, `Real.two_le_pi`,
  `Real.pi_le_four` (statements located).
- `Mathlib/Algebra/GroupWithZero/Basic.lean`: `div_zero` (statement read).
- `Mathlib/Data/EReal/Basic.lean`: `EReal`, `Real.toEReal` and the coercion
  instance (definitions read).
- `Mathlib/Order/LiminfLimsup.lean`: `Filter.limsSup`, `Filter.limsup`
  (definitions read); `Filter.limsup_eq_iInf_iSup_of_nat`, `Filter.limsup_eq_iInf_iSup`
  and `Filter.liminf_nat_add` with its dual `Filter.limsup_nat_add`
  (statements read).
- `Mathlib/MeasureTheory/OuterMeasure/AE.lean`: `MeasureTheory.ae` and the
  `∀ᵐ` notation (definitions read); `MeasureTheory.ae_iff` (statement read).
- `Mathlib/MeasureTheory/Measure/Restrict.lean`: `Measure.restrict` (located);
  `Measure.restrict_apply'` and `ae_restrict_iff'` (statements read).
- `Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean`:
  `Real.volume_eq_stieltjes_id` (statement and proof outline read),
  `Real.volume_val`, `Real.volume_Ioo`, `Real.volume_Icc` (statements read).
- `Mathlib/MeasureTheory/Measure/Haar/OfBasis.lean`:
  `measureSpaceOfInnerProductSpace` and `Real.measureSpace` (instance
  definitions read).
- `Mathlib/Algebra/Polynomial/Eval/Defs.lean`: `Polynomial.eval_prod` (located).

Other Mathlib lemmas the support proofs use (Finset product and sum lemmas,
`Tuple.sort` and `Tuple.monotone_sort` in `Mathlib/Data/Fin/Tuple/Sort.lean`,
`EReal.tendsto_nhds_top_iff_real`, `continuous_coe_real_ereal`,
`Filter.Tendsto.limsup_eq`, `Real.log_exp` and similar) were not read; the
support proofs rest on them only through Lean's kernel check, and the meaning of
the target does not depend on them.

**Explicit assumptions**, from the assignment and not under review:

1. The supplied Lean files of the development are the files of
   `plasma-ai/erdos-1132` at the named commit.
2. The copy of `SecondQuestionChallenge.lean` in the built tree is the corpus
   file of the subject. (The two were byte-identical during the examination.)

This review also relies on Lean's elaborator, pretty-printer and kernel at the
pinned toolchain for its support checks, and on the compiled Mathlib, vendored
and `Erdos1132.Statement` modules of the built tree as given.

## Verdict and limitations

**Verdict: refutation-failed.** The Lean target `Erdos1132.nested_sharp_limsup`,
as the corpus statement file writes it and as `Erdos1132/SecondQuestion.lean`
proves it (the two are the same term), states the Statement's second question
as the Statement poses it: for every sequence of distinct nodes in $[-1,1]$,
for Lebesgue almost every $x\in(-1,1)$,
$\limsup_n L_n(x)/\log n\ge\frac2\pi$. It is the claim's part (ii) for the rows
of one sequence. The Covers paragraph's first sentence is accurate of the
target, with nothing left over, and its second sentence is accurate as far as
the target goes. One Claim sentence bearing on part (ii) is loosely worded:

- Exact sentence: "Part (ii) is the second question of the problem as asked."
- Exact replacement: "Part (ii), read for the rows of one sequence, answers the
  second question of the problem as asked, in the affirmative."

The grader rules on whether the page takes it.

Limitations:

- This is a statement-fidelity review. It does not assess the target's proof,
  the build or the kernel replay; the corpus file's theorem is a deliberate
  `sorry`, and the development's proof applies a vendored theorem that was not
  read.
- It does not cover part (ii) for non-nested arrays, part (i), the dense-set
  result, the companion note or the first question; no Lean statement carries
  them.
- It does not check the Claim paragraph's account of the write-up against the
  write-up, which was excluded; the paragraphs were taken as the claim.
- It could not check the corpus file's remarks about the tree's `Challenge.lean`,
  which was excluded; they do not bear on the target's meaning.
- It relies on the explicit assumptions under "Premises" and on Lean's tools at
  the pinned toolchain.

**Assignment defects.** None found. The subject consumes no corpus claim, as the
assignment says. One observation for the grader, not counted as a defect:
`docs/verification.md`, "A separate Lean formalization", item 5, describes the
statement review as reading `Challenge.lean` against the card's result pages.
Here the target lives in a corpus-held statement file and is compared with the
problem's Statement and the claim's paragraphs, with the result pages excluded,
as the assignment discloses. The question the assignment asks, whether the
target is the Statement's second question and the claim's part (ii), is the
review that "Review and acceptance" asks for a partial claim, and it was fully
answerable from the permitted material.

**Exposures.** No excluded mathematical material. Minor reads outside the
permitted list, listed under "Exclusions and exposure": the tree's folder
listings, its one-line `lean-toolchain` file, and the whole-page `git show`
output of two rule pages saved to scratch, of which only the headings and the
named sections were read.
