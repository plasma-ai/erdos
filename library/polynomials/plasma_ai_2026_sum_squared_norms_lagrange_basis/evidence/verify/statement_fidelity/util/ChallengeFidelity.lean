import Challenge

/-!
# Statement-fidelity checks of the Problem 1131 targets in `Challenge.lean`

The command `#dump_targets` prints, for the three definitions and the five
target theorems of `Challenge.lean`, the module that declares each one, its type
and, for a definition, its value, all under `pp.all`, and then every constant
those terms mention that is not declared in a `Mathlib`, `Init`, `Std` or `Lean`
module, with its module. `SolutionStatements.lean` prints the same for the
environment of `Solution.lean`, so that the two outputs can be compared line by
line.

The theorems below fix the meaning of the definitions and the bound shapes:

* `minI_isGLB`: for every `n`, `minI n` is the greatest lower bound of the set
  of values, not a default value of `sInf`.
* `bounds_iff_tendsto` and `littleO_form_iff`: for any sequence and constant,
  the two-sided bound shape of `minI_upper_bound` and `minI_lower_bound`, the
  limit shape of `erdos_1131`, and the form `2 - (c + o(1))/n` are equivalent.
* `bound_targets_iff`: the conjunction of the declared types of
  `minI_upper_bound` and `minI_lower_bound` is equivalent to the declared type
  of `erdos_1131`.
-/

open Lean Elab Command Meta

elab "#dump_targets" : command => do
  let names : List Name :=
    [`Erdos1131.nodeSets, `Erdos1131.lagrangeIntegral, `Erdos1131.minI,
      `Erdos1131.erdos_1131, `Erdos1131.minI_upper_bound,
      `Erdos1131.minI_lower_bound, `Erdos1131.not_tendsto_one,
      `Erdos1131.lagrangeIntegral_explicit_lower_bound]
  let env ← getEnv
  let modOf (n : Name) : Name :=
    match env.getModuleIdxFor? n with
    | some idx => env.header.moduleNames[idx.toNat]!
    | none => `this_file
  for n in names do
    match env.find? n with
    | none => IO.println s!"MISSING {n}"
    | some ci =>
      IO.println s!"== {n}"
      IO.println s!"module: {modOf n}"
      let ty ← liftTermElabM <| ppExpr ci.type
      IO.println s!"type: {ty.pretty 1000000}"
      let mut consts := ci.type.getUsedConstants
      if let .defnInfo d := ci then
        let v ← liftTermElabM <| ppExpr d.value
        IO.println s!"value: {v.pretty 1000000}"
        consts := consts ++ d.value.getUsedConstants
      for c in consts.toList.eraseDups do
        let root := (modOf c).getRoot
        unless root == `Mathlib || root == `Init || root == `Std || root == `Lean do
          IO.println s!"constant: {c} from module {modOf c}"

set_option pp.all true in
#dump_targets

namespace Erdos1131.FidelityPins

open Erdos1131 Filter Topology

/-- Every value of the integral is nonnegative. -/
theorem lagrangeIntegral_nonneg {n : ℕ} (x : Fin n → ℝ) : 0 ≤ lagrangeIntegral x := by
  unfold lagrangeIntegral
  exact intervalIntegral.integral_nonneg (by norm_num)
    (fun t _ => Finset.sum_nonneg (fun k _ => sq_nonneg _))

/-- Every `n` has a node set, `k ↦ 1/(k+1)`. -/
theorem nodeSets_nonempty (n : ℕ) : (nodeSets n).Nonempty := by
  refine ⟨fun k : Fin n => 1 / (((k : ℕ) : ℝ) + 1), ?_⟩
  simp only [nodeSets, Set.mem_ofPred_eq, Set.mem_Icc]
  refine ⟨?_, fun k => ?_⟩
  · intro a b h
    simp only [one_div] at h
    have h' : ((a : ℕ) : ℝ) + 1 = ((b : ℕ) : ℝ) + 1 := inv_injective h
    have h'' : ((a : ℕ) : ℝ) = ((b : ℕ) : ℝ) := by linarith
    exact Fin.ext (by exact_mod_cast h'')
  · have hk : (0 : ℝ) < ((k : ℕ) : ℝ) + 1 := by positivity
    have h1 : (1 : ℝ) ≤ ((k : ℕ) : ℝ) + 1 := by
      have := Nat.cast_nonneg (α := ℝ) (k : ℕ)
      linarith
    refine ⟨?_, ?_⟩
    · have : (0 : ℝ) < 1 / (((k : ℕ) : ℝ) + 1) := by positivity
      linarith
    · rw [div_le_one hk]
      exact h1

/-- `minI n` is the greatest lower bound of the values of the integral, for every
`n`: the set is nonempty and bounded below by `0`. -/
theorem minI_isGLB (n : ℕ) : IsGLB (lagrangeIntegral '' nodeSets n) (minI n) :=
  Real.isGLB_sInf ((nodeSets_nonempty n).image _)
    ⟨0, by
      rintro _ ⟨x, -, rfl⟩
      exact lagrangeIntegral_nonneg x⟩

/-- For any sequence `f` and constant `c`, the two eventual bounds for every
`ε > 0` hold together exactly when `n (2 - f n) → c`. -/
theorem bounds_iff_tendsto (f : ℕ → ℝ) (c : ℝ) :
    ((∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → f n ≤ 2 - (c - ε) / n) ∧
      (∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → 2 - (c + ε) / n ≤ f n)) ↔
      Tendsto (fun n : ℕ => (n : ℝ) * (2 - f n)) atTop (𝓝 c) := by
  rw [Metric.tendsto_atTop]
  constructor
  · rintro ⟨hu, hl⟩ ε hε
    obtain ⟨N₁, hN₁⟩ := hu (ε / 2) (by positivity)
    obtain ⟨N₂, hN₂⟩ := hl (ε / 2) (by positivity)
    refine ⟨max (max N₁ N₂) 1, fun n hn => ?_⟩
    have hn₁ : N₁ ≤ n := le_trans (le_trans (le_max_left _ _) (le_max_left _ _)) hn
    have hn₂ : N₂ ≤ n := le_trans (le_trans (le_max_right _ _) (le_max_left _ _)) hn
    have hn₃ : 1 ≤ n := le_trans (le_max_right _ _) hn
    have hn₀ : (0 : ℝ) < n := Nat.cast_pos.mpr (Nat.lt_of_lt_of_le Nat.zero_lt_one hn₃)
    have k₁ : (c - ε / 2) / n ≤ 2 - f n := by linarith [hN₁ n hn₁]
    have k₂ : 2 - f n ≤ (c + ε / 2) / n := by linarith [hN₂ n hn₂]
    rw [div_le_iff₀ hn₀] at k₁
    rw [le_div_iff₀ hn₀] at k₂
    rw [Real.dist_eq, abs_lt]
    constructor
    · linarith [mul_comm (2 - f n) (n : ℝ)]
    · linarith [mul_comm (2 - f n) (n : ℝ)]
  · intro h
    constructor
    · intro ε hε
      obtain ⟨N, hN⟩ := h ε hε
      refine ⟨max N 1, fun n hn => ?_⟩
      have hn₃ : 1 ≤ n := le_trans (le_max_right _ _) hn
      have hn₀ : (0 : ℝ) < n := Nat.cast_pos.mpr (Nat.lt_of_lt_of_le Nat.zero_lt_one hn₃)
      have hd := hN n (le_trans (le_max_left _ _) hn)
      rw [Real.dist_eq, abs_lt] at hd
      have k : (c - ε) / n ≤ 2 - f n := by
        rw [div_le_iff₀ hn₀]
        linarith [mul_comm (2 - f n) (n : ℝ)]
      linarith
    · intro ε hε
      obtain ⟨N, hN⟩ := h ε hε
      refine ⟨max N 1, fun n hn => ?_⟩
      have hn₃ : 1 ≤ n := le_trans (le_max_right _ _) hn
      have hn₀ : (0 : ℝ) < n := Nat.cast_pos.mpr (Nat.lt_of_lt_of_le Nat.zero_lt_one hn₃)
      have hd := hN n (le_trans (le_max_left _ _) hn)
      rw [Real.dist_eq, abs_lt] at hd
      have k : 2 - f n ≤ (c + ε) / n := by
        rw [le_div_iff₀ hn₀]
        linarith [mul_comm (2 - f n) (n : ℝ)]
      linarith

/-- For any sequence `f` and constant `c`, `f n = 2 - (c + o(1))/n` for `n ≥ 1`
exactly when `n (2 - f n) → c`. With `c = 1` this is the problem's asymptotic;
with `c` the claim's constant it is `f n = 2 - c/n + o(1/n)`. -/
theorem littleO_form_iff (f : ℕ → ℝ) (c : ℝ) :
    (∃ g : ℕ → ℝ, Tendsto g atTop (𝓝 0) ∧ ∀ n : ℕ, 1 ≤ n → f n = 2 - (c + g n) / n) ↔
      Tendsto (fun n : ℕ => (n : ℝ) * (2 - f n)) atTop (𝓝 c) := by
  constructor
  · rintro ⟨g, hg, hfg⟩
    have h1 : Tendsto (fun n => c + g n) atTop (𝓝 c) := by
      have := (tendsto_const_nhds : Tendsto (fun _ : ℕ => c) atTop (𝓝 c)).add hg
      simpa using this
    refine h1.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with n hn
    have hn₀ : (n : ℝ) ≠ 0 :=
      (Nat.cast_pos.mpr (Nat.lt_of_lt_of_le Nat.zero_lt_one hn)).ne'
    rw [hfg n hn, sub_sub_cancel, mul_comm, div_mul_cancel₀ _ hn₀]
  · intro h
    refine ⟨fun n => (n : ℝ) * (2 - f n) - c, ?_, fun n hn => ?_⟩
    · simpa using h.sub_const c
    · have hn₀ : (n : ℝ) ≠ 0 :=
        (Nat.cast_pos.mpr (Nat.lt_of_lt_of_le Nat.zero_lt_one hn)).ne'
      show f n = 2 - (c + ((n : ℝ) * (2 - f n) - c)) / n
      rw [show c + ((n : ℝ) * (2 - f n) - c) = (n : ℝ) * (2 - f n) by ring,
        mul_div_cancel_left₀ _ hn₀, sub_sub_cancel]

/-- The conjunction of the declared types of `minI_upper_bound` and
`minI_lower_bound` is equivalent to the declared type of `erdos_1131`. -/
theorem bound_targets_iff :
    (type_of% @Erdos1131.minI_upper_bound ∧ type_of% @Erdos1131.minI_lower_bound) ↔
      type_of% @Erdos1131.erdos_1131 :=
  bounds_iff_tendsto minI _

end Erdos1131.FidelityPins
