/-
Copyright 2025 The Formal Conjectures Authors.
Licensed under Apache 2.0, https://www.apache.org/licenses/LICENSE-2.0
The definition f and both conclusions follow ErdosProblems/323.lean.
The upstream Formal Conjectures file credits The Formal Conjectures Authors,
copyright 2026. See LICENSE-FormalConjectures and LICENSE.
-/

/-
Plasma AI adapted Erdos323/JSP269/Targets.lean and Solution.lean
from peilinliu66-dev/number-theory-notes at
4806cba98f15e64781335a06422da12e14761411. The challenge imports Mathlib directly,
keeps the selected definitions and theorem statements, and replaces the
proofs with placeholders.
-/

import Mathlib

noncomputable section
open Filter Finset Asymptotics
open scoped Classical

namespace JSP269

def f (k m x : ℕ) : ℕ :=
  { n : ℕ | n ≤ x ∧ ∃ (v : Fin m → ℕ), n = ∑ i, v i ^ k }.ncard

theorem erdos_323 :
    (∀ k ≥ 1, ∀ ε > (0 : ℝ),
      (fun (x : ℕ) ↦ (x : ℝ) ^ (1 - ε)) =O[atTop] (fun (x : ℕ) ↦ (f k k x : ℝ))) ∧
    (∀ k m : ℕ, 1 ≤ m → m < k →
      (fun (x : ℕ) ↦ (x : ℝ) ^ ((m : ℝ) / (k : ℝ))) =O[atTop] (fun (x : ℕ) ↦ (f k m x : ℝ))) := by
  sorry

end JSP269
