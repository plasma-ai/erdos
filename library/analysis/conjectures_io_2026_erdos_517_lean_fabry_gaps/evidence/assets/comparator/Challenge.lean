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

-- Adapted from FormalConjectures/ErdosProblems/517.lean and
-- FormalConjecturesForMathlib/Analysis/HasGaps.lean at
-- 7d1a8c9912747679d0093f6d1216420c33ee5ffa. Import Mathlib directly
-- and keep the Fabry definition and the affirmative comparison statement.
import Mathlib

open Set Filter Topology

def HasFabryGaps (n : ℕ → ℕ) : Prop := StrictMono n ∧ Tendsto (fun k => n k / (k : ℝ)) atTop atTop

namespace Bounty

theorem target :
    True ↔ ∀ {f : ℂ → ℂ} {n : ℕ → ℕ} (hn : HasFabryGaps n)
      {a : ℕ → ℂ} (ha : ∀ k, a k ≠ 0) (hf : ∀ z, HasSum (fun k => a k * z ^ n k) (f z)) (z : ℂ),
      {x : ℂ | f x = z}.Infinite := by
  sorry

end Bounty
