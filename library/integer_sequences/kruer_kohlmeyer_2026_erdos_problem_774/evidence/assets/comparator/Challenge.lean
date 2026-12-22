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

-- Adapted from FormalConjectures/ErdosProblems/774.lean at
-- 7d1a8c9912747679d0093f6d1216420c33ee5ffa. Use Mathlib directly,
-- state the affirmative answer and add a separate uniform coloring statement.
import Mathlib

open Finset

/--
We call $A\subset \mathbb{N}$ dissociated if $\sum_{n\in X}n\neq \sum_{m\in Y}m$
for all finite $X,Y\subset A$ with $X\neq Y$.
-/
def Set.IsDissociated (A : Set ℕ) : Prop :=
  { S : Finset ℕ | (S : Set ℕ) ⊆ A }.InjOn fun S ↦ ∑ n ∈ S, n

/-- We call $A$ proportionately dissociated if every finite $B\subset A$
contains a dissociated set of size $\gg \lvert B\rvert$.

In other words, there is a (global) $c > 0$ such that every finite $B \subset A$
contains a dissociated set of size $\geq c|B|$. -/
def Set.IsProportionatelyDissociated (A : Set ℕ) : Prop :=
  ∃ c > (0 : ℝ), ∀ (B : Finset ℕ), (B : Set ℕ) ⊆ A →
    ∃ S ⊆ B, #S ≥ c * #B ∧ (S : Set ℕ).IsDissociated

namespace Bounty

namespace Erdos774

def Dissociated (X : Set ℕ) : Prop :=
  Set.InjOn (fun U : Finset ℕ ↦ ∑ i ∈ U, i) {U | (U : Set ℕ) ⊆ X}

def Extracts (δ : ℝ) (X : Set ℕ) : Prop :=
  ∀ U : Finset ℕ, (U : Set ℕ) ⊆ X →
    ∃ V : Finset ℕ, V ⊆ U ∧ δ * (U.card : ℝ) ≤ (V.card : ℝ) ∧ Dissociated (V : Set ℕ)

def Colourable (X : Set ℕ) (m : ℕ) : Prop :=
  ∃ χ : ℕ → Fin m, ∀ i : Fin m, Dissociated {t | t ∈ X ∧ χ t = i}

def Uniform : Prop :=
  ∀ δ : ℝ, 0 < δ → ∃ m : ℕ, ∀ X : Set ℕ, Extracts δ X → Colourable X m

theorem erdos774_uniform : Uniform := by
  sorry

end Erdos774

theorem target :
    True ↔ ∀ (A : Set ℕ), A.Infinite → A.IsProportionatelyDissociated →
      ∃ (T : Set (Set ℕ)), (∀ S ∈ T, S.IsDissociated) ∧ T.Finite ∧ A = ⋃₀ T := by
  sorry

end Bounty
