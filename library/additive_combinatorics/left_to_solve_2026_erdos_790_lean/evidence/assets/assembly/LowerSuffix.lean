

-- Plasma AI added this public name for the private lemma.
theorem Erdos790Short.lower (n : ℕ) (hn : 2 ≤ n) :
    (1 / 1024 : ℝ) * n / Real.log n ^ 2 ≤ Erdos790.l n :=
  Erdos790Short.l_lower_log_sq n hn

-- Plasma AI renamed OMA.solution from proofs/Erdos790.erdos_790.parts.ii.lean.
-- The private definitions and lemmas are shared with parts.iii.
theorem OMA.ratio : type_of% @Erdos790.erdos_790.parts.ii := by
  open Erdos790Short Filter in
  refine tendsto_atTop_mono' atTop ?_
    ((tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 1 / 4)).comp tendsto_natCast_atTop_atTop)
  have h := (isLittleO_log_rpow_atTop (by norm_num : (0 : ℝ) < 1 / 8)).bound
    (Real.sqrt_pos.2 (by norm_num : (0 : ℝ) < 1 / 1024))
  filter_upwards [tendsto_natCast_atTop_atTop.eventually h, eventually_ge_atTop 2] with n hn h2n
  have hnpos : (0 : ℝ) < n := Nat.cast_pos.2 (by omega)
  have hl : 0 < Real.log (n : ℝ) := Real.log_pos (by exact_mod_cast (by omega : 1 < n))
  rw [Real.norm_of_nonneg hl.le, Real.norm_of_nonneg (by positivity)] at hn
  have hsq : Real.log (n : ℝ) ^ 2 ≤ (1 / 1024 : ℝ) * (n : ℝ) ^ (1 / 4 : ℝ) := by
    calc Real.log (n : ℝ) ^ 2 ≤ (Real.sqrt (1 / 1024) * (n : ℝ) ^ (1 / 8 : ℝ)) ^ 2 := pow_le_pow_left₀ hl.le hn 2
      _ = (1 / 1024 : ℝ) * (n : ℝ) ^ (1 / 4 : ℝ) := by
        rw [mul_pow, Real.sq_sqrt (by norm_num), ← Real.rpow_natCast, ← Real.rpow_mul hnpos.le]; norm_num
  have h75 : (n : ℝ) ^ (3 / 4 : ℝ) ≤ Erdos790.l n := by
    refine le_trans ?_ (l_lower_log_sq n h2n)
    rw [le_div_iff₀ (by positivity)]
    calc (n : ℝ) ^ (3 / 4 : ℝ) * Real.log (n : ℝ) ^ 2
        ≤ (n : ℝ) ^ (3 / 4 : ℝ) * ((1 / 1024) * (n : ℝ) ^ (1 / 4 : ℝ)) := by gcongr
      _ = (1 / 1024) * ((n : ℝ) ^ (3 / 4 : ℝ) * (n : ℝ) ^ (1 / 4 : ℝ)) := by ring
      _ = (1 / 1024) * n := by rw [← Real.rpow_add hnpos]; norm_num
  simp only [Function.comp]
  rw [le_div_iff₀ (Real.sqrt_pos.2 hnpos), Real.sqrt_eq_rpow, ← Real.rpow_add hnpos]
  norm_num; exact h75

-- Plasma AI renamed OMA.solution from proofs/Erdos790.erdos_790.variants.near_linear.lean.
-- The private definitions and lemmas are shared with parts.iii.
theorem OMA.near_linear : type_of% @Erdos790.erdos_790.variants.near_linear := by
  open Erdos790Short Filter in
  intro ε hε
  have h := (isLittleO_log_rpow_atTop (half_pos hε)).bound
    (Real.sqrt_pos.2 (by norm_num : (0 : ℝ) < 1 / 1024))
  filter_upwards [tendsto_natCast_atTop_atTop.eventually h, eventually_ge_atTop 2] with n hn h2n
  have hnpos : (0 : ℝ) < n := Nat.cast_pos.2 (by omega)
  have hl : 0 < Real.log (n : ℝ) := Real.log_pos (by exact_mod_cast (by omega : 1 < n))
  rw [Real.norm_of_nonneg hl.le, Real.norm_of_nonneg (by positivity)] at hn
  have hsq : Real.log (n : ℝ) ^ 2 ≤ (1 / 1024 : ℝ) * (n : ℝ) ^ ε := by
    calc Real.log (n : ℝ) ^ 2 ≤ (Real.sqrt (1 / 1024) * (n : ℝ) ^ (ε / 2)) ^ 2 := pow_le_pow_left₀ hl.le hn 2
      _ = (1 / 1024 : ℝ) * (n : ℝ) ^ ε := by
        rw [mul_pow, Real.sq_sqrt (by norm_num), ← Real.rpow_natCast, ← Real.rpow_mul hnpos.le]; norm_num
  refine le_trans ?_ (l_lower_log_sq n h2n)
  rw [le_div_iff₀ (by positivity)]
  calc (n : ℝ) ^ (1 - ε) * Real.log (n : ℝ) ^ 2
      ≤ (n : ℝ) ^ (1 - ε) * ((1 / 1024) * (n : ℝ) ^ ε) := by gcongr
    _ = (1 / 1024) * ((n : ℝ) ^ (1 - ε) * (n : ℝ) ^ ε) := by ring
    _ = (1 / 1024) * n := by rw [← Real.rpow_add hnpos]; simp
