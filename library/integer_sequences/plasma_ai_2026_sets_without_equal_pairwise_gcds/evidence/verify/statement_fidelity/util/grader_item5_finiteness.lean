import Challenge

/-!
# Grader's checks for the Problem 535 targets

The statement of item 5 enters only as an explicit hypothesis, so no `sorry` of
`Challenge.lean` enters a proof here.
-/

open Erdos535 ArithmeticFunction
open scoped Omega

namespace Erdos535Grader

/-- At one prime factor the forbidden configuration fires on any `r` members, with no
hypothesis: the members are primes, any two have gcd `1`, and every quotient by `1`
is coprime to `1`. So every admissible set has fewer than `r` members. -/
theorem strong_one_card_lt {r : ℕ} (A : Finset ℕ) (hA : AllBigOmega 1 A)
    (hN : NoConstantPairwiseGcdCoprimeSubsets r A) : A.card < r := by
  by_contra h
  obtain ⟨S, hSA, hS⟩ := Finset.exists_subset_card_eq (Nat.le_of_not_lt h)
  apply hN S hSA hS
  refine ⟨1, one_pos, ?_, ?_⟩
  · intro a ha b hb hab
    have hpa : a.Prime := cardFactors_eq_one_iff_prime.mp (hA a (hSA ha)).2
    have hpb : b.Prime := cardFactors_eq_one_iff_prime.mp (hA b (hSA hb)).2
    exact (Nat.coprime_primes hpa hpb).mpr hab
  · intro a _
    exact ⟨a, (one_mul a).symm, Nat.gcd_one_right a⟩

/-- Item 5 alone, with no other target, makes the base-candidate set bounded above, so
`optimalBase r` is not Mathlib's default value `0`. -/
theorem bddAbove_of_item_5 {r : ℕ} (hr : 3 ≤ r)
    (h5 : ∀ k : ℕ, (strongExtremal r k : ℝ) ≤ (1 + optimalBase r) ^ k) :
    BddAbove (baseCandidates r) := by
  have hbdd : BddAbove {n : ℕ | ∃ A : Finset ℕ, AllBigOmega 1 A ∧
      NoConstantPairwiseGcdCoprimeSubsets r A ∧ A.card = n} := by
    refine ⟨r, ?_⟩
    rintro n ⟨A, hA, hN, rfl⟩
    exact (strong_one_card_lt A hA hN).le
  have hmem : 2 ∈ {n : ℕ | ∃ A : Finset ℕ, AllBigOmega 1 A ∧
      NoConstantPairwiseGcdCoprimeSubsets r A ∧ A.card = n} := by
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
  by_contra hnb
  have h0 : optimalBase r = 0 := Real.sSup_of_not_bddAbove hnb
  have h51 := h5 1
  rw [h0, pow_one, add_zero] at h51
  have : ((2 : ℕ) : ℝ) ≤ 1 := (Nat.cast_le.mpr hle).trans h51
  norm_num at this

/-- For `r ≥ 1`, the family of `r - 1` singletons is `1`-uniform and has no `r` members, so
`r - 1` is a base candidate. -/
theorem sub_one_mem_baseCandidates {r : ℕ} (hr : 1 ≤ r) :
    ((r - 1 : ℕ) : ℝ) ∈ baseCandidates r := by
  refine ⟨1, one_pos, (Finset.range (r - 1)).image (fun i => ({i} : Finset ℕ)), ?_, ?_, ?_⟩
  · intro A hA
    obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hA
    rfl
  · intro G hG hGcard
    have h1 := Finset.card_le_card hG
    have h2 := Finset.card_image_le (s := Finset.range (r - 1))
      (f := fun i => ({i} : Finset ℕ))
    rw [Finset.card_range] at h2
    omega
  · rw [Finset.card_image_of_injective _ Finset.singleton_injective, Finset.card_range]
    norm_num

/-- With item 5, `r - 1 ≤ optimalBase r`; for `r ≥ 3` this gives `log (optimalBase r) > 0`. -/
theorem sub_one_le_optimalBase_of_item_5 {r : ℕ} (hr : 3 ≤ r)
    (h5 : ∀ k : ℕ, (strongExtremal r k : ℝ) ≤ (1 + optimalBase r) ^ k) :
    ((r - 1 : ℕ) : ℝ) ≤ optimalBase r :=
  le_csSup (bddAbove_of_item_5 hr h5) (sub_one_mem_baseCandidates (by omega))

end Erdos535Grader

#print axioms Erdos535Grader.strong_one_card_lt
#print axioms Erdos535Grader.bddAbove_of_item_5
#print axioms Erdos535Grader.sub_one_mem_baseCandidates
#print axioms Erdos535Grader.sub_one_le_optimalBase_of_item_5
