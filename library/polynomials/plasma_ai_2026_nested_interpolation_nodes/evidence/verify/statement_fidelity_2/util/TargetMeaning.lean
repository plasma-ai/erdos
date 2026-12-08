import Erdos1132.SecondQuestionChallenge
import Mathlib.Data.Fin.Tuple.Sort

/-!
# What the second-question target says, unfolded

Support file of a statement-fidelity review. It imports the corpus statement file
`Erdos1132/SecondQuestionChallenge.lean` from the built tree and proves facts about the
definitions that its target `Erdos1132.nested_sharp_limsup` uses. It never uses the target's
proof: the one place that names the target, `target_iff_unfolded`, reads only its type
(through `type_of%`), and `#print axioms` at the end shows that no theorem here depends on
`sorryAx`.

Sections:

1. `Erdos1132.lebesgue` is the textbook Lebesgue function of the row.
2. Reordering a row does not change it, and every injective row has a strictly increasing
   reordering (the rows of a triangular array in the claim's sense).
3. The quotient by `Real.log n`: rows `0` and `1`, and the tail.
4. The limit superior in `EReal`.
5. The measure and "almost every".
6. The whole target, unfolded into textbook terms.
7. The hypotheses can be met; "almost every" cannot become "every"; the order of the
   quantifiers cannot be swapped.
-/

open Filter MeasureTheory Finset

namespace E1132Q2Review

/-! ## 1. The Lebesgue function is the textbook sum -/

/-- `lebesgue v t` is the sum over `k` of `|∏_{i ≠ k} (t - v i) / ∏_{i ≠ k} (v k - v i)|`,
with Lean's division (which sends a zero denominator to `0`). For distinct nodes no
denominator is zero (`denominator_ne_zero`), so this is the Statement's `L_n(t)` for the row. -/
theorem lebesgue_eq_formula {n : ℕ} (v : Fin n → ℝ) (t : ℝ) :
    Erdos1132.lebesgue v t =
      ∑ k : Fin n, |(∏ i ∈ univ.erase k, (t - v i)) / (∏ i ∈ univ.erase k, (v k - v i))| := by
  unfold Erdos1132.lebesgue Lagrange.basis Lagrange.basisDivisor
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Polynomial.eval_prod]
  simp only [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_sub, Polynomial.eval_X]
  rw [Finset.prod_mul_distrib, Finset.prod_inv_distrib, div_eq_mul_inv, mul_comm]

/-- No denominator vanishes when the row is injective. -/
theorem denominator_ne_zero {n : ℕ} (v : Fin n → ℝ) (hv : Function.Injective v) (k : Fin n) :
    (∏ i ∈ univ.erase k, (v k - v i)) ≠ 0 := by
  rw [Finset.prod_ne_zero_iff]
  intro i hi
  exact sub_ne_zero.mpr fun h => (Finset.ne_of_mem_erase hi) (hv h).symm

/-- A computed value: nodes `0, 1/2` and `t = -1` give
`|(-1 - 1/2) / (0 - 1/2)| + |(-1 - 0) / (1/2 - 0)| = 3 + 2 = 5`. Without the absolute values
the sum would be `3 - 2 = 1`. -/
theorem lebesgue_example : Erdos1132.lebesgue (![0, 1 / 2] : Fin 2 → ℝ) (-1) = 5 := by
  rw [lebesgue_eq_formula, Fin.sum_univ_two]
  have h0 : (univ.erase (0 : Fin 2)) = {1} := by decide
  have h1 : (univ.erase (1 : Fin 2)) = {0} := by decide
  rw [h0, h1]
  norm_num

/-- The empty row has Lebesgue function `0` (an empty sum). -/
theorem lebesgue_row_zero (v : Fin 0 → ℝ) (t : ℝ) : Erdos1132.lebesgue v t = 0 := by
  simp [Erdos1132.lebesgue]

/-- A one-node row has Lebesgue function `1` (an empty product). -/
theorem lebesgue_row_one (v : Fin 1 → ℝ) (t : ℝ) : Erdos1132.lebesgue v t = 1 := by
  rw [lebesgue_eq_formula]
  simp

/-- At a node of an injective row, the Lebesgue function is `1`. -/
theorem lebesgue_at_node {n : ℕ} (v : Fin n → ℝ) (hv : Function.Injective v) (k : Fin n) :
    Erdos1132.lebesgue v (v k) = 1 := by
  unfold Erdos1132.lebesgue
  rw [Finset.sum_eq_single k]
  · rw [Lagrange.eval_basis_self hv.injOn (mem_univ k), abs_one]
  · intro i _ hik
    rw [Lagrange.eval_basis_of_ne hik (mem_univ k), abs_zero]
  · intro h
    exact absurd (mem_univ k) h

/-! ## 2. Reordering a row, and the sorted rows of a triangular array -/

/-- Reindexing a product over `univ.erase k` by a permutation. -/
theorem prod_erase_perm {n : ℕ} (σ : Equiv.Perm (Fin n)) (k : Fin n) (f : Fin n → ℝ) :
    ∏ i ∈ univ.erase k, f (σ i) = ∏ i ∈ univ.erase (σ k), f i := by
  apply Finset.prod_nbij' σ σ.symm
  · intro a ha
    simp only [mem_erase, mem_univ, and_true, ne_eq] at ha ⊢
    exact fun h => ha (σ.injective h)
  · intro a ha
    simp only [mem_erase, mem_univ, and_true, ne_eq] at ha ⊢
    intro h
    apply ha
    rw [← h, Equiv.apply_symm_apply]
  · intro a _
    simp
  · intro a _
    simp
  · intro a _
    rfl

/-- The Lebesgue function does not depend on the order of the nodes in a row. -/
theorem lebesgue_perm {n : ℕ} (v : Fin n → ℝ) (σ : Equiv.Perm (Fin n)) (t : ℝ) :
    Erdos1132.lebesgue (v ∘ σ) t = Erdos1132.lebesgue v t := by
  rw [lebesgue_eq_formula, lebesgue_eq_formula]
  symm
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun k _ => ?_
  simp only [Function.comp_apply]
  rw [prod_erase_perm σ k (fun i => t - v i), prod_erase_perm σ k (fun i => v (σ k) - v i)]

/-- Every injective row has a strictly increasing reordering `x_{1,n} < ⋯ < x_{n,n}` with the
same Lebesgue function. Applied to the prefix rows of one injective sequence, this gives a
triangular array of distinct nodes in the claim's sense whose `λ_n` is the target's `L_n`. -/
theorem sorted_row {n : ℕ} (v : Fin n → ℝ) (hv : Function.Injective v) :
    ∃ σ : Equiv.Perm (Fin n), StrictMono (v ∘ σ) ∧
      ∀ t, Erdos1132.lebesgue (v ∘ σ) t = Erdos1132.lebesgue v t := by
  refine ⟨Tuple.sort v, ?_, fun t => lebesgue_perm v _ t⟩
  exact (Tuple.monotone_sort v).strictMono_of_injective (hv.comp (Tuple.sort v).injective)

/-! ## 3. The quotient and the logarithm -/

/-- Rows `0` and `1` give the quotient `0`, because `Real.log 0 = Real.log 1 = 0` and
Lean's real division by zero gives `0`. -/
theorem quotient_rows_zero_one (nodes : ℕ → ℝ) (x : ℝ) (n : ℕ) (hn : n ≤ 1) :
    Erdos1132.lebesgue (fun i : Fin n => nodes i.val) x / Real.log (n : ℝ) = 0 := by
  interval_cases n <;> simp

/-- From row `2` on, the logarithm is positive, so the quotient is ordinary division. -/
theorem log_pos_of_two_le (n : ℕ) (hn : 2 ≤ n) : 0 < Real.log (n : ℝ) :=
  Real.log_pos (by exact_mod_cast hn)

/-- `Real.log` is the natural logarithm: it inverts `Real.exp`. -/
theorem log_is_natural (y : ℝ) : Real.log (Real.exp y) = y := Real.log_exp y

/-- `Real.pi` is π: `π / 2` is a zero of the cosine and `2 ≤ π ≤ 4`, which leaves only π. -/
theorem pi_checks : Real.cos (Real.pi / 2) = 0 ∧ 2 ≤ Real.pi ∧ Real.pi ≤ 4 :=
  ⟨Real.cos_pi_div_two, Real.two_le_pi, Real.pi_le_four⟩

/-! ## 4. The limit superior in `EReal` -/

/-- The limsup in `EReal` is `inf_N sup_{n ≥ N}`, the extended-real limsup. -/
theorem limsup_eq_inf_sup (u : ℕ → EReal) : limsup u atTop = ⨅ N : ℕ, ⨆ n ≥ N, u n :=
  limsup_eq_iInf_iSup_of_nat

/-- The limsup depends only on the tail from row `2`. -/
theorem limsup_tail (u : ℕ → EReal) : limsup u atTop = limsup (fun n => u (n + 2)) atTop :=
  (limsup_nat_add u 2).symm

/-- An unbounded real sequence has limsup `⊤` in `EReal` (no junk value). -/
theorem limsup_natCast : limsup (fun n : ℕ => ((n : ℝ) : EReal)) atTop = ⊤ := by
  apply Tendsto.limsup_eq
  rw [EReal.tendsto_nhds_top_iff_real]
  intro y
  filter_upwards [tendsto_natCast_atTop_atTop.eventually_gt_atTop y] with n hn
  exact_mod_cast hn

/-- The conclusion's inequality is not automatic: it fails for the zero sequence. -/
theorem not_le_limsup_zero :
    ¬ (((2 / Real.pi : ℝ) : EReal) ≤ limsup (fun _ : ℕ => ((0 : ℝ) : EReal)) atTop) := by
  rw [limsup_const]
  norm_cast
  rw [not_le]
  positivity

/-! ## 5. The measure and "almost every" -/

/-- `volume` on `ℝ` is the Lebesgue measure: the Stieltjes measure of the identity. -/
theorem volume_is_lebesgue : (volume : Measure ℝ) = StieltjesFunction.id.measure :=
  Real.volume_eq_stieltjes_id

/-- The interval `(-1, 1)` has volume `2`. -/
theorem volume_Ioo_neg_one_one : volume (Set.Ioo (-1 : ℝ) 1) = 2 := by
  rw [Real.volume_Ioo]
  norm_num

/-- "For `volume.restrict (Ioo (-1) 1)`-almost every `x`, `P x`" means: the points of `(-1, 1)`
where `P` fails form a Lebesgue-null set. -/
theorem ae_restrict_Ioo_iff (P : ℝ → Prop) :
    (∀ᵐ x ∂volume.restrict (Set.Ioo (-1 : ℝ) 1), P x) ↔
      volume ({x | ¬ P x} ∩ Set.Ioo (-1 : ℝ) 1) = 0 := by
  rw [ae_iff, Measure.restrict_apply' measurableSet_Ioo]

/-- The same clause as an implication under Lebesgue measure on all of `ℝ`. -/
theorem ae_restrict_Ioo_iff' (P : ℝ → Prop) :
    (∀ᵐ x ∂volume.restrict (Set.Ioo (-1 : ℝ) 1), P x) ↔
      ∀ᵐ x ∂(volume : Measure ℝ), x ∈ Set.Ioo (-1 : ℝ) 1 → P x :=
  ae_restrict_iff' measurableSet_Ioo

/-! ## 6. The whole target, unfolded -/

/-- The type of the corpus target is equivalent to this statement in textbook terms: for every
injective sequence in `[-1, 1]`, the set of `x ∈ (-1, 1)` at which
`2/π ≤ inf_N sup_{n ≥ N} L_n(x) / log n` fails has Lebesgue measure zero, where `L_n(x)` is the
sum over the first `n` nodes of `|∏_{i ≠ k} (x - x_i) / ∏_{i ≠ k} (x_k - x_i)|`. -/
theorem target_iff_unfolded :
    type_of% @Erdos1132.nested_sharp_limsup ↔
    ∀ (nodes : ℕ → ℝ), Function.Injective nodes → (∀ i, -1 ≤ nodes i ∧ nodes i ≤ 1) →
      volume ({x : ℝ | ¬ (((2 / Real.pi : ℝ) : EReal) ≤
          ⨅ N : ℕ, ⨆ n ≥ N,
            (((∑ k : Fin n, |(∏ i ∈ univ.erase k, (x - nodes i.val)) /
                (∏ i ∈ univ.erase k, (nodes k.val - nodes i.val))|) / Real.log (n : ℝ) : ℝ) :
              EReal))}
        ∩ Set.Ioo (-1 : ℝ) 1) = 0 := by
  simp only [ae_iff, Measure.restrict_apply' measurableSet_Ioo, limsup_eq_iInf_iSup_of_nat,
    lebesgue_eq_formula, Set.mem_Icc]

/-! ## 7. Content checks -/

/-- A sample sequence: `x_i = 1 / (i + 2)`. -/
noncomputable def sampleNodes (i : ℕ) : ℝ := 1 / ((i : ℝ) + 2)

theorem sampleNodes_injective : Function.Injective sampleNodes := by
  intro i j h
  unfold sampleNodes at h
  have hi : (0 : ℝ) < (i : ℝ) + 2 := by positivity
  have hj : (0 : ℝ) < (j : ℝ) + 2 := by positivity
  rw [div_eq_div_iff hi.ne' hj.ne'] at h
  exact_mod_cast (by linarith : (i : ℝ) = j)

theorem sampleNodes_mem (i : ℕ) : sampleNodes i ∈ Set.Icc (-1 : ℝ) 1 := by
  unfold sampleNodes
  have hi : (2 : ℝ) ≤ (i : ℝ) + 2 := by
    have : (0 : ℝ) ≤ i := Nat.cast_nonneg i
    linarith
  constructor
  · have : (0 : ℝ) ≤ 1 / ((i : ℝ) + 2) := by positivity
    linarith
  · rw [div_le_one (by linarith)]
    linarith

/-- The hypotheses of the target can be met. -/
theorem hypotheses_satisfiable :
    ∃ nodes : ℕ → ℝ, Function.Injective nodes ∧ ∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1 :=
  ⟨sampleNodes, sampleNodes_injective, sampleNodes_mem⟩

/-- At a node `x = nodes k`, the quotient is `1 / log n` for every `n > k`, so the limsup is
`0`. The exceptional set therefore always contains the nodes. -/
theorem limsup_at_node (nodes : ℕ → ℝ) (hd : Function.Injective nodes) (k : ℕ) :
    limsup (fun n : ℕ =>
      ((Erdos1132.lebesgue (fun i : Fin n => nodes i.val) (nodes k) / Real.log (n : ℝ) : ℝ) :
        EReal)) atTop = 0 := by
  have hrow : ∀ n : ℕ, Function.Injective (fun i : Fin n => nodes i.val) :=
    fun n => hd.comp Fin.val_injective
  have heq : (fun n : ℕ => ((1 / Real.log (n : ℝ) : ℝ) : EReal)) =ᶠ[atTop]
      (fun n : ℕ =>
        ((Erdos1132.lebesgue (fun i : Fin n => nodes i.val) (nodes k) / Real.log (n : ℝ) : ℝ) :
          EReal)) := by
    filter_upwards [eventually_gt_atTop k] with n hn
    have := lebesgue_at_node (fun i : Fin n => nodes i.val) (hrow n) ⟨k, hn⟩
    simp only at this
    rw [this]
  have hlim : Tendsto (fun n : ℕ => 1 / Real.log (n : ℝ)) atTop (nhds 0) := by
    simp only [one_div]
    exact (Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop).inv_tendsto_atTop
  have hlimE : Tendsto (fun n : ℕ => ((1 / Real.log (n : ℝ) : ℝ) : EReal)) atTop
      (nhds ((0 : ℝ) : EReal)) :=
    (continuous_coe_real_ereal.tendsto 0).comp hlim
  rw [EReal.coe_zero] at hlimE
  exact (hlimE.congr' heq).limsup_eq

/-- The target with "every `x ∈ (-1, 1)`" in place of "almost every" is false for the sample
sequence: the node `1/2` is a point where the limsup is `0`. -/
theorem every_point_version_fails :
    ¬ ∀ x ∈ Set.Ioo (-1 : ℝ) 1,
      ((2 / Real.pi : ℝ) : EReal) ≤
        limsup (fun n : ℕ =>
          ((Erdos1132.lebesgue (fun i : Fin n => sampleNodes i.val) x / Real.log (n : ℝ) : ℝ) :
            EReal)) atTop := by
  intro h
  have hx : sampleNodes 0 ∈ Set.Ioo (-1 : ℝ) 1 := by
    unfold sampleNodes
    constructor <;> norm_num
  have := h _ hx
  rw [limsup_at_node sampleNodes sampleNodes_injective 0] at this
  have hpos : (0 : ℝ) < 2 / Real.pi := by positivity
  have : (2 / Real.pi : ℝ) ≤ 0 := by exact_mod_cast this
  linarith

/-- Every point `x ∈ (-1, 1)` is the first node of some admissible sequence, at which the
limsup is `0`. So no point satisfies the conclusion for every sequence, and the quantifiers
"for every sequence" and "for almost every `x`" cannot be swapped. -/
theorem swapped_order_fails (x : ℝ) (hx : x ∈ Set.Ioo (-1 : ℝ) 1) :
    ∃ nodes : ℕ → ℝ, Function.Injective nodes ∧ (∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1) ∧
      limsup (fun n : ℕ =>
        ((Erdos1132.lebesgue (fun i : Fin n => nodes i.val) x / Real.log (n : ℝ) : ℝ) :
          EReal)) atTop = 0 := by
  obtain ⟨hx1, hx2⟩ := hx
  have hpos : (0 : ℝ) < 1 - x := by linarith
  let nodes : ℕ → ℝ := fun i => x + (1 - x) * ((i : ℝ) / ((i : ℝ) + 1))
  have hinj : Function.Injective nodes := by
    intro i j h
    simp only [nodes, add_right_inj] at h
    have h' := mul_left_cancel₀ hpos.ne' h
    have hi : (0 : ℝ) < (i : ℝ) + 1 := by positivity
    have hj : (0 : ℝ) < (j : ℝ) + 1 := by positivity
    rw [div_eq_div_iff hi.ne' hj.ne'] at h'
    exact_mod_cast (by linarith : (i : ℝ) = j)
  have hmem : ∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1 := by
    intro i
    have hi : (0 : ℝ) < (i : ℝ) + 1 := by positivity
    have hs0 : (0 : ℝ) ≤ (i : ℝ) / ((i : ℝ) + 1) := by positivity
    have hs1 : (i : ℝ) / ((i : ℝ) + 1) ≤ 1 := by
      rw [div_le_one hi]
      linarith
    constructor
    · have : (0 : ℝ) ≤ (1 - x) * ((i : ℝ) / ((i : ℝ) + 1)) := mul_nonneg hpos.le hs0
      simp only [nodes]
      linarith
    · have : (1 - x) * ((i : ℝ) / ((i : ℝ) + 1)) ≤ (1 - x) * 1 :=
        mul_le_mul_of_nonneg_left hs1 hpos.le
      simp only [nodes]
      linarith
  have h0 : nodes 0 = x := by simp [nodes]
  refine ⟨nodes, hinj, hmem, ?_⟩
  have := limsup_at_node nodes hinj 0
  rwa [h0] at this

end E1132Q2Review

#print axioms E1132Q2Review.target_iff_unfolded
#print axioms E1132Q2Review.sorted_row
#print axioms E1132Q2Review.every_point_version_fails
#print axioms E1132Q2Review.swapped_order_fails
