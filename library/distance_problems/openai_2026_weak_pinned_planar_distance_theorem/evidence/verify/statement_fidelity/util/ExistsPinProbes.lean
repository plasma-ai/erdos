import PinsChallenge

/-!
Probes of the statement of `OAI.WeakPinned.exists_pin_eventually` as `Challenge.lean`
(built as the module `PinsChallenge`) writes it. Each named theorem fixes the meaning of one
part of the statement: the distance on `Plane`, the set `distances P x`, the real power, the
eventual quantifier, the small and trivial cases, and the equivalence of the family over
`ε > 0` with the Statement's `≫ n^(1-o(1))`, counted as the Statement counts. The file imports
no module of the development; it reads the challenge's statement and definitions only.
-/

namespace Probe604

open Filter Topology OAI.WeakPinned

/-- The inner predicate of the target at size `n`, with exponent `1 - t`. -/
def Q (n : ℕ) (t : ℝ) : Prop :=
  ∀ P : Finset Plane, P.card = n →
    ∃ x ∈ P, (P.card : ℝ) ^ (1 - t) ≤ ((distances P x).card : ℝ)

/-- The challenge's statement, read through `Q`, is the same proposition. -/
theorem target_eq_Q (ε : ℝ) :
    (∀ᶠ n : ℕ in atTop, ∀ P : Finset Plane, P.card = n →
      ∃ x ∈ P, (P.card : ℝ) ^ (1-ε) ≤ ((distances P x).card : ℝ)) ↔
    ∀ᶠ n : ℕ in atTop, Q n ε :=
  Iff.rfl

/-! ## The distance on `Plane` -/

/-- The distance on `Plane` is the Euclidean distance of the two coordinates. -/
theorem plane_dist (x y : Plane) :
    dist x y = √((x 0 - y 0) ^ 2 + (x 1 - y 1) ^ 2) := by
  rw [EuclideanSpace.dist_eq, Fin.sum_univ_two, Real.dist_eq, Real.dist_eq, sq_abs, sq_abs]

/-- From `(0,0)` to `(1,1)` the distance on `Plane` is `√2`. -/
theorem plane_dist_diag : dist (!₂[0, 0] : Plane) !₂[1, 1] = √2 := by
  rw [plane_dist]
  norm_num

/-- On the plain function type `Fin 2 → ℝ` the same two points are at distance `1`
(the largest coordinate difference), so the two distances differ. -/
theorem sup_dist_diag : dist (![0, 0] : Fin 2 → ℝ) ![1, 1] = 1 := by
  apply le_antisymm
  · refine (dist_pi_le_iff zero_le_one).2 fun i => ?_
    fin_cases i <;> simp [Real.dist_eq]
  · have h := dist_le_pi_dist (![0, 0] : Fin 2 → ℝ) ![1, 1] 0
    simpa [Real.dist_eq] using h

theorem sqrt_two_ne_one : √(2 : ℝ) ≠ 1 := by
  intro h
  have := congrArg (· ^ 2) h
  norm_num at this

/-! ## The set `distances P x` -/

/-- `0` never belongs to `distances P x`. -/
theorem zero_not_mem_distances (P : Finset Plane) (x : Plane) : (0 : ℝ) ∉ distances P x := by
  intro h
  obtain ⟨y, hy, hy0⟩ := Finset.mem_image.mp h
  exact (Finset.mem_erase.mp hy).1 (dist_eq_zero.mp hy0)

/-- Membership in `distances P x`, unfolded to coordinates: the distances, by the challenge's
own definition and instance, are Euclidean distances to points of `P` other than `x`. -/
theorem mem_distances_iff (P : Finset Plane) (x : Plane) (r : ℝ) :
    r ∈ distances P x ↔ ∃ y ∈ P, y ≠ x ∧ √((y 0 - x 0) ^ 2 + (y 1 - x 1) ^ 2) = r := by
  simp only [distances, Finset.mem_image, Finset.mem_erase, plane_dist]
  constructor
  · rintro ⟨y, ⟨hyx, hy⟩, h⟩
    exact ⟨y, hy, hyx, h⟩
  · rintro ⟨y, hy, hyx, h⟩
    exact ⟨y, ⟨hyx, hy⟩, h⟩

/-- For `x ∈ P`, the Statement's count `#{d(x,y) : y ∈ P}` (with `y = x` allowed) is the
Lean count plus one. -/
theorem statement_count (P : Finset Plane) (x : Plane) (hx : x ∈ P) :
    (P.image (fun y => dist y x)).card = (distances P x).card + 1 := by
  have h : P.image (fun y => dist y x) = insert 0 (distances P x) := by
    ext r
    simp only [distances, Finset.mem_image, Finset.mem_insert, Finset.mem_erase]
    constructor
    · rintro ⟨y, hy, rfl⟩
      by_cases hyx : y = x
      · left
        simp [hyx]
      · right
        exact ⟨y, ⟨hyx, hy⟩, rfl⟩
    · rintro (rfl | ⟨y, ⟨_, hy⟩, rfl⟩)
      · exact ⟨x, hx, dist_self x⟩
      · exact ⟨y, hy, rfl⟩
  rw [h, Finset.card_insert_of_notMem (zero_not_mem_distances P x)]

/-- For `x ∉ P`, `distances P x` is the set of distances from `x` to all of `P`. -/
theorem distances_of_not_mem (P : Finset Plane) (x : Plane) (hx : x ∉ P) :
    distances P x = P.image (fun y => dist y x) := by
  simp [distances, Finset.erase_eq_of_notMem hx]

/-! ## The power -/

/-- The power is `Real.rpow`. -/
theorem power_is_rpow (n : ℕ) (ε : ℝ) : (n : ℝ) ^ (1 - ε) = Real.rpow n (1 - ε) := rfl

/-- For `n > 0` it is `exp ((1 - ε) log n)`. -/
theorem power_of_pos (n : ℕ) (hn : 0 < n) (ε : ℝ) :
    (n : ℝ) ^ (1 - ε) = Real.exp (Real.log n * (1 - ε)) :=
  Real.rpow_def_of_pos (by exact_mod_cast hn) _

/-! ## Quantifiers -/

/-- `∀ᶠ n in atTop` is a threshold `N`, chosen before the set. -/
theorem eventually_iff_threshold (ε : ℝ) :
    (∀ᶠ n : ℕ in atTop, Q n ε) ↔
      ∃ N : ℕ, ∀ P : Finset Plane, N ≤ P.card →
        ∃ x ∈ P, (P.card : ℝ) ^ (1 - ε) ≤ ((distances P x).card : ℝ) := by
  rw [eventually_atTop]
  constructor
  · rintro ⟨N, hN⟩
    exact ⟨N, fun P hP => hN P.card hP P rfl⟩
  · rintro ⟨N, hN⟩
    exact ⟨N, fun n hn P hP => hN P (hP ▸ hn)⟩

/-- Sets of every size exist, so no instance of the target is vacuous. -/
theorem sets_of_every_size (n : ℕ) : ∃ P : Finset Plane, P.card = n :=
  Finset.exists_card_eq n

/-- The inner predicate fails at `n = 0`. -/
theorem not_Q_zero (t : ℝ) : ¬ Q 0 t := by
  intro h
  obtain ⟨x, hx, _⟩ := h ∅ rfl
  simp at hx

/-- The inner predicate fails at `n = 1`, for every `t`. -/
theorem not_Q_one (t : ℝ) : ¬ Q 1 t := by
  intro h
  obtain ⟨x, hx, hle⟩ := h {0} rfl
  rw [Finset.mem_singleton] at hx
  subst hx
  have hd : distances ({0} : Finset Plane) 0 = ∅ := by simp [distances]
  rw [hd] at hle
  norm_num at hle

/-- For `ε ≥ 1` the target holds trivially, from `n = 2` on. -/
theorem trivial_of_one_le (ε : ℝ) (hε : 1 ≤ ε) : ∀ᶠ n : ℕ in atTop, Q n ε := by
  filter_upwards [eventually_ge_atTop 2] with n hn P hP
  obtain ⟨x, hx, y, hy, hxy⟩ := Finset.one_lt_card.mp (by omega : 1 < P.card)
  refine ⟨x, hx, ?_⟩
  have hd : (distances P x).Nonempty :=
    ⟨dist y x, Finset.mem_image.mpr ⟨y, Finset.mem_erase.mpr ⟨fun h => hxy h.symm, hy⟩, rfl⟩⟩
  have h1 : (1 : ℝ) ≤ (distances P x).card := by exact_mod_cast hd.card_pos
  have hp : (P.card : ℝ) ^ (1 - ε) ≤ 1 :=
    Real.rpow_le_one_of_one_le_of_nonpos (by exact_mod_cast (by omega : 1 ≤ P.card))
      (by linarith)
  linarith

/-- For `ε < 1` the required count `n^(1-ε)` tends to infinity. -/
theorem requirement_unbounded (ε : ℝ) (hε : ε < 1) :
    Tendsto (fun n : ℕ => (n : ℝ) ^ (1 - ε)) atTop atTop :=
  (tendsto_rpow_atTop (by linarith)).comp tendsto_natCast_atTop_atTop

/-! ## From the family over `ε` to `n^(1-o(1))` -/

theorem Q_mono {n : ℕ} {t t' : ℝ} (htt : t ≤ t') (h : Q n t) : Q n t' := by
  intro P hP
  obtain ⟨x, hx, hle⟩ := h P hP
  refine ⟨x, hx, le_trans ?_ hle⟩
  have h1 : (1 : ℝ) ≤ P.card := by exact_mod_cast Finset.card_pos.mpr ⟨x, hx⟩
  exact Real.rpow_le_rpow_of_exponent_le h1 (by linarith)

/-- The largest `k ≤ n` whose threshold `N k` is at most `n` (`0` when there is none). -/
def topIndex (N : ℕ → ℕ) (n : ℕ) : ℕ :=
  ((Finset.range (n + 1)).filter (fun k => N k ≤ n)).sup id

theorem topIndex_spec (N : ℕ → ℕ) (n : ℕ) (hn : N 0 ≤ n) : N (topIndex N n) ≤ n := by
  have hne : ((Finset.range (n + 1)).filter (fun k => N k ≤ n)).Nonempty :=
    ⟨0, Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), hn⟩⟩
  obtain ⟨k, hk, hkK⟩ := Finset.exists_mem_eq_sup _ hne id
  have hK : topIndex N n = k := hkK
  rw [hK]
  exact (Finset.mem_filter.mp hk).2

theorem le_topIndex (N : ℕ → ℕ) (b n : ℕ) (hb : b ≤ n) (hNb : N b ≤ n) :
    b ≤ topIndex N n :=
  Finset.le_sup (f := id)
    (Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le hb), hNb⟩)

/-- The family over all `ε > 0` is equivalent to one function `δ(n) → 0`, chosen
independently of the set, with a point of at least `n^(1-δ(n))` distances for all large `n`. -/
theorem family_iff_delta :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, Q n ε) ↔
      ∃ δ : ℕ → ℝ, Tendsto δ atTop (𝓝 0) ∧ ∀ᶠ n : ℕ in atTop, Q n (δ n) := by
  constructor
  · intro h
    have hN : ∀ k : ℕ, ∃ N : ℕ, ∀ n ≥ N, Q n (1 / ((k : ℝ) + 1)) := fun k =>
      eventually_atTop.mp (h _ (by positivity))
    choose N hN using hN
    refine ⟨fun n => 1 / ((topIndex N n : ℝ) + 1), ?_, ?_⟩
    · have hK : Tendsto (topIndex N) atTop atTop := by
        rw [tendsto_atTop_atTop]
        intro b
        exact ⟨max (N b) b, fun n hn =>
          le_topIndex N b n (le_of_max_le_right hn) (le_of_max_le_left hn)⟩
      exact tendsto_one_div_add_atTop_nhds_zero_nat.comp hK
    · filter_upwards [eventually_ge_atTop (N 0)] with n hn
      exact hN (topIndex N n) n (topIndex_spec N n hn)
  · rintro ⟨δ, hδ, hQ⟩ ε hε
    filter_upwards [hQ, hδ.eventually (gt_mem_nhds hε)] with n hn hlt
    exact Q_mono hlt.le hn

/-- The Statement's reading: a constant `c > 0` and a function `δ(n) → 0`, both independent
of the set, such that for all large `n` every `n`-point set has a point `x` with
`#{d(x,y) : y ∈ P} ≥ c n^(1-δ(n))`, where the count includes `y = x`. -/
def StatementQ1 : Prop :=
  ∃ c : ℝ, 0 < c ∧ ∃ δ : ℕ → ℝ, Tendsto δ atTop (𝓝 0) ∧
    ∀ᶠ n : ℕ in atTop, ∀ P : Finset Plane, P.card = n →
      ∃ x ∈ P, c * (P.card : ℝ) ^ (1 - δ n) ≤ ((P.image (fun y => dist y x)).card : ℝ)

/-- The family of targets over all `ε > 0` is exactly the Statement's first question in the
reading `StatementQ1`, the implied constant and the count of `y = x` included. -/
theorem family_iff_statementQ1 :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, Q n ε) ↔ StatementQ1 := by
  constructor
  · intro h
    obtain ⟨δ, hδ, hQ⟩ := family_iff_delta.mp h
    refine ⟨1, one_pos, δ, hδ, ?_⟩
    filter_upwards [hQ] with n hn P hP
    obtain ⟨x, hx, hle⟩ := hn P hP
    refine ⟨x, hx, ?_⟩
    rw [statement_count P x hx, one_mul]
    push_cast
    linarith
  · rintro ⟨c, hc, δ, hδ, hS⟩ ε hε
    rcases le_or_gt 1 ε with h1 | h1
    · exact trivial_of_one_le ε h1
    have hpow : Tendsto (fun n : ℕ => (n : ℝ) ^ (ε / 2)) atTop atTop :=
      (tendsto_rpow_atTop (by positivity)).comp tendsto_natCast_atTop_atTop
    filter_upwards [hS, hδ.eventually (gt_mem_nhds (half_pos hε)),
      hpow.eventually_ge_atTop (2 / c), eventually_ge_atTop 1] with n hn hlt hb hn1 P hP
    obtain ⟨x, hx, hle⟩ := hn P hP
    refine ⟨x, hx, ?_⟩
    rw [statement_count P x hx] at hle
    push_cast at hle
    subst hP
    have hc1 : (1 : ℝ) ≤ P.card := by exact_mod_cast hn1
    have hn0 : (0 : ℝ) < P.card := by linarith
    have hA : (P.card : ℝ) ^ (1 - ε / 2) ≤ (P.card : ℝ) ^ (1 - δ P.card) :=
      Real.rpow_le_rpow_of_exponent_le hc1 (by linarith)
    have hB : (P.card : ℝ) ^ (1 - ε / 2) =
        (P.card : ℝ) ^ (ε / 2) * (P.card : ℝ) ^ (1 - ε) := by
      rw [show (1 : ℝ) - ε / 2 = ε / 2 + (1 - ε) by ring, Real.rpow_add hn0]
    have hC : (1 : ℝ) ≤ (P.card : ℝ) ^ (1 - ε) := Real.one_le_rpow hc1 (by linarith)
    have hD : 2 ≤ c * (P.card : ℝ) ^ (ε / 2) := by
      rw [div_le_iff₀ hc] at hb
      linarith
    have h1' : c * (P.card : ℝ) ^ (1 - ε / 2) ≤ c * (P.card : ℝ) ^ (1 - δ P.card) :=
      mul_le_mul_of_nonneg_left hA hc.le
    have h2 : 2 * (P.card : ℝ) ^ (1 - ε) ≤
        c * (P.card : ℝ) ^ (ε / 2) * (P.card : ℝ) ^ (1 - ε) :=
      mul_le_mul_of_nonneg_right hD (by linarith)
    rw [hB] at h1'
    nlinarith

end Probe604

#print axioms Probe604.target_eq_Q
#print axioms Probe604.plane_dist
#print axioms Probe604.plane_dist_diag
#print axioms Probe604.sup_dist_diag
#print axioms Probe604.mem_distances_iff
#print axioms Probe604.statement_count
#print axioms Probe604.distances_of_not_mem
#print axioms Probe604.power_is_rpow
#print axioms Probe604.eventually_iff_threshold
#print axioms Probe604.not_Q_one
#print axioms Probe604.trivial_of_one_le
#print axioms Probe604.requirement_unbounded
#print axioms Probe604.family_iff_delta
#print axioms Probe604.family_iff_statementQ1
