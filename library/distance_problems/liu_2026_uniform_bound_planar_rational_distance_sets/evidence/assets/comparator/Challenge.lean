/-
Copyright 2025 The Formal Conjectures Authors.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/

/-
Plasma AI adapted JSP197/Circles.lean and JSP197/Plane.lean from Peilin Liu's
peilinliu66-dev/jsp-000197-lean at
648c2def6664861711fe209fd20dc7be0a4e8ea0. This file retains only the plane,
the two predicates and the selected statements. It imports Mathlib directly
and replaces the proofs with placeholders.

Liu's predicates specialize the following Formal Conjectures files to the
real Euclidean plane and inline Set.Triplewise.
- FormalConjecturesForMathlib/Data/Set/Triplewise.lean
- FormalConjecturesForMathlib/Geometry/2d.lean
- FormalConjectures/ErdosProblems/213.lean
-/

import Mathlib

noncomputable section

namespace JSP197

abbrev Plane := EuclideanSpace ℝ (Fin 2)

end JSP197

open EuclideanGeometry JSP197
open scoped ComplexConjugate
namespace Erdos213

def NonTrilinear (S : Set Plane) : Prop :=
  ∀ ⦃x⦄, x ∈ S → ∀ ⦃y⦄, y ∈ S → ∀ ⦃z⦄, z ∈ S →
    x ≠ y → y ≠ z → x ≠ z → ¬ Collinear ℝ {x,y,z}

def Erdos213For (n : ℕ) : Prop := ∃ S : Set Plane, S.Finite ∧ S.ncard = n ∧
    NonTrilinear S ∧
    (∀ Q : Set Plane, Q ⊆ S ∧ Q.ncard = 4 → ¬ Cospherical Q) ∧
    (S.Pairwise fun p₁ p₂ => dist p₁ p₂ ∈ Set.range Int.cast)

theorem rational_bound :
    ∃ N : ℕ, ∀ S : Set Plane, S.Finite → NonTrilinear S →
      (∀ Q : Set Plane, Q ⊆ S ∧ Q.ncard = 4 → ¬ Cospherical Q) →
      (S.Pairwise fun p q => dist p q ∈ Set.range Rat.cast) → S.ncard < N := by
  sorry

theorem eventually_impossible : ∃ N : ℕ, ∀ n ≥ N, ¬ Erdos213For n := by
  sorry

theorem erdos_213 : ¬ (∀ n : ℕ, n ≥ 4 → Erdos213For n) := by
  sorry

end Erdos213
