---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/grade_addendum_elaboration
title: "Grade addendum: the elaboration check (Problem 1162 targets)"
desc: |
  The grader of record's ruling of 2026-12-05 on the output of the one check
  its grade said only compiling could settle: the elaborated terms of the
  count benchmark and of one target, printed in the built tree. Every
  criterion the grade set is confirmed, and the grade stands.
created: 2026-12-05T07:53:40Z
updated: 2026-12-05T07:53:40Z
---

# Grade addendum: the elaboration check (Problem 1162 targets)

***

**Date.** 2026-12-05 UTC. Written by the grader of record, in the same context
as the grade in `verify/statement_fidelity/grade.md`, which is unchanged.

**What this rules on.** The grade's section "The one point only compiling could
settle" said which elaborated forms a compile would show and what each outcome
would mean. That check has now been run on the built tree. I rule on its
output, read in full: `util/ElabCheck.lean` (the file compiled) and
`verify/elaboration_check_output.txt` (183 lines; exit 0). Line numbers below
are those of the output file. I read nothing else beyond what the task allowed.
The third item of my list, `example : Erdos1162.subgroupCountBenchmark 3 = 8`,
was not in the compiled file. I was told that it is line 131 of the tree's own
`scripts/StatementCheck.lean` and that this file compiled without error in the
replay; I did not see that run, and I take it on that report.

## The criteria, one by one

1. **Natural division only for `n / 2` and `n % 2`.** Confirmed. Lines 4 to 7:
   `R` is `@HDiv.hDiv Nat Nat Nat ... n 2` and `ε` is `@HMod.hMod Nat Nat Nat
   ... n 2`. No other quotient in `subgroupCountBenchmark` is natural.

2. **Numerals `1/6`, `1/2`, `1/384` are real.** Confirmed. Lines 76 to 80
   (`@HDiv.hDiv Real Real Real ... (1 : Real) (6 : Real)`), lines 104 to 108
   (`1 / 2`) and lines 143 to 147 (`1 / 384`) have all three types `Real` and
   real numerals, `OfNat.ofNat Real`. No truncation.

3. **Numerals `3/8` and the quotient by `n` in the concentration target.**
   Confirmed. Lines 177 to 179: `@HDiv.hDiv Real Real Real ... (3 : Real)
   (8 : Real)`. Lines 172 to 176: `@HDiv.hDiv Real Real Real` of
   `Real.logb 2 (Nat.card ↥H)` by `@Nat.cast Real _ n`. The base of the
   logarithm is the real numeral `2` (lines 173 to 174). The inequality is
   `LT.lt` on `Real` (line 169), strict as the claim says, against `ε` (line
   180). Neither quotient truncates.

4. **Arguments of `PowerSeries.subst`.** Confirmed. Lines 83 to 84:
   `@PowerSeries.subst Real Real.commRing Unit Real Real.commRing
   (@Algebra.id Real ...)`, so the source ring is `Real`, the variable index
   type is `Unit`, the target ring is `Real`, and the algebra structure is the
   identity one. That is the "τ := Unit, S := ℝ" I wrote. The substituted
   series (lines 85 to 153) is the sum `C (1/2) * X + C (1/6) * X ^ 2 +
   C (1/384) * X ^ 4` in `PowerSeries Real`, with exponents the natural
   numerals `2` and `4` (lines 131 and 153). It is typed `MvPowerSeries Unit
   Real` (line 85), the same type as `PowerSeries Real`. The product at line 52
   (`HMul (PowerSeries Real) (MvPowerSeries Unit Real) (PowerSeries Real)`)
   confirms that Lean unified the two without a conversion. `coeff` is taken
   at `R` (line 51), and `(1 + C (1/6) * X)` is raised to the natural number
   `ε` (lines 54 to 82).

5. **`PowerSeries.exp`.** Confirmed for the application and the algebra
   structure; not decided by this output for the division inside it. Lines 154
   to 155: `@PowerSeries.exp Real Real.instRing (@DivisionRing.toRatAlgebra Real
   Real.instDivisionRing _)`. So `exp` is applied at the ring `Real`, with the
   ring structure `Real.instRing`, and the `ℚ`-algebra structure on `Real` is
   the standard one, `DivisionRing.toRatAlgebra`. The coefficient of `exp` in
   degree `k` is `algebraMap ℚ ℝ (1 / k !)`. That means `1/k!` is computed
   in `ℚ`, which is what I meant by "rational division in `exp`". The output
   shows the constant `PowerSeries.exp` applied, and does not unfold its
   definition, so the division inside is not displayed. I settled that point by
   reading `RingTheory/PowerSeries/Exp.lean` in the pinned Mathlib source,
   where the coefficient is `algebraMap ℚ A (1 / n !)` with the expected type
   `ℚ`. The output removes the remaining doubt that `exp` could be applied at
   another ring or through another algebra structure; the ring homomorphism
   from `ℚ` to `ℝ` is in any case unique.

6. **Coercion of `n.factorial` and of the cardinalities.** Confirmed. Line 9:
   `@Nat.cast Real _ n.factorial`, the factorial taken in the naturals and
   then cast. Lines 10 to 11: `@Nat.cast Real _ (Nat.card (Submodule ...))`,
   with the submodules over `ZMod 2` of `Fin R → ZMod 2`, and the module
   structure `Pi.Function.module` (lines 12 to 35), `2` a natural numeral in
   `ZMod 2`. Lines 166 to 167: the cardinality of the subtype of subgroups of
   `Equiv.Perm (Fin n)` (with `Equiv.Perm.permGroup`, line 168) is cast to
   `Real` once, outside `Nat.card`. Line 175: `Nat.card ↥H` is cast to `Real`
   before `Real.logb`. The product at lines 8 to 9 is a real product of real
   leaves.

7. **The quantifier shape of the concentration target.** Confirmed as a
   by-product. Lines 156 to 158 and 159, 181: for all real `ε` and `δ`,
   `0 < ε` and `0 < δ` imply `Filter.Eventually` along `Filter.atTop` on
   `Nat`; the bound is `(1 - δ) * subgroupCountBenchmark n ≤` the cast
   cardinality (lines 162 to 167).

8. **`subgroupCountBenchmark 3 = 8`.** Confirmed on the report that the
   tree's own example compiles. That outcome rules out the dummy value `0` of
   `subst` and agrees with my hand and script values (`M_3 = 8`).

## What the output shows beyond the criteria

Nothing surprises me and nothing bears on a row of the grade. One presentational
feature: `R` and `ε` print as `have R := ...` rather than `let` (lines 4 and
6). The value is still supplied by the binder application, so `Fin R`, `coeff R`
and the exponent `ε` mean `n / 2` and `n % 2`, as before. This does not change
the meaning of any target.

## Ruling

The elaboration check confirms every criterion I set, and the one item it does
not display (the division inside `PowerSeries.exp`) rests on the source reading
the grade already gave. The residual check named in the grade is discharged. The
grade stands without change: **pass**, the verdict **refutation-failed**, the
scope **full** under the stated readings, and the three Covers replacements as
given. The limit the grade stated for the compile-only point no longer applies.
Every other limit in the grade, and the correlated-error limit in the first
addendum, stands as written. This addendum covers what the Lean statements
state, as the grade does; it asserts nothing about proofs and no numerical tier.
