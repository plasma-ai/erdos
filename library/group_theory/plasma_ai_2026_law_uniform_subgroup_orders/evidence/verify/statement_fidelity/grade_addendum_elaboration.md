---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade_addendum_elaboration
title: "Grade addendum: the compile-only points (Problem 1163 targets)"
desc: |
  The grader of record's ruling of 2026-12-05 on the points its grade said
  only compiling would settle: the elaborated definitions of the challenge
  file, printed in the built tree, and the cross-module comparison that the
  replay makes. Each point is confirmed, with one correction to the
  grade's account of a mechanism, and the grade stands.
created: 2026-12-05T13:01:48Z
updated: 2026-12-05T13:01:48Z
---

# Grade addendum: the compile-only points (Problem 1163 targets)

***

Date: 2026-12-05 UTC. Written by the grader of record, in the same context as
the grade in `verify/statement_fidelity/grade.md`, which this addendum does not
change. Paths below are relative to the card's `evidence/` folder.

## What this rules on

My grade, in "What only compiling would settle", named two points. Point 1:
whether the elaborated types of the seven targets in `Challenge.lean` and in the
development are the same terms. Point 2: whether `Challenge.lean` elaborates as
I read it (the coercions, the projection chain, the local instance). The
commissioner has now supplied the output of compiling `util/ElabCheck.lean` in
the built tree, `verify/elaboration_check_output.txt` (543 lines), and a
statement of the mechanical record. I read `util/ElabCheck.lean`, the whole
output, and the three points C1 to C3 of `verify/statement_fidelity/grade_second.md`
only for what a compile was said to show. I did not read the logs of the
mechanical record, and I take the commissioner's statement of it as stated.

The file prints six definitions under `pp.all`, prints the model once more under
`pp.numericTypes`, and ends with the review's `rfl` example. The output holds
both prints (lines 1 to 524 and lines 525 to 543) and no error line.

## Point 2, one by one

**(a) The two coercions in `fraction` are `Nat.cast`: confirmed.** Lines 5 and 9
are `@Nat.cast Real Real.instNatCast` applied to the two `Nat.card` terms (the
subtype of subgroups satisfying `P` at lines 6 to 8, the type of all subgroups
at line 10). Line 4 shows that the quotient is `HDiv` on `Real`. The quotient is
a real quotient of two casts, as I read it from the elaborator source. The
other definitions agree with my reading too: `exponentCenter` casts the natural
quotient `n / 2` (lines 38 to 40) and has real numerals `3`, `4`, `24` and `8`
(lines 36 to 51); `goodOrder` is natural-number arithmetic with an `ite` on
`n % 2 = 0` (lines 13 to 29); `attainableOrders` is `Set.range` of `Nat.card`
of the carrier (lines 52 to 63); `logCount` is `Real.log` of the cast of
`Set.ncard` (line 65).

**(b) The leaf coercions and the projection chain of `orderModelProbability`:
confirmed.** The size `R` is `n / 2` in the naturals (lines 68 to 70). The box
is
`Finset.range (R + 1)` (71 to 74). The profile type is the nested product of
four naturals and a `Bool` (183 to 195). The filter's first conjunct is
`p.2 = true -> n % 2 = 1` (79 to 83). The equation (84 to 107) reads, by its
projections, `a + 2 (b + v) + s + 4 e = R`, with `a` the second component of
`p.1.1` (lines 88 to 90), `b` and `v` the two components of `p.1.1.1`
(lines 94 to 101), `s` the `Bool.toNat` of `p.2` (line 102) and `e` the second
component of `p.1` (lines 103 to 106). The weight multiplies `w 8` at `b`
(211 to 215), `w 24` at `v` (216 to 220), `w 2` at `a` (221 to 224) and
`w 384` at `e` (225 to 227), and `w d k` is `(1 / d)^k / k!` in the reals with
`d` and `k!` cast at the leaves (196 to 204). The exponent in the order
condition is `finrank + b + e`, with `b` the fourth iterated first projection
(510 to 513) and `e` the second component of `p.1` (514, 515), times `3^s`
(516 to 520). Both sums are `Finset.sum` into `Real` over `profiles` (266 and
522), and the proportion is a real quotient of two casts (270, 271, 521). The
`pp.numericTypes` print (525 to 543) agrees: it reads `n / (2 : N)`, the same
filter and the same weight expression with `(1 / 6 : R) ^ p.2.toNat`.

**(c) The types of the numerals `1` and `6` in the last factor (C1): confirmed
as reals.** At lines 228 to 234 the base of the power is an `HDiv` on `Real`
whose numerator is `@OfNat.ofNat Real 1 (One.toOfNat1 ...)` (line 231) and whose
denominator is `@OfNat.ofNat Real 6 (instOfNatAtLeastTwo ...)` (lines 232, 233);
the exponent is the natural `Bool.toNat` (line 234). The second print says the
same in one line, `(1 / 6 : R) ^ p.2.toNat` (line 535). So the factor is
`(1/6)^s` in the reals and not a natural-number quotient. The ruling on target
4 stands as written.

**(d) The arguments of `Submodule` and `Module.finrank` (C2): confirmed, with
one correction to my account.** The type `U` is `Submodule` over `ZMod 2` of
`Fin R -> ZMod 2` (lines 235 to 241). Its semiring is the one reached from
`ZMod.instField 2 Nat.fact_prime_two`, its addition is `Pi.addCommMonoid` over
`Semiring.toAddCommMonoid` of that semiring (242 to 248), and its module is
`Pi.Function.module` over `Semiring.toModule` (249 to 264). So the local
instance does not appear in `U`. It appears in `Module.finrank`. There the ring
is the same field semiring (349 to 356), the addition on the subspace is
`Submodule.addCommMonoid` (357 to 412), and the module is
`AddSubgroupClass.instZModModule` (413 to 509), whose addition on the ambient
space is `Pi.addCommGroup` built from `Ring.toAddCommGroup` of the ring of
`ZMod.instField` (lines 416 to 426). That is the local `letI` value: it is the
ring's own addition, as I read it. My grade said that the local instance
enters the `Submodule` type and that the module on the subspace is the ring's
scalar module. The output shows that it enters only through the module on the
subspace used by `finrank`, which is the module that every additive group of
characteristic two carries over `ZMod 2`. This does not change the value. A
module structure over `ZMod 2` on a given additive group is unique, since
`0 . x = 0` and `1 . x = x` and every element of `ZMod 2` is `0` or `1`, so
`Module.rank`, and so `finrank`, is the dimension of the subspace over
`F_2` whichever instance is used. The output does not compare the two module
structures; that equality is the argument just given, not a line of the output.

**(e) The `rfl` example: compiled, decided only in part.** The output holds no
error line, and the commissioner reports exit code 0. A failed `rfl` or an
elaboration error would print an error, so the example elaborated and the
equation `(letI ...; Submodule ...) = Submodule ...` was accepted by the
kernel's definitional check at default transparency. From a silent success I
can conclude that the type `Submodule (ZMod 2) (Fin R -> ZMod 2)` is the same
type with and without the local instance in scope. That agrees with (d), where
`U` contains no trace of the local instance. I cannot conclude anything about
the module on the subspace or about `Module.finrank`: the example does not
mention them, and it is a weak test, since the two sides may already be
syntactically equal. The silence also shows nothing the print does not. So the
point is decided by the print at (d), with the uniqueness argument, and the
`rfl` adds only that nothing in the type `U` depends on the instance.

## Point 1

Mechanical record, as the commissioner states it: Comparator accepted all seven
targets with only the three standard axioms permitted, and each target's
dependency closure replayed into an empty kernel environment with the target's
type equal to the type `Challenge.lean` writes and every definition the
statement reaches identical in `Challenge` and `Solution`. If that statement is
accurate it settles point 1: the proofs are proofs of the statements I judged,
and the reached definitions are the same terms. I take it on the
commissioner's word and have not seen the logs, so the point is settled
conditionally on that statement. It concerns what the proofs prove, not what the
targets say, and it was never a condition of my verdict on fidelity.

## Surprises and bearing on the grade

One surprise: the local instance does not enter `U` but the module used by
`finrank`, and that module is `AddSubgroupClass.instZModModule` and not
`Submodule.module`. I treated that as a wording error in my account of the
mechanism, corrected at (d). The mathematics does not change. Nothing else in
the output differs from my reading, and nothing in it bears on the rulings of
the grade: no definition has a different type, order of arguments, numeral type
or cast than I read. The two points I left open are closed in the direction I
argued.

## Ruling

The grade stands as written: **pass**, verdict **refutation-failed**, claim
partial, and the two Covers replacements unchanged. The two compile-only points
are resolved: point 2 is confirmed by the output at (a) to (d), with one
correction of mechanism, and (e) adds only the weak fact above. Point 1 is
settled conditionally on the commissioner's statement of the mechanical record.
