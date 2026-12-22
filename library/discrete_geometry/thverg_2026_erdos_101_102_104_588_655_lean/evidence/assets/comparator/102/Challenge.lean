/-
Copyright 2026 The Formal Conjectures Authors.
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
Modified for standalone comparison. The definitions and the main proposition
come from google-deepmind/formal-conjectures at
9097e2f90e66d2f6244209cb1c07f7120d17ec53, under Apache-2.0.
The problem file is FormalConjectures/ErdosProblems/102.lean.
The geometry notation comes from FormalConjecturesForMathlib/Geometry/2d.lean.
The challenge imports Mathlib and names the target OMA.solution.
-/

module

public import Mathlib

@[expose] public section

-- FormalConjecturesForMathlib/Geometry/2d.lean

scoped[EuclideanGeometry] notation "ℝ²" => EuclideanSpace ℝ (Fin 2)

open scoped EuclideanGeometry

namespace EuclideanGeometry

def IsLine (L : AffineSubspace ℝ ℝ²) : Prop :=
  Module.finrank ℝ L.direction = 1

end EuclideanGeometry

-- FormalConjectures/ErdosProblems/102.lean

namespace Erdos102

open EuclideanGeometry Filter

open scoped Classical in
noncomputable def pointsOn (P : Finset ℝ²) (L : AffineSubspace ℝ ℝ²) : ℕ :=
  (P.filter (· ∈ L)).card

noncomputable def richLineCount (P : Finset ℝ²) : ℕ :=
  {L : AffineSubspace ℝ ℝ² | IsLine L ∧ 3 < pointsOn P L}.ncard

def Admissible (c : ℝ) (n : ℕ) (P : Finset ℝ²) : Prop :=
  P.card = n ∧ c * (n : ℝ) ^ 2 ≤ richLineCount P

noncomputable def maxCollinear (P : Finset ℝ²) : ℕ :=
  sSup {k : ℕ | ∃ L, IsLine L ∧ pointsOn P L = k}

noncomputable def h (c : ℝ) (n : ℕ) : ℕ∞ :=
  ⨅ (P : Finset ℝ²) (_ : Admissible c n P), (maxCollinear P : ℕ∞)

end Erdos102

open Erdos102 Filter

theorem OMA.solution :
    ∀ c > 0, ∀ M : ℕ, ∀ᶠ n in atTop, (M : ℕ∞) ≤ h c n := by
  sorry
