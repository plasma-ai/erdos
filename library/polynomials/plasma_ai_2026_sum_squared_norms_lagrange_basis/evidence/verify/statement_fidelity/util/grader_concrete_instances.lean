import Challenge
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

/-!
# Grader's checks of the Problem 1131 definitions on concrete node sets

These theorems evaluate the definitions of `Challenge.lean` on small node sets
and compare them with the problem's formula worked by hand:

* `lagrangeIntegral_fin_one`: with one node, `l₁ = 1`, the integrand is `1`
  and `I = 2`.
* `minI_one`: hence `minI 1 = 2`, the problem's minimum for one node.
* `pm_one_mem`: the nodes `-1, 1` form a node set.
* `lagrangeIntegral_pm_one`: on the nodes `-1, 1`, `l₁(t) = (1 - t)/2` and
  `l₂(t) = (1 + t)/2`, the integrand is `(1 + t²)/2` and `I = 4/3`. The square
  of the sum would give `2`, an integral over `[0, 1]` would give `2/3`, and a
  measure other than Lebesgue measure would give another value.
* `minI_two_le`: hence `minI 2 ≤ 4/3`.
-/

namespace Erdos1131.GraderChecks

open Erdos1131

/-- With one node the integrand is `1`, so `I = 2`. -/
theorem lagrangeIntegral_fin_one (x : Fin 1 → ℝ) : lagrangeIntegral x = 2 := by
  have h : ∀ t : ℝ, ∑ k : Fin 1, (Lagrange.basis Finset.univ x k).eval t ^ 2 = 1 := by
    intro t
    rw [Fin.sum_univ_one]
    have hu : (Finset.univ : Finset (Fin 1)) = {0} := by decide
    rw [hu, Lagrange.basis_singleton]
    simp
  unfold lagrangeIntegral
  simp_rw [h]
  rw [intervalIntegral.integral_const]
  norm_num

/-- `minI 1 = 2`: every node set of size one has `I = 2`. -/
theorem minI_one : minI 1 = 2 := by
  have hne : (nodeSets 1).Nonempty := by
    refine ⟨fun _ => 0, ?_⟩
    simp only [nodeSets, Set.mem_ofPred_eq, Set.mem_Icc]
    exact ⟨fun a b _ => Subsingleton.elim a b, fun _ => by norm_num⟩
  have hfun : (lagrangeIntegral : (Fin 1 → ℝ) → ℝ) = fun _ => 2 :=
    funext lagrangeIntegral_fin_one
  unfold minI
  rw [hfun, hne.image_const]
  exact csInf_singleton 2

/-- The nodes `-1, 1` form a node set. -/
theorem pm_one_mem : (![-1, 1] : Fin 2 → ℝ) ∈ nodeSets 2 := by
  simp only [nodeSets, Set.mem_ofPred_eq, Set.mem_Icc]
  refine ⟨?_, ?_⟩
  · intro a b h
    fin_cases a <;> fin_cases b <;> first | rfl | norm_num at h
  · intro k
    fin_cases k <;> norm_num

/-- On the nodes `-1, 1` the integrand is `(1 + t²)/2`, so `I = 4/3`. -/
theorem lagrangeIntegral_pm_one : lagrangeIntegral (![-1, 1] : Fin 2 → ℝ) = 4 / 3 := by
  have h : ∀ t : ℝ, ∑ k : Fin 2, (Lagrange.basis Finset.univ (![-1, 1] : Fin 2 → ℝ) k).eval t ^ 2
      = 1 / 2 + t ^ 2 / 2 := by
    intro t
    rw [Fin.sum_univ_two]
    have hu : (Finset.univ : Finset (Fin 2)) = {0, 1} := by decide
    have h01 : (0 : Fin 2) ≠ 1 := by decide
    rw [hu, Lagrange.basis_pair_left h01, Lagrange.basis_pair_right h01]
    simp [Lagrange.basisDivisor]
    ring
  have hc1 : Continuous fun _ : ℝ => (1 : ℝ) / 2 := continuous_const
  have hc2 : Continuous fun t : ℝ => t ^ 2 / 2 := by fun_prop
  unfold lagrangeIntegral
  simp_rw [h]
  rw [intervalIntegral.integral_add (hc1.intervalIntegrable _ _) (hc2.intervalIntegrable _ _),
    intervalIntegral.integral_const, intervalIntegral.integral_div, integral_pow]
  norm_num

/-- Hence `minI 2 ≤ 4/3`. -/
theorem minI_two_le : minI 2 ≤ 4 / 3 := by
  unfold minI
  refine csInf_le ⟨0, ?_⟩ ⟨_, pm_one_mem, lagrangeIntegral_pm_one⟩
  rintro _ ⟨x, -, rfl⟩
  unfold lagrangeIntegral
  exact intervalIntegral.integral_nonneg (by norm_num)
    (fun t _ => Finset.sum_nonneg (fun k _ => sq_nonneg _))

end Erdos1131.GraderChecks

#print axioms Erdos1131.GraderChecks.minI_one
#print axioms Erdos1131.GraderChecks.minI_two_le
