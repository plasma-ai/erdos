/-
Copyright 2026 The Formal Conjectures Authors.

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
Rafal Wrona. Apache-2.0, see LICENSE.
Plasma AI adapted statements and definitions from
rafalwronapl/erdos506-review-package-2026-08-16 at
f647646e77e48c10cf7928d5203214b520537506, project files
Erdos506/V4/Model.lean, Erdos506/Targets.lean and Erdos506/Canonical.lean.
This file imports the libraries directly and replaces proofs with placeholders.
-/

import Mathlib

namespace Erdos506.V4

abbrev Point2 := EuclideanSpace ℝ (Fin 2)

end Erdos506.V4

namespace Erdos506

def v1UniformTarget (n : ℕ) : ℕ :=
  1 + Nat.choose (n - 1) 2 - (n - 1) / 2

def v1Target (n : ℕ) : ℕ :=
  if n = 6 then 8
  else if n = 7 then 11
  else if n = 8 then 17
  else v1UniformTarget n

open EuclideanGeometry
open V4

noncomputable def numCircles (P : Set Point2) : ℕ :=
  Set.ncard {s : Sphere Point2 | 3 ≤ {p ∈ P | p ∈ s}.ncard}

theorem erdos_506 (n : ℕ) (hn : 4 ≤ n) :
    IsLeast {k : ℕ | ∃ P : Finset Point2,
      P.card = n ∧ ¬Collinear ℝ (P : Set Point2) ∧
      ¬Cospherical (P : Set Point2) ∧
      numCircles (P : Set Point2) = k}
      (v1Target n) := by
  sorry

end Erdos506
