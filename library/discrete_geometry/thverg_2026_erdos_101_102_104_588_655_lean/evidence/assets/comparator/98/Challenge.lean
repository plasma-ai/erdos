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
The problem file is FormalConjectures/ErdosProblems/98.lean.
The geometry notation comes from FormalConjecturesForMathlib/Geometry/2d.lean.
The challenge imports Mathlib and names the target OMA.solution.
-/

module

public import Mathlib

@[expose] public section

-- FormalConjecturesForMathlib/Data/Set/Triplewise.lean

namespace Set

variable {α : Type*} {r : α → α → α → Prop} {s t : Set α} {x y z : α}

protected def Triplewise (s : Set α) (r : α → α → α → Prop) : Prop :=
  ∀ ⦃x⦄, x ∈ s → ∀ ⦃y⦄, y ∈ s → ∀ ⦃z⦄, z ∈ s → x ≠ y → y ≠ z → x ≠ z → r x y z

end Set

-- FormalConjecturesForMathlib/Geometry/Metric.lean

section
open scoped Finset

variable {X : Type*} [MetricSpace X]

noncomputable def distanceSet (points : Finset X) : Finset ℝ :=
  points.offDiag.image fun (pair : X × X) => dist pair.1 pair.2

noncomputable def distinctDistances (points : Finset X) : ℕ :=
  #(distanceSet points)

end

-- FormalConjecturesForMathlib/Geometry/2d.lean

scoped[EuclideanGeometry] notation "ℝ²" => EuclideanSpace ℝ (Fin 2)

open scoped EuclideanGeometry Finset

namespace EuclideanGeometry

variable {V P : Type*} {n : ℕ}

variable [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P] [NormedAddTorsor V P]

variable [Module.Oriented ℝ V (Fin 2)] [Fact (Module.finrank ℝ V = 2)] {p : Fin n → P}

def NonTrilinear (A : Set P) : Prop :=
  A.Triplewise (fun x y z ↦ ¬ Collinear ℝ {x, y, z})

def NoFourConcyclic (X : Set ℝ²) : Prop :=
  ∀ T ⊆ X, T.ncard = 4 → ¬Cospherical T

def InGeneralPosition (X : Set ℝ²) : Prop :=
  NonTrilinear X ∧ NoFourConcyclic X

end EuclideanGeometry

-- FormalConjectures/ErdosProblems/98.lean

open Finset EuclideanGeometry Filter

namespace Erdos98

noncomputable def h (n : ℕ) : ℕ :=
  sInf {k : ℕ | ∃ points : Finset ℝ², points.card = n ∧
    InGeneralPosition points ∧ k = distinctDistances points}

end Erdos98

open Erdos98

theorem OMA.solution :
    Tendsto (fun n : ℕ ↦ ((h n : ℝ) / (n : ℝ))) atTop atTop := by
  sorry

-- Additional declaration from ThVerg, Proofs/Erdos98.lean, line 194.
-- The local abbreviations for Finset and InGeneralPosition are expanded.
theorem NY.Lnd.G6 (n : ℕ) :
    ∃ P : Finset ℝ², #P = n ∧ InGeneralPosition (P : Set ℝ²) := by
  sorry
