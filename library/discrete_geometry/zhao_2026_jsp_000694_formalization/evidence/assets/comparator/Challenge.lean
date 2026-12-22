/-
Copyright 2026 Qin Zhao (Drag0ndddd1118)
Licensed under the Apache License, Version 2.0 (see LICENSE).

Statement definitions adapted verbatim from google-deepmind/formal-conjectures:
- FormalConjectures/ErdosProblems/838.lean
- FormalConjecturesForMathlib/Geometry/2d.lean
- FormalConjecturesForMathlib/Data/Set/Triplewise.lean
-/

/-
The Formal Conjectures Authors hold copyright in the statement definitions.
See LICENSE and NOTICE for the attributions.

Plasma AI adapted JSP694/Defs.lean and JSP694/Main.lean from Qin Zhao's
Drag0ndddd1118/jsp-000694-formalization at
1c3a5374356c07bbdb8499d75fa7e12dd324e2fb. This file imports Mathlib directly
and retains the selected definitions and statements with placeholders for the proofs.
-/

import Mathlib

scoped[EuclideanGeometry] notation "ℝ²" => EuclideanSpace ℝ (Fin 2)

open scoped EuclideanGeometry Finset
open Filter Asymptotics EuclideanGeometry

namespace Set

/-- The ternary relation `r` holds triplewise on `s` if `r x y z` holds for all
distinct `x, y, z ∈ s`. -/
protected def Triplewise {α : Type*} (s : Set α) (r : α → α → α → Prop) : Prop :=
  ∀ ⦃x⦄, x ∈ s → ∀ ⦃y⦄, y ∈ s → ∀ ⦃z⦄, z ∈ s → x ≠ y → y ≠ z → x ≠ z → r x y z

end Set

namespace EuclideanGeometry

/-- A subset `A` of the plane is non-trilinear if no three distinct points in `A`
are collinear. -/
def NonTrilinear (A : Set ℝ²) : Prop :=
  A.Triplewise (fun x y z ↦ ¬ Collinear ℝ {x, y, z})

/-- `ConvexIndep S` means every point of `S` lies outside the convex hull of the
remaining points of `S`. -/
def ConvexIndep (S : Set ℝ²) : Prop :=
  ∀ a ∈ S, a ∉ convexHull ℝ (S \ {a})

end EuclideanGeometry

namespace Erdos838

/-- The number of convex subsets determined by a finite set `P ⊆ ℝ²`.
The empty set, singletons, and pairs count as convex. -/
noncomputable def numConvexSubsets (P : Finset ℝ²) : ℕ :=
  Set.ncard {S : Finset ℝ² | S ⊆ P ∧ ConvexIndep (S : Set ℝ²)}

/-- `f n`: the least number of convex subsets determined by `n` points in `ℝ²`
with no three collinear. -/
noncomputable def f (n : ℕ) : ℕ :=
  sInf {m : ℕ | ∃ P : Finset ℝ², P.card = n ∧ NonTrilinear (P : Set ℝ²) ∧
    numConvexSubsets P = m}

theorem erdos_838.parts.ii :
    ∃ c : ℝ, Tendsto (fun n : ℕ ↦ Real.log (f n) / Real.log n ^ 2) atTop (nhds c) := by
  sorry

theorem c_star_pos_and_bounds :
    1 / (8 * Real.log 2) ≤ Classical.choose erdos_838.parts.ii ∧
      Classical.choose erdos_838.parts.ii ≤ 1 / Real.log 2 := by
  sorry

noncomputable def erdos_838.parts.i.answer : ℕ → ℝ :=
  fun n ↦ Classical.choose erdos_838.parts.ii * Real.log n ^ 2

theorem erdos_838.parts.i :
    (fun n : ℕ ↦ Real.log (f n)) ~[atTop] erdos_838.parts.i.answer := by
  sorry

end Erdos838
