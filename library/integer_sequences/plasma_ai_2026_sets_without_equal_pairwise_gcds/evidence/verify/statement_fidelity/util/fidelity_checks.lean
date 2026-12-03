import Challenge
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Statement-fidelity checks for the Problem 535 targets

Each theorem below takes the statements of `Challenge.lean` that it uses as explicit
hypotheses, so no `sorry` of `Challenge.lean` enters a proof here.
-/

open Erdos535 ArithmeticFunction Filter
open scoped Omega Topology

namespace Erdos535Review

/-- The admissible-size set whose supremum defines `f r N`. -/
def fSet (r N : ℕ) : Set ℕ :=
  {k : ℕ | ∃ A : Finset ℕ, A ⊆ Finset.Icc 1 N ∧
    (∀ S ⊆ A, S.card = r →
      ¬ (∃ d, (S : Set ℕ).Pairwise fun a b => Nat.gcd a b = d)) ∧
    A.card = k}

/-- The admissible-size set whose supremum defines `strongExtremal r k`. -/
def strongSet (r k : ℕ) : Set ℕ :=
  {n : ℕ | ∃ A : Finset ℕ, AllBigOmega k A ∧
    NoConstantPairwiseGcdCoprimeSubsets r A ∧ A.card = n}

/-- Check 1: `f r N` is an attained maximum, with no junk value, for every `r ≥ 1`. -/
theorem f_isGreatest {r : ℕ} (hr : 1 ≤ r) (N : ℕ) : IsGreatest (fSet r N) (f r N) := by
  have hne : (fSet r N).Nonempty := by
    refine ⟨0, ∅, Finset.empty_subset _, ?_, rfl⟩
    intro S hS hcard
    rw [Finset.subset_empty.mp hS, Finset.card_empty] at hcard
    omega
  have hbdd : BddAbove (fSet r N) := by
    refine ⟨N, ?_⟩
    rintro k ⟨A, hA, -, rfl⟩
    have := Finset.card_le_card hA
    simpa using this
  exact ⟨Nat.sSup_mem hne hbdd, fun k hk => le_csSup hbdd hk⟩

/-- Check 2: a family of two singletons is a 1-uniform family with no `r`-subfamily,
so `2` is a base candidate whenever `r ≥ 3`. -/
theorem two_mem_baseCandidates {r : ℕ} (hr : 3 ≤ r) : (2 : ℝ) ∈ baseCandidates r := by
  have hcard : ({{0}, {1}} : Finset (Finset ℕ)).card = 2 := by decide
  refine ⟨1, one_pos, {{0}, {1}}, ?_, ?_, ?_⟩
  · intro A hA
    simp only [Finset.mem_insert, Finset.mem_singleton] at hA
    rcases hA with rfl | rfl <;> rfl
  · intro G hG hGcard
    have := Finset.card_le_card hG
    omega
  · rw [hcard]
    norm_num

/-- Check 3: items 3 and 5 together entail that the base-candidate set is bounded above,
so `optimalBase r` is not Mathlib's default value `0` and is at least `2`. -/
theorem bddAbove_of_items_3_5 {r : ℕ} (hr : 3 ≤ r)
    (h3 : ∃ c_r > (0 : ℝ), ∀ k : ℕ, ∀ A : Finset ℕ,
      AllBigOmega k A → NoConstantPairwiseGcdCoprimeSubsets r A → (A.card : ℝ) ≤ c_r ^ k)
    (h5 : ∀ k : ℕ, (strongExtremal r k : ℝ) ≤ (1 + optimalBase r) ^ k) :
    BddAbove (baseCandidates r) ∧ 2 ≤ optimalBase r := by
  obtain ⟨c, -, hc⟩ := h3
  have hbdd : BddAbove (strongSet r 1) := by
    refine ⟨⌈c⌉₊, ?_⟩
    rintro n ⟨A, hA, hN, rfl⟩
    have := hc 1 A hA hN
    rw [pow_one] at this
    exact_mod_cast this.trans (Nat.le_ceil c)
  have hmem : 2 ∈ strongSet r 1 := by
    refine ⟨{2, 3}, ?_, ?_, by decide⟩
    · intro a ha
      simp only [Finset.mem_insert, Finset.mem_singleton] at ha
      rcases ha with rfl | rfl
      · exact ⟨by norm_num, cardFactors_apply_prime Nat.prime_two⟩
      · exact ⟨by norm_num, cardFactors_apply_prime Nat.prime_three⟩
    · intro S hS hcard
      have := Finset.card_le_card hS
      have h2 : ({2, 3} : Finset ℕ).card = 2 := by decide
      omega
  have hle : 2 ≤ strongExtremal r 1 := le_csSup hbdd hmem
  have hB : BddAbove (baseCandidates r) := by
    by_contra hnb
    have h0 : optimalBase r = 0 := Real.sSup_of_not_bddAbove hnb
    have h51 := h5 1
    rw [h0, pow_one, add_zero] at h51
    have : ((2 : ℕ) : ℝ) ≤ 1 := (Nat.cast_le.mpr hle).trans h51
    norm_num at this
  exact ⟨hB, le_csSup hB (two_mem_baseCandidates hr)⟩

/-- Check 4: item 3 makes `strongExtremal r k` an attained maximum, with no junk value. -/
theorem strongExtremal_isGreatest {r : ℕ} (hr : 1 ≤ r)
    (h3 : ∃ c_r > (0 : ℝ), ∀ k : ℕ, ∀ A : Finset ℕ,
      AllBigOmega k A → NoConstantPairwiseGcdCoprimeSubsets r A → (A.card : ℝ) ≤ c_r ^ k)
    (k : ℕ) : IsGreatest (strongSet r k) (strongExtremal r k) := by
  obtain ⟨c, -, hc⟩ := h3
  have hne : (strongSet r k).Nonempty := by
    refine ⟨0, ∅, fun a ha => absurd ha (Finset.notMem_empty a), ?_, rfl⟩
    intro S hS hcard
    rw [Finset.subset_empty.mp hS, Finset.card_empty] at hcard
    omega
  have hbdd : BddAbove (strongSet r k) := by
    refine ⟨⌈c ^ k⌉₊, ?_⟩
    rintro n ⟨A, hA, hN, rfl⟩
    exact_mod_cast (hc k A hA hN).trans (Nat.le_ceil (c ^ k))
  exact ⟨Nat.sSup_mem hne hbdd, fun n hn => le_csSup hbdd hn⟩

/-- Check 6: item 2, with `2 ≤ optimalBase r` (check 3), implies item 1 at the same `r`,
with `c = log (optimalBase r) + 1`. -/
theorem item_1_of_item_2 {r : ℕ} (hb : 2 ≤ optimalBase r)
    (h2 : Tendsto (normalizedLog r) atTop (𝓝 (Real.log (optimalBase r)))) :
    ∃ c > (0 : ℝ), ∀ᶠ (N : ℕ) in atTop,
      (f r N : ℝ) ≤ (N : ℝ) ^ (c / Real.log (Real.log (N : ℝ))) := by
  have hL : 0 < Real.log (optimalBase r) := Real.log_pos (by linarith)
  refine ⟨Real.log (optimalBase r) + 1, by linarith, ?_⟩
  have hev : ∀ᶠ N in atTop, normalizedLog r N < Real.log (optimalBase r) + 1 :=
    h2.eventually (gt_mem_nhds (by linarith))
  filter_upwards [hev, eventually_ge_atTop 16] with N hN hN16
  have h16 : (16 : ℝ) ≤ N := by exact_mod_cast hN16
  have hNpos : (0 : ℝ) < N := by linarith
  have hlogN : 1 < Real.log N :=
    (Real.lt_log_iff_exp_lt hNpos).mpr (by have := Real.exp_one_lt_d9; linarith)
  have hLL : 0 < Real.log (Real.log N) := Real.log_pos hlogN
  have hlN : 0 < Real.log N := by linarith
  rcases Nat.eq_zero_or_pos (f r N) with h0 | hfpos
  · rw [h0, Nat.cast_zero]
    exact (Real.rpow_pos_of_pos hNpos _).le
  · have hf : (0 : ℝ) < f r N := by exact_mod_cast hfpos
    unfold normalizedLog at hN
    rw [div_lt_iff₀ hlN] at hN
    rw [Real.rpow_def_of_pos hNpos, ← Real.exp_log hf, Real.exp_le_exp, ← mul_div_assoc,
      le_div_iff₀ hLL]
    linarith

end Erdos535Review

-- Check 5: the statement of `erdos_535` as `Challenge.lean` elaborates it, with full
-- names, to show that both `log` symbols are `Real.log`.
set_option pp.fullNames true in
#check @Erdos535.erdos_535

#print axioms Erdos535Review.f_isGreatest
#print axioms Erdos535Review.two_mem_baseCandidates
#print axioms Erdos535Review.bddAbove_of_items_3_5
#print axioms Erdos535Review.strongExtremal_isGreatest
#print axioms Erdos535Review.item_1_of_item_2
