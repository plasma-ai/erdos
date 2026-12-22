/-
Plasma AI adapted the statement from Sigurd Høystad, saasom/Erdos1144,
commit a0050daf4bf4992355b5ab189ee9c75cd44795a3, under Apache 2.0 (see LICENSE).
This file combines declarations from Erdos/Problem1144/Model.lean,
Statistics.lean, Targets.lean and Final.lean, imports Mathlib modules
directly and replaces the selected theorem proof with a placeholder.
-/

import Mathlib.Data.Real.Basic
import Mathlib.Tactic
import Mathlib.Analysis.Normed.Ring.Basic
import Mathlib.Data.Nat.Squarefree
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Probability.Independence.InfinitePi
import Mathlib.Probability.ProductMeasure
import Mathlib.Order.Filter.AtTopBot.Basic
import Mathlib.Data.Real.Sqrt

open MeasureTheory ProbabilityTheory Filter
open scoped BigOperators ENNReal

namespace Erdos.Problem1144

abbrev Omega := ℕ → Bool

noncomputable def coin : Measure Bool :=
  (1 / 2 : ℝ≥0∞) • Measure.dirac false +
    (1 / 2 : ℝ≥0∞) • Measure.dirac true

instance coin_isProbabilityMeasure : IsProbabilityMeasure coin where
  measure_univ := by
    simp [coin, ENNReal.inv_two_add_inv_two]

noncomputable def mu : Measure Omega :=
  Measure.infinitePi fun _ : ℕ => coin

def eps (omega : Omega) (p : ℕ) : ℝ :=
  if omega p then 1 else -1

noncomputable def sfKernel (n : ℕ) : Finset ℕ :=
  n.primeFactors.filter fun p => n.factorization p % 2 = 1

noncomputable def f (omega : Omega) (n : ℕ) : ℝ :=
  ∏ p ∈ sfKernel n, eps omega p

noncomputable def S (omega : Omega) (N : ℕ) : ℝ :=
  ∑ n ∈ Finset.Icc 1 N, f omega n

noncomputable def Y (omega : Omega) (r : ℕ) : ℝ :=
  S omega ((r + 1) ^ 2) / (((r + 1 : ℕ) : ℝ))

noncomputable def normSum (omega : Omega) (N : ℕ) : ℝ :=
  S omega (N + 1) / Real.sqrt (((N + 1 : ℕ) : ℝ))

def SquareTarget : Prop :=
  ∀ᵐ omega ∂mu, ∀ A : ℝ, ∃ᶠ r : ℕ in atTop, A ≤ Y omega r

def Erdos1144 : Prop :=
  ∀ᵐ omega ∂mu, ∀ A : ℝ, ∃ᶠ N : ℕ in atTop, A ≤ normSum omega N

theorem erdos1144 : Erdos1144 := by
  sorry

end Erdos.Problem1144
