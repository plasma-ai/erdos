import PinsChallenge

/-!
Grader's probes of `OAI.WeakPinned.exists_pin_eventually` as `Challenge.lean` (built as the
module `PinsChallenge`) states it. Two checks that the review did not make:

* the count `(distances P x).card` is the number of distinct Euclidean distances from `x` to the
  other points of `P`, written as the cardinality of a set of reals that uses no decidability
  instance, so neither the `DecidableEq` instances inside `distances` nor `Finset.image`'s
  deduplication can change what is counted;
* the family of targets over all `ε > 0` is equivalent to the per-`ε` reading of
  `#{d(x,y) : y ∈ A} ≫ n^(1-o(1))`: for every `ε > 0` a constant `c > 0` such that every
  nonempty set has a point whose count, with `y = x` allowed, is at least `c n^(1-ε)`.

The file imports no module of the development; it reads the challenge's statement and
definitions only.
-/

namespace Grader604

open Filter Topology OAI.WeakPinned

/-- The count in the target is the number of distinct distances to the other points. -/
theorem card_distances_eq_ncard (P : Finset Plane) (x : Plane) :
    (distances P x).card = {r : ℝ | ∃ y ∈ P, y ≠ x ∧ dist y x = r}.ncard := by
  have h : {r : ℝ | ∃ y ∈ P, y ≠ x ∧ dist y x = r} = ↑(distances P x) := by
    ext r
    simp only [Set.mem_setOf_eq, Finset.mem_coe, distances, Finset.mem_image, Finset.mem_erase]
    constructor
    · rintro ⟨y, hy, hyx, h⟩
      exact ⟨y, ⟨hyx, hy⟩, h⟩
    · rintro ⟨y, ⟨hyx, hy⟩, h⟩
      exact ⟨y, hy, hyx, h⟩
  rw [h, Set.ncard_coe_finset]

/-- The inner predicate of the target at size `n`, with exponent `1 - t`. -/
def Q (n : ℕ) (t : ℝ) : Prop :=
  ∀ P : Finset Plane, P.card = n →
    ∃ x ∈ P, (P.card : ℝ) ^ (1 - t) ≤ ((distances P x).card : ℝ)

/-- The challenge's target, read through `Q`. -/
theorem target_iff_Q (ε : ℝ) :
    (∀ᶠ n : ℕ in atTop, ∀ P : Finset Plane, P.card = n →
      ∃ x ∈ P, (P.card : ℝ) ^ (1-ε) ≤ ((distances P x).card : ℝ)) ↔
    ∀ᶠ n : ℕ in atTop, Q n ε :=
  Iff.rfl

/-- The Statement's count (with `y = x`) is at least the target's count. -/
theorem distances_card_le (P : Finset Plane) (x : Plane) :
    (distances P x).card ≤ (P.image (fun y => dist y x)).card :=
  Finset.card_le_card (Finset.image_subset_image (Finset.erase_subset x P))

/-- The Statement's count exceeds the target's count by at most one. -/
theorem image_card_le (P : Finset Plane) (x : Plane) :
    (P.image (fun y => dist y x)).card ≤ (distances P x).card + 1 := by
  have hsub : P.image (fun y => dist y x) ⊆ insert 0 (distances P x) := by
    intro r hr
    obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hr
    by_cases hyx : y = x
    · rw [hyx, dist_self]
      exact Finset.mem_insert_self _ _
    · exact Finset.mem_insert_of_mem
        (Finset.mem_image.mpr ⟨y, Finset.mem_erase.mpr ⟨hyx, hy⟩, rfl⟩)
  exact (Finset.card_le_card hsub).trans (Finset.card_insert_le _ _)

/-- For `x ∈ P` the Statement's count is at least one (the distance `0`). -/
theorem one_le_image_card (P : Finset Plane) (x : Plane) (hx : x ∈ P) :
    1 ≤ (P.image (fun y => dist y x)).card :=
  Finset.card_pos.mpr ⟨0, Finset.mem_image.mpr ⟨x, hx, dist_self x⟩⟩

/-- The per-`ε` reading of the first question: for every `ε > 0` a constant `c > 0`, depending
on `ε` alone, such that every nonempty planar set has a point `x` with
`#{d(x,y) : y ∈ P} ≥ c |P|^(1-ε)`, the count including `y = x`. -/
def PerEpsReading : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ c : ℝ, 0 < c ∧ ∀ P : Finset Plane, P.Nonempty →
    ∃ x ∈ P, c * (P.card : ℝ) ^ (1 - ε) ≤ ((P.image (fun y => dist y x)).card : ℝ)

/-- The family of targets over all `ε > 0` is equivalent to the per-`ε` reading. -/
theorem family_iff_perEps :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, Q n ε) ↔ PerEpsReading := by
  constructor
  · intro h ε hε
    obtain ⟨N, hN⟩ := eventually_atTop.mp (h ε hε)
    have hcpos : (0 : ℝ) < (N : ℝ) + 1 := by positivity
    refine ⟨1 / ((N : ℝ) + 1), by positivity, fun P hP => ?_⟩
    have hc1 : (1 : ℝ) ≤ P.card := by exact_mod_cast hP.card_pos
    rcases le_or_gt N P.card with hNP | hNP
    · obtain ⟨x, hx, hle⟩ := hN P.card hNP P rfl
      refine ⟨x, hx, ?_⟩
      have h1 : 1 / ((N : ℝ) + 1) ≤ 1 := by
        rw [div_le_one₀ hcpos]
        linarith [(Nat.cast_nonneg N : (0 : ℝ) ≤ N)]
      have hpow : 0 ≤ (P.card : ℝ) ^ (1 - ε) := Real.rpow_nonneg (by linarith) _
      have hA : ((distances P x).card : ℝ) ≤ ((P.image (fun y => dist y x)).card : ℝ) := by
        exact_mod_cast distances_card_le P x
      calc 1 / ((N : ℝ) + 1) * (P.card : ℝ) ^ (1 - ε) ≤ 1 * (P.card : ℝ) ^ (1 - ε) :=
            mul_le_mul_of_nonneg_right h1 hpow
        _ ≤ _ := by rw [one_mul]; exact hle.trans hA
    · obtain ⟨x, hx⟩ := hP
      refine ⟨x, hx, ?_⟩
      have hS : (1 : ℝ) ≤ ((P.image (fun y => dist y x)).card : ℝ) := by
        exact_mod_cast one_le_image_card P x hx
      have hpow : (P.card : ℝ) ^ (1 - ε) ≤ (P.card : ℝ) := by
        calc (P.card : ℝ) ^ (1 - ε) ≤ (P.card : ℝ) ^ (1 : ℝ) :=
              Real.rpow_le_rpow_of_exponent_le hc1 (by linarith)
          _ = P.card := Real.rpow_one _
      have hNr : (P.card : ℝ) ≤ N := by exact_mod_cast hNP.le
      have hlt : 1 / ((N : ℝ) + 1) * (P.card : ℝ) ^ (1 - ε) ≤ 1 := by
        rw [div_mul_eq_mul_div, one_mul, div_le_one₀ hcpos]
        linarith
      linarith
  · intro h ε hε
    rcases le_or_gt 1 ε with h1 | h1
    · filter_upwards [eventually_ge_atTop 2] with n hn P hPn
      obtain ⟨x, hx, y, hy, hxy⟩ := Finset.one_lt_card.mp (by omega : 1 < P.card)
      refine ⟨x, hx, ?_⟩
      have hB : ((P.image (fun z => dist z x)).card : ℝ) ≤ (distances P x).card + 1 := by
        exact_mod_cast image_card_le P x
      have h2 : (2 : ℝ) ≤ ((P.image (fun z => dist z x)).card : ℝ) := by
        have hsub : ({0, dist y x} : Finset ℝ) ⊆ P.image (fun z => dist z x) := by
          intro r hr
          rcases Finset.mem_insert.mp hr with rfl | hr
          · exact Finset.mem_image.mpr ⟨x, hx, dist_self x⟩
          · rw [Finset.mem_singleton.mp hr]
            exact Finset.mem_image.mpr ⟨y, hy, rfl⟩
        have hne : (0 : ℝ) ≠ dist y x := (dist_pos.mpr (fun h => hxy h.symm)).ne
        have hcard : ({0, dist y x} : Finset ℝ).card = 2 := Finset.card_pair_eq_two_iff.mpr hne
        have h2n : 2 ≤ (P.image (fun z => dist z x)).card :=
          hcard.symm.le.trans (Finset.card_le_card hsub)
        exact_mod_cast h2n
      have hp : (P.card : ℝ) ^ (1 - ε) ≤ 1 :=
        Real.rpow_le_one_of_one_le_of_nonpos (by exact_mod_cast (by omega : 1 ≤ P.card))
          (by linarith)
      linarith
    · obtain ⟨c, hc, hS⟩ := h (ε / 2) (half_pos hε)
      have hpow : Tendsto (fun n : ℕ => (n : ℝ) ^ (ε / 2)) atTop atTop :=
        (tendsto_rpow_atTop (half_pos hε)).comp tendsto_natCast_atTop_atTop
      filter_upwards [hpow.eventually_ge_atTop (2 / c), eventually_ge_atTop 1]
        with n hb hn1 P hPn
      have hne : P.Nonempty := Finset.card_pos.mp (by omega)
      obtain ⟨x, hx, hle⟩ := hS P hne
      refine ⟨x, hx, ?_⟩
      subst hPn
      have hc1 : (1 : ℝ) ≤ P.card := by exact_mod_cast hn1
      have hn0 : (0 : ℝ) < P.card := by linarith
      have hsplit : (P.card : ℝ) ^ (1 - ε / 2) =
          (P.card : ℝ) ^ (ε / 2) * (P.card : ℝ) ^ (1 - ε) := by
        rw [show (1 : ℝ) - ε / 2 = ε / 2 + (1 - ε) by ring, Real.rpow_add hn0]
      have hC : (1 : ℝ) ≤ (P.card : ℝ) ^ (1 - ε) := Real.one_le_rpow hc1 (by linarith)
      have hD : 2 ≤ c * (P.card : ℝ) ^ (ε / 2) := by
        rw [div_le_iff₀ hc] at hb
        linarith
      have hB : ((P.image (fun y => dist y x)).card : ℝ) ≤ (distances P x).card + 1 := by
        exact_mod_cast image_card_le P x
      have hE : 2 * (P.card : ℝ) ^ (1 - ε) ≤
          c * (P.card : ℝ) ^ (ε / 2) * (P.card : ℝ) ^ (1 - ε) :=
        mul_le_mul_of_nonneg_right hD (by linarith)
      rw [hsplit, ← mul_assoc] at hle
      linarith

end Grader604

#print axioms Grader604.card_distances_eq_ncard
#print axioms Grader604.target_iff_Q
#print axioms Grader604.distances_card_le
#print axioms Grader604.image_card_le
#print axioms Grader604.one_le_image_card
#print axioms Grader604.family_iff_perEps
