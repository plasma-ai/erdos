import Erdos1132.SecondQuestionChallenge
import Mathlib.Order.Filter.ENNReal

/-!
# The grader's check: the target read through two classical characterizations

Support file of the grade of a statement-fidelity review. It imports the corpus statement file
`Erdos1132/SecondQuestionChallenge.lean` from the built tree. It never uses the target's proof:
the one place that names the target, `target_iff_eps`, reads only its type (through
`type_of%`), and `#print axioms` at the end shows that nothing here depends on `sorryAx`.

The review's own support file reads the target by unfolding `Erdos1132.lebesgue` to the product
formula and the limit superior to `inf_N sup_{n ≥ N}`. This file takes two other routes.

1. `Erdos1132.lebesgue v t` is the largest value of `|p(t)|` over the polynomials `p` of degree
   less than the number of nodes with `|p(v i)| ≤ 1` at every node (`lebesgue_isGreatest`).
   This is the classical definition of the Lebesgue function as the norm of pointwise
   interpolation, and it does not pass through the product formula. It shows at once that the
   function does not depend on the order of the nodes (`lebesgue_comp_perm`).
2. For a real sequence `u` and a real `c`, `(c : EReal) ≤ limsup (fun n => (u n : EReal)) atTop`
   holds exactly when, for every `ε > 0`, `u n > c - ε` for arbitrarily large `n`
   (`coe_le_limsup_iff`), whether or not `u` is bounded. The right side compares real numbers
   only, so it fixes the meaning of the `EReal` order and limit superior that the target uses.
3. The whole target type is equivalent to its statement in those terms (`target_iff_eps`).

Each characterization has an input on which it fails: a definition without the absolute values
violates the bound of item 1 (`no_abs_variant_fails`), and a limit superior taken in `ℝ` gives
a junk value for an unbounded sequence that item 2 rules out (`real_limsup_junk`).
-/

open Filter MeasureTheory Finset Polynomial

namespace E1132Q2Grader

/-! ## 1. The Lebesgue function as the norm of pointwise interpolation -/

/-- Every polynomial of degree below `n` that is bounded by `1` in absolute value at the `n`
distinct nodes is bounded by `lebesgue v t` in absolute value at `t`. -/
theorem abs_eval_le_lebesgue {n : ℕ} (v : Fin n → ℝ) (hv : Function.Injective v)
    (p : ℝ[X]) (hp : p.degree < n) (h1 : ∀ i, |p.eval (v i)| ≤ 1) (t : ℝ) :
    |p.eval t| ≤ Erdos1132.lebesgue v t := by
  have hinj : Set.InjOn v (univ : Finset (Fin n)) := hv.injOn
  have hdeg : p.degree < (#(univ : Finset (Fin n)) : WithBot ℕ) := by
    rwa [Finset.card_univ, Fintype.card_fin]
  rw [Lagrange.eq_interpolate hinj hdeg, Lagrange.interpolate_apply, eval_finsetSum]
  unfold Erdos1132.lebesgue
  refine (abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i _ => ?_)
  rw [eval_mul, eval_C, abs_mul]
  exact mul_le_of_le_one_left (abs_nonneg _) (h1 i)

/-- The bound is attained: the interpolant of the signs of the basis values at `t`. -/
theorem exists_abs_eval_eq_lebesgue {n : ℕ} (v : Fin n → ℝ) (hv : Function.Injective v)
    (t : ℝ) :
    ∃ p : ℝ[X], p.degree < n ∧ (∀ i, |p.eval (v i)| ≤ 1) ∧
      |p.eval t| = Erdos1132.lebesgue v t := by
  have hinj : Set.InjOn v (univ : Finset (Fin n)) := hv.injOn
  let r : Fin n → ℝ := fun i => if 0 ≤ (Lagrange.basis univ v i).eval t then 1 else -1
  refine ⟨Lagrange.interpolate univ v r, ?_, fun i => ?_, ?_⟩
  · have h := Lagrange.degree_interpolate_lt r hinj
    rwa [Finset.card_univ, Fintype.card_fin] at h
  · rw [Lagrange.eval_interpolate_at_node r hinj (mem_univ i)]
    simp only [r]
    split_ifs <;> simp
  · have hsum : (Lagrange.interpolate univ v r).eval t =
        ∑ i : Fin n, |(Lagrange.basis univ v i).eval t| := by
      rw [Lagrange.interpolate_apply, eval_finsetSum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [eval_mul, eval_C]
      simp only [r]
      split_ifs with h
      · rw [one_mul, abs_of_nonneg h]
      · rw [neg_one_mul, abs_of_neg (not_le.mp h)]
    rw [hsum, abs_of_nonneg (Finset.sum_nonneg fun i _ => abs_nonneg _)]
    rfl

/-- `lebesgue v t` is the greatest value of `|p(t)|` over polynomials `p` of degree below `n`
with `|p(v i)| ≤ 1` at every node. -/
theorem lebesgue_isGreatest {n : ℕ} (v : Fin n → ℝ) (hv : Function.Injective v) (t : ℝ) :
    IsGreatest {y | ∃ p : ℝ[X], p.degree < n ∧ (∀ i, |p.eval (v i)| ≤ 1) ∧ y = |p.eval t|}
      (Erdos1132.lebesgue v t) := by
  refine ⟨?_, ?_⟩
  · obtain ⟨p, hp, h1, heq⟩ := exists_abs_eval_eq_lebesgue v hv t
    exact ⟨p, hp, h1, heq.symm⟩
  · rintro y ⟨p, hp, h1, rfl⟩
    exact abs_eval_le_lebesgue v hv p hp h1 t

/-- A consequence of `lebesgue_isGreatest`: the Lebesgue function depends only on the set of
nodes, not on their order, since the constraint `|p(v i)| ≤ 1` for every `i` does not. So each
prefix row of a sequence, listed in increasing order as the claim's arrays are, has the same
Lebesgue function as the row itself. -/
theorem lebesgue_comp_perm {n : ℕ} (v : Fin n → ℝ) (hv : Function.Injective v)
    (σ : Equiv.Perm (Fin n)) (t : ℝ) :
    Erdos1132.lebesgue (v ∘ σ) t = Erdos1132.lebesgue v t := by
  have hset : {y | ∃ p : ℝ[X], p.degree < n ∧ (∀ i, |p.eval ((v ∘ σ) i)| ≤ 1) ∧
        y = |p.eval t|} =
      {y | ∃ p : ℝ[X], p.degree < n ∧ (∀ i, |p.eval (v i)| ≤ 1) ∧ y = |p.eval t|} := by
    ext y
    simp only [Set.mem_ofPred_eq, Function.comp_apply]
    constructor
    · rintro ⟨p, hp, h1, rfl⟩
      exact ⟨p, hp, fun i => by simpa using h1 (σ.symm i), rfl⟩
    · rintro ⟨p, hp, h1, rfl⟩
      exact ⟨p, hp, fun i => h1 (σ i), rfl⟩
  have h := lebesgue_isGreatest (v ∘ σ) (hv.comp σ.injective) t
  rw [hset] at h
  exact h.unique (lebesgue_isGreatest v hv t)

/-- Failing input for item 1: without the absolute values, the sum at the nodes `0, 1/2` and
`t = -1` is `1` (the basis sums to the constant `1`), but the polynomial `1 - 4x` is bounded by
`1` at both nodes and takes the value `5` at `-1`. So the bound of `abs_eval_le_lebesgue` fails
for that variant. -/
theorem no_abs_variant_fails :
    ¬ ∀ p : ℝ[X], p.degree < 2 → (∀ i, |p.eval ((![0, 1 / 2] : Fin 2 → ℝ) i)| ≤ 1) →
      |p.eval (-1)| ≤ ∑ i : Fin 2, (Lagrange.basis univ (![0, 1 / 2] : Fin 2 → ℝ) i).eval (-1) := by
  intro h
  have hinj : Set.InjOn (![0, 1 / 2] : Fin 2 → ℝ) (univ : Finset (Fin 2)) := by
    intro i _ j _ hij
    fin_cases i <;> fin_cases j <;> first | rfl | norm_num at hij
  have hsum : ∑ i : Fin 2, (Lagrange.basis univ (![0, 1 / 2] : Fin 2 → ℝ) i).eval (-1) = 1 := by
    rw [← eval_finsetSum, Lagrange.sum_basis hinj univ_nonempty, eval_one]
  have h5 := h (C (-4) * X + C 1) degree_linear_lt (by
    intro i
    fin_cases i <;> norm_num)
  rw [hsum] at h5
  norm_num at h5

/-! ## 2. The conclusion in `ε`-`N` terms -/

/-- For a real sequence `u` and a real `c`, `c ≤ limsup u` in `EReal` holds exactly when, for
every `ε > 0`, `u n > c - ε` for arbitrarily large `n`. No boundedness is assumed. -/
theorem coe_le_limsup_iff (u : ℕ → ℝ) (c : ℝ) :
    ((c : EReal) ≤ limsup (fun n => (u n : EReal)) atTop) ↔
      ∀ ε > 0, ∀ N : ℕ, ∃ n ≥ N, c - ε < u n := by
  rw [le_limsup_iff]
  constructor
  · intro h ε hε N
    have hy : ((c - ε : ℝ) : EReal) < (c : EReal) := EReal.coe_lt_coe_iff.mpr (by linarith)
    obtain ⟨n, hn, hlt⟩ := frequently_atTop.mp (h _ hy) N
    exact ⟨n, hn, EReal.coe_lt_coe_iff.mp hlt⟩
  · intro h y hy
    induction y with
    | bot => exact frequently_atTop.mpr fun N => ⟨N, le_rfl, EReal.bot_lt_coe _⟩
    | coe y =>
      have hyc : y < c := EReal.coe_lt_coe_iff.mp hy
      refine frequently_atTop.mpr fun N => ?_
      obtain ⟨n, hn, hlt⟩ := h (c - y) (by linarith) N
      exact ⟨n, hn, EReal.coe_lt_coe_iff.mpr (by linarith)⟩
    | top => exact absurd hy (not_lt.mpr le_top)

/-- Failing input for item 2: in `ℝ`, the limit superior of the unbounded sequence `n` is the
junk value `0`, so `1 ≤ limsup` fails there, although `n > 1 - ε` for all large `n`. The
`EReal` form of the target does not have this defect (`coe_le_limsup_iff`). -/
theorem real_limsup_junk :
    limsup (fun n : ℕ => (n : ℝ)) atTop = 0 ∧
      ((1 : ℝ) : EReal) ≤ limsup (fun n : ℕ => ((n : ℝ) : EReal)) atTop := by
  refine ⟨Real.limsup_of_not_isBoundedUnder ?_, ?_⟩
  · rintro ⟨b, hb⟩
    obtain ⟨n, hn⟩ := (eventually_map.mp hb).exists_forall_of_atTop
    have := hn (max n (⌈b⌉₊ + 1)) (le_max_left _ _)
    have h2 : (⌈b⌉₊ + 1 : ℝ) ≤ (max n (⌈b⌉₊ + 1) : ℕ) := by exact_mod_cast le_max_right _ _
    have h3 : b ≤ ⌈b⌉₊ := Nat.le_ceil b
    linarith
  · rw [coe_le_limsup_iff]
    intro ε hε N
    refine ⟨N + 1, Nat.le_succ N, ?_⟩
    push_cast
    have : (0 : ℝ) ≤ N := Nat.cast_nonneg N
    linarith

/-! ## 3. The whole target in these terms -/

/-- The type of the corpus target is equivalent to: for every injective sequence in `[-1, 1]`,
for almost every `x ∈ (-1, 1)` (Lebesgue measure), for every `ε > 0` and every `N` there is
`n ≥ N` with `L_n(x) / log n > 2/π - ε`. -/
theorem target_iff_eps :
    type_of% @Erdos1132.nested_sharp_limsup ↔
    ∀ (nodes : ℕ → ℝ), Function.Injective nodes → (∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1) →
      ∀ᵐ x ∂volume.restrict (Set.Ioo (-1 : ℝ) 1),
        ∀ ε > 0, ∀ N : ℕ, ∃ n ≥ N,
          2 / Real.pi - ε <
            Erdos1132.lebesgue (fun i : Fin n => nodes i.val) x / Real.log (n : ℝ) := by
  refine forall_congr' fun nodes => forall_congr' fun _ => forall_congr' fun _ => ?_
  refine Filter.eventually_congr (Filter.Eventually.of_forall fun x => ?_)
  exact coe_le_limsup_iff
    (fun n => Erdos1132.lebesgue (fun i : Fin n => nodes i.val) x / Real.log (n : ℝ))
    (2 / Real.pi)

end E1132Q2Grader

#print axioms E1132Q2Grader.lebesgue_isGreatest
#print axioms E1132Q2Grader.lebesgue_comp_perm
#print axioms E1132Q2Grader.no_abs_variant_fails
#print axioms E1132Q2Grader.coe_le_limsup_iff
#print axioms E1132Q2Grader.real_limsup_junk
#print axioms E1132Q2Grader.target_iff_eps
