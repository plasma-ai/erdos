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
The problem file is FormalConjectures/ErdosProblems/104.lean.
The geometry notation comes from FormalConjecturesForMathlib/Geometry/2d.lean.
The challenge imports Mathlib and names the target OMA.solution.
-/

module

public import Mathlib

@[expose] public section

-- FormalConjecturesForMathlib/Geometry/2d.lean

scoped[EuclideanGeometry] notation "ℝ²" => EuclideanSpace ℝ (Fin 2)

-- FormalConjectures/ErdosProblems/104.lean

open Filter
open scoped EuclideanGeometry

namespace Erdos104

open EuclideanGeometry

noncomputable def unitCircleCount (P : Finset ℝ²) : ℕ :=
  Set.ncard {s : Sphere ℝ² | s.radius = 1 ∧ 3 ≤ {p ∈ (P : Set ℝ²) | p ∈ s}.ncard}

noncomputable def possibleUnitCircleCounts (n : ℕ) : Set ℕ :=
  {k | ∃ P : Finset ℝ², P.card = n ∧ unitCircleCount P = k}

noncomputable def maxUnitCircleCount (n : ℕ) : ℕ :=
  sSup (possibleUnitCircleCounts n)

end Erdos104

open Erdos104

theorem OMA.solution :
    (fun n : ℕ => (maxUnitCircleCount n : ℝ)) =o[atTop] (fun n : ℕ => (n : ℝ) ^ 2) := by
  sorry
