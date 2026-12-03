import Challenge

/-!
# The signed witness of the second-cycle review, checked against the Lean definitions

For `g n = -⌊n/2⌋` the review states three facts about the Lean side: no width is
admissible, so `Clustering g` holds vacuously; `Criterion g` holds, since every
obstruction condition is vacuous; and `g` falls outside the hypothesis of
`width_classification`. This file proves the three facts from the definitions of
`Challenge.lean`. The Statement's side, that the width `√x + 1` keeps the true
counts at most four times the width, is an argument on paper in the grade.
-/

open Erdos122

/-- The review's witness `n ↦ -⌊n/2⌋`. -/
noncomputable def g (n : ℕ) : ℝ := -((n / 2 : ℕ) : ℝ)

theorem g_nonpos (n : ℕ) : g n ≤ 0 := by
  unfold g
  have h : (0 : ℝ) ≤ ((n / 2 : ℕ) : ℝ) := Nat.cast_nonneg _
  linarith

/-- A set that contains every `u ≥ T` does not have density zero. -/
theorem not_densityZero_of_tail (S : Set ℕ) (T : ℕ) (hT : ∀ u ≥ T, u ∈ S) :
    ¬ DensityZero S := by
  classical
  intro hS
  obtain ⟨M, hM⟩ := hS 2
  have hn := hM (2 * T + 1 + M) (by omega)
  have hsub : Finset.Ico T (2 * T + 1 + M) ⊆
      (Finset.range (2 * T + 1 + M)).filter (fun u => u ∈ S) := by
    intro u hu
    rw [Finset.mem_Ico] at hu
    rw [Finset.mem_filter, Finset.mem_range]
    exact ⟨hu.2, hT u hu.1⟩
  have hcard := Finset.card_le_card hsub
  rw [Nat.card_Ico] at hcard
  omega

/-- No width is admissible for `g`. -/
theorem not_admissible_g (F : ℝ → ℝ) : ¬ Admissible g F := by
  rintro ⟨hpos, -, S, hS, hm⟩
  obtain ⟨N, hN⟩ := hm 1
  apply not_densityZero_of_tail S (max N 1) _ hS
  intro u hu
  by_contra hnot
  have h1 := hN u (le_trans (le_max_left _ _) hu) hnot
  have hu1 : (0 : ℝ) < u := by
    have : 1 ≤ u := le_trans (le_max_right _ _) hu
    exact_mod_cast this
  have h2 := hpos u hu1
  have h3 := g_nonpos u
  simp only [Nat.cast_one, one_mul] at h1
  linarith

/-- `Clustering g` holds, vacuously. -/
theorem clustering_g : Clustering g := fun F hF => absurd hF (not_admissible_g F)

/-- `Criterion g` holds: with `L = m = 1` every start is an obstruction. -/
theorem criterion_g : Criterion g := by
  intro C _
  refine ⟨1, 1, le_rfl, le_rfl, ?_⟩
  apply not_densityZero_of_tail _ 0
  intro u _ w hw hmw
  have h3 := g_nonpos u
  have hw1 : (1 : ℝ) ≤ (w : ℝ) := by exact_mod_cast hw
  simp only [Nat.cast_one, one_mul] at hmw
  linarith

/-- `g` falls outside the hypothesis of `width_classification`. -/
theorem g_outside_hypothesis : ¬ ∀ n : ℕ, 0 < n → 0 ≤ g n := by
  intro h
  have h2 := h 2 (by norm_num)
  unfold g at h2
  norm_num at h2

#print axioms clustering_g
#print axioms criterion_g
#print axioms g_outside_hypothesis
