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
Plasma AI adapted JSP724.lean from Peilin Liu's peilinliu66-dev/jsp-000737-lean at
103c3009c4563e483cc3c9ae883917f01f048851. This file imports Mathlib directly
and retains the definition and statements with placeholders for the proofs.
Liu credits google-deepmind/formal-conjectures, FormalConjectures/ErdosProblems/873.lean,
for the original definition and statement.
-/

import Mathlib

noncomputable section

open Finset Filter Real
open scoped Classical

namespace Erdos873

/-- Let $a$ be some sequence of natural numbers. We set $F(A,X,k)$ to be the count of
the number of $i$ such that $[a_i,a_{i+1}, \dots ,a_{i+k−1}] < X$,
where the left-hand side is the least common multiple. -/
noncomputable abbrev F (a : ℕ → ℕ) (X : ℝ) (k : ℕ) : ℕ∞ :=
  {i : ℕ | (Finset.range k).lcm (fun m => a (i + m)) < X}.encard

theorem uniform (ε : ℝ) (hε : 0 < ε) :
    ∃ k : ℕ, ∀ a : ℕ → ℕ, 0 < a 0 → StrictMono a → ∀ X > 0, F a X k < (X^ε).toEReal := by
  sorry

theorem erdos_873 : ∀ (a : ℕ → ℕ) (ε : ℝ), 0 < ε → 0 < a 0 → StrictMono a →
    ∃ k, ∀ X > 0, F a X k < (X^ε).toEReal := by
  sorry

end Erdos873
