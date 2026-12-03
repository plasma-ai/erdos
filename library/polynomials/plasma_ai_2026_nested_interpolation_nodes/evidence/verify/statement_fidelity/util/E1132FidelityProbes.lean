import Solution
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Topology.Baire.Lemmas
import Mathlib.Topology.Baire.LocallyCompactRegular
import Mathlib.Data.EReal.Basic
import Mathlib.Order.LiminfLimsup

/-!
# Statement-fidelity probes for the Problem 1132 target

Independent checks written by the statement-fidelity reviewer. They import the
external development's `Solution` module (which brings in its own statement module
`Erdos1132.Statement`) and test what the target of `Challenge.lean` means.

* `lebesgue` and `challenge_target` copy the definition and the theorem statement of
  `Challenge.lean` word for word, in the namespace `Probe`, and check that the
  development's proved theorem has exactly that type.
* `challenge_target_subspace` writes the topology of the residual filter out as the
  subspace topology induced from `ℝ`.
* `lebesgue_eq_product_formula` unfolds `lebesgue` to the explicit Lagrange product
  formula of the problem's Statement; `lebesgue_row_zero` and `lebesgue_row_one`
  record the values at the rows `n = 0` and `n = 1`.
* `tail_unbounded_iff_limsup_eq_top` shows that the target's predicate on a point is
  exactly `limsup = +∞` in the extended reals.
* `residual_neBot` shows that the residual filter of `(-1, 1)` is not the bottom
  filter, so the target is not vacuous; `hypotheses_satisfiable` exhibits a sequence
  meeting the hypotheses.
* `formulation_first_question_of_target` derives the Formulation's reading of the
  first question (one absolute constant, here `0`, for every sequence) from the
  target's statement alone, and `formulation_first_question` instantiates it.
-/

open Filter Set

namespace Probe

/-- `Challenge.lean`'s definition, copied word for word. -/
noncomputable def lebesgue {n : ℕ} (nodes : Fin n → ℝ) (t : ℝ) : ℝ :=
  ∑ i : Fin n, |(Lagrange.basis Finset.univ nodes i).eval t|

/-- The copy is definitionally the definition of the development's statement module. -/
theorem lebesgue_eq_statement_module : @lebesgue = @Erdos1132.lebesgue := rfl

/-- `Challenge.lean`'s target, copied word for word, is what `Solution.lean` proves. -/
theorem challenge_target (nodes : ℕ → ℝ) (hdistinct : Function.Injective nodes)
    (hbounds : ∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1) :
    ∀ᶠ x in residual (Set.Ioo (-1 : ℝ) 1), ∀ M : ℝ, ∀ N : ℕ, ∃ n ≥ N,
      M < lebesgue (fun i : Fin n => nodes i.val) x.val - 2 / Real.pi * Real.log n :=
  Erdos1132.nested_unbounded_excess nodes hdistinct hbounds

/-- The same statement with the topology on `(-1, 1)` written out as the subspace
topology induced from `ℝ`. -/
theorem challenge_target_subspace (nodes : ℕ → ℝ) (hdistinct : Function.Injective nodes)
    (hbounds : ∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1) :
    ∀ᶠ x in @residual (Set.Ioo (-1 : ℝ) 1) instTopologicalSpaceSubtype,
      ∀ M : ℝ, ∀ N : ℕ, ∃ n ≥ N,
        M < lebesgue (fun i : Fin n => nodes i.val) x.val - 2 / Real.pi * Real.log n :=
  challenge_target nodes hdistinct hbounds

/-- The subtraction parses as `(2 / π) * log n`. -/
theorem parse_check (n : ℕ) : 2 / Real.pi * Real.log n = (2 / Real.pi) * Real.log n := rfl

/-- `lebesgue` is the Statement's `∑ₖ |∏_{i ≠ k} (t - xᵢ) / ∏_{i ≠ k} (xₖ - xᵢ)|`. -/
theorem lebesgue_eq_product_formula {n : ℕ} (v : Fin n → ℝ) (t : ℝ) :
    lebesgue v t = ∑ k : Fin n,
      |(∏ i ∈ Finset.univ.erase k, (t - v i)) / (∏ i ∈ Finset.univ.erase k, (v k - v i))| := by
  unfold lebesgue
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Lagrange.basis, Polynomial.eval_prod, ← Finset.prod_div_distrib]
  congr 1
  refine Finset.prod_congr rfl fun i _ => ?_
  simp only [Lagrange.basisDivisor, Polynomial.eval_mul, Polynomial.eval_C,
    Polynomial.eval_sub, Polynomial.eval_X]
  ring

/-- Row `0`: the empty sum and Lean's `Real.log 0 = 0` make the excess `0`. -/
theorem lebesgue_row_zero (nodes : ℕ → ℝ) (t : ℝ) :
    lebesgue (fun i : Fin 0 => nodes i.val) t - 2 / Real.pi * Real.log ((0 : ℕ) : ℝ) = 0 := by
  simp [lebesgue]

/-- Row `1`: one node, the basis polynomial is the constant `1`. -/
theorem lebesgue_row_one (nodes : ℕ → ℝ) (t : ℝ) :
    lebesgue (fun i : Fin 1 => nodes i.val) t = 1 := by
  rw [lebesgue_eq_product_formula, Fin.sum_univ_one]
  have h : (Finset.univ : Finset (Fin 1)).erase 0 = ∅ := by decide
  rw [h]
  simp

/-- The target's predicate on a point is exactly `limsup = +∞` in the extended reals. -/
theorem tail_unbounded_iff_limsup_eq_top (f : ℕ → ℝ) :
    (∀ M : ℝ, ∀ N : ℕ, ∃ n ≥ N, M < f n) ↔
      limsup (fun n => (f n : EReal)) atTop = ⊤ := by
  constructor
  · intro h
    by_contra hne
    obtain ⟨M, hM, -⟩ := EReal.lt_iff_exists_real_btwn.mp (lt_top_iff_ne_top.mpr hne)
    have hev : ∀ᶠ n in atTop, (f n : EReal) < M := eventually_lt_of_limsup_lt hM
    obtain ⟨N, hN⟩ := eventually_atTop.mp hev
    obtain ⟨n, hn, hlt⟩ := h M N
    exact lt_asymm hlt (EReal.coe_lt_coe_iff.mp (hN n hn))
  · intro h M N
    have hfr : ∃ᶠ n in atTop, (M : EReal) < f n :=
      frequently_lt_of_lt_limsup (h := by rw [h]; exact EReal.coe_lt_top M)
    obtain ⟨n, hn, hlt⟩ := frequently_atTop.mp hfr N
    exact ⟨n, hn, EReal.coe_lt_coe_iff.mp hlt⟩

instance : BaireSpace (Set.Ioo (-1 : ℝ) 1) := isOpen_Ioo.baireSpace

/-- The residual filter of `(-1, 1)` is proper: a comeager subset is nonempty. -/
theorem residual_neBot : (residual (Set.Ioo (-1 : ℝ) 1)).NeBot := by
  refine ⟨fun hbot => ?_⟩
  have hd : Dense (∅ : Set (Set.Ioo (-1 : ℝ) 1)) :=
    dense_of_mem_residual (by rw [hbot]; exact mem_bot)
  have : Nonempty (Set.Ioo (-1 : ℝ) 1) := ⟨⟨0, by norm_num, by norm_num⟩⟩
  exact Set.not_nonempty_empty hd.nonempty

/-- The hypotheses are satisfiable. -/
theorem hypotheses_satisfiable :
    ∃ nodes : ℕ → ℝ, Function.Injective nodes ∧ ∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1 := by
  refine ⟨fun i => ((i : ℝ) + 2)⁻¹, ?_, fun i => ?_⟩
  · intro a b h
    have h' : (a : ℝ) + 2 = b + 2 := inv_injective h
    exact_mod_cast add_right_cancel h'
  · have hi : (0 : ℝ) ≤ i := Nat.cast_nonneg i
    have hpos : (0 : ℝ) < (i : ℝ) + 2 := by linarith
    have hle : ((i : ℝ) + 2)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ (by linarith)
    exact ⟨by linarith [inv_pos.mpr hpos], hle⟩

/-- The Formulation's reading of the first question, one absolute constant for every
sequence, follows from the target's statement alone, with the constant `0`. -/
theorem formulation_first_question_of_target
    (target : ∀ nodes : ℕ → ℝ, Function.Injective nodes →
      (∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1) →
      ∀ᶠ x in residual (Set.Ioo (-1 : ℝ) 1), ∀ M : ℝ, ∀ N : ℕ, ∃ n ≥ N,
        M < lebesgue (fun i : Fin n => nodes i.val) x.val - 2 / Real.pi * Real.log n) :
    ∃ c : ℝ, ∀ nodes : ℕ → ℝ, Function.Injective nodes →
      (∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1) →
      ∃ x ∈ Set.Ioo (-1 : ℝ) 1, ∀ N : ℕ, ∃ n ≥ N,
        2 / Real.pi * Real.log n - c < lebesgue (fun i : Fin n => nodes i.val) x := by
  refine ⟨0, fun nodes hd hb => ?_⟩
  have := residual_neBot
  obtain ⟨x, hx⟩ := (target nodes hd hb).exists
  refine ⟨x.val, x.property, fun N => ?_⟩
  obtain ⟨n, hn, hlt⟩ := hx 0 N
  exact ⟨n, hn, by linarith⟩

/-- The Formulation's reading of the first question, from the proved target. -/
theorem formulation_first_question :
    ∃ c : ℝ, ∀ nodes : ℕ → ℝ, Function.Injective nodes →
      (∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1) →
      ∃ x ∈ Set.Ioo (-1 : ℝ) 1, ∀ N : ℕ, ∃ n ≥ N,
        2 / Real.pi * Real.log n - c < lebesgue (fun i : Fin n => nodes i.val) x :=
  formulation_first_question_of_target challenge_target

end Probe

#print axioms Probe.lebesgue_eq_product_formula
#print axioms Probe.tail_unbounded_iff_limsup_eq_top
#print axioms Probe.residual_neBot
#print axioms Probe.formulation_first_question_of_target
