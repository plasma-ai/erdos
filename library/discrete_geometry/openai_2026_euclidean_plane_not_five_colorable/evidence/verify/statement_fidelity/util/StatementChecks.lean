import ComparatorChallenges.EuclideanFiveColor
import ComparatorChallenges.PlaneColoring
import Mathlib

/-!
# Statement checks for the Problem 508 targets

Checks used by the statement-fidelity review of the two Lean targets of
Problem 508. The file imports the two statement files and Mathlib only. It
never uses the two target theorems themselves: the lower-bound target enters
each theorem below as an explicit hypothesis, so nothing here rests on a
`sorry`.
-/

namespace Review508

open OAI

/-! ## The plane of the first target -/

/-- The norm that the first target applies to `point - otherPoint` is the
Euclidean length of the difference of real and imaginary parts. -/
theorem complex_norm_sub_eq (x y : ℂ) :
    ‖x - y‖ = Real.sqrt ((x.re - y.re) ^ 2 + (x.im - y.im) ^ 2) := by
  rw [← Complex.dist_eq, Complex.dist_eq_re_im]

/-- Properness in the first target, with the norm unfolded to coordinates. -/
theorem five_proper_iff_coordinates (k : ℕ) (c : ℂ → Fin k) :
    EuclideanFiveColor.ProperColoring k c ↔
      ∀ x y : ℂ, Real.sqrt ((x.re - y.re) ^ 2 + (x.im - y.im) ^ 2) = 1 →
        c x ≠ c y := by
  unfold EuclideanFiveColor.ProperColoring
  simp only [complex_norm_sub_eq]

/-- A point paired with itself never meets the hypothesis `‖x - x‖ = 1`. -/
theorem self_pair_vacuous (x : ℂ) : ¬ ‖x - x‖ = 1 := by
  simp

/-! ## The plane of the second target -/

/-- The distance on `Plane` is the Euclidean distance of the two coordinates. -/
theorem plane_dist_eq (x y : Problem160.Plane) :
    dist x y = Real.sqrt ((x 0 - y 0) ^ 2 + (x 1 - y 1) ^ 2) := by
  rw [EuclideanSpace.dist_eq, Fin.sum_univ_two, Real.dist_eq, Real.dist_eq, sq_abs,
    sq_abs]

/-- On the plain function type the same two points are at distance one. -/
theorem pi_dist_diagonal : dist (fun _ : Fin 2 => (0 : ℝ)) (fun _ => 1) = 1 := by
  rw [dist_pi_const]
  norm_num

/-- On `Plane` the same two points are at distance `√2`, not one. -/
theorem plane_dist_diagonal :
    dist (WithLp.toLp 2 (fun _ : Fin 2 => (0 : ℝ)) : Problem160.Plane)
      (WithLp.toLp 2 (fun _ => 1)) = Real.sqrt 2 := by
  rw [plane_dist_eq]
  norm_num

/-- The second target's definition, with the distance unfolded to coordinates. -/
theorem seven_proper_iff_coordinates (k : ℕ) :
    Problem160.ProperColoring k ↔
      ∃ c : Problem160.Plane → Fin k, ∀ x y : Problem160.Plane,
        Real.sqrt ((x 0 - y 0) ^ 2 + (x 1 - y 1) ^ 2) = 1 → c x ≠ c y := by
  unfold Problem160.ProperColoring
  simp only [plane_dist_eq]

/-! ## The two models and the two definitions -/

/-- Mathlib's real-linear isometric equivalence from `ℂ` onto `Plane`. -/
noncomputable def iso : ℂ ≃ₗᵢ[ℝ] Problem160.Plane :=
  Complex.orthonormalBasisOneI.repr

/-- The isometry sends `z` to the point with coordinates `re z` and `im z`. -/
theorem iso_apply (z : ℂ) : iso z 0 = z.re ∧ iso z 1 = z.im := by
  simp [iso]

/-- The isometry carries the first target's `‖x - y‖` to the second's `dist`. -/
theorem iso_dist (x y : ℂ) : dist (iso x) (iso y) = ‖x - y‖ := by
  rw [iso.isometry.dist_eq, Complex.dist_eq]

/-- The two `ProperColoring` definitions state the same condition on a coloring,
transported by the isometry: a proper `k`-coloring of `Plane` exists exactly
when a proper `k`-coloring of `ℂ` exists. -/
theorem proper_iff (k : ℕ) :
    Problem160.ProperColoring k ↔
      ∃ c : ℂ → Fin k, EuclideanFiveColor.ProperColoring k c := by
  constructor
  · rintro ⟨c, hc⟩
    exact ⟨c ∘ iso, fun x y hxy => hc (iso x) (iso y) (by rw [iso_dist]; exact hxy)⟩
  · rintro ⟨c, hc⟩
    refine ⟨c ∘ iso.symm, fun x y hxy => hc (iso.symm x) (iso.symm y) ?_⟩
    rw [← Complex.dist_eq, iso.symm.isometry.dist_eq]
    exact hxy

/-! ## Fewer colors, any color set, and the chromatic number -/

/-- A proper coloring with fewer colors is a proper coloring with more. -/
theorem proper_mono {j k : ℕ} (hjk : j ≤ k) (h : Problem160.ProperColoring j) :
    Problem160.ProperColoring k := by
  obtain ⟨c, hc⟩ := h
  exact ⟨fun x => Fin.castLE hjk (c x),
    fun x y hxy hxy' => hc x y hxy (Fin.castLE_injective hjk hxy')⟩

/-- The lower-bound target excludes every coloring of `ℂ` by a finite color set
of at most five colors, whether or not every color is used. -/
theorem no_proper_any_small_palette
    (h5 : ¬ ∃ c : ℂ → Fin 5, EuclideanFiveColor.ProperColoring 5 c)
    (α : Type) [Fintype α] (hα : Fintype.card α ≤ 5) :
    ¬ ∃ c : ℂ → α, ∀ x y : ℂ, ‖x - y‖ = 1 → c x ≠ c y := by
  rintro ⟨c, hc⟩
  let f : α → Fin 5 := fun a => Fin.castLE hα (Fintype.equivFin α a)
  have hf : Function.Injective f :=
    (Fin.castLE_injective hα).comp (Fintype.equivFin α).injective
  exact h5 ⟨f ∘ c, fun x y hxy hxy' => hc x y hxy (hf hxy')⟩

/-- The lower-bound target, moved to `Plane`: no proper `k`-coloring for
`k ≤ 5`. -/
theorem plane_no_proper_le_five
    (h5 : ¬ ∃ c : ℂ → Fin 5, EuclideanFiveColor.ProperColoring 5 c)
    {k : ℕ} (hk : k ≤ 5) : ¬ Problem160.ProperColoring k := fun h =>
  h5 ((proper_iff 5).mp (proper_mono hk h))

/-- The two targets together give `6 ≤ χ ≤ 7` for the least `k` with a proper
`k`-coloring of `Plane`. -/
theorem chromatic_bounds
    (h5 : ¬ ∃ c : ℂ → Fin 5, EuclideanFiveColor.ProperColoring 5 c)
    (h7 : Problem160.ProperColoring 7) :
    6 ≤ sInf {k : ℕ | Problem160.ProperColoring k} ∧
      sInf {k : ℕ | Problem160.ProperColoring k} ≤ 7 := by
  constructor
  · apply le_csInf ⟨7, h7⟩
    intro k hk
    by_contra hlt
    exact plane_no_proper_le_five h5 (by omega) hk
  · exact Nat.sInf_le h7

/-- With the upper-bound target the infimum is attained: it is the least `k`
for which a proper `k`-coloring exists. -/
theorem chromatic_attained (h7 : Problem160.ProperColoring 7) :
    Problem160.ProperColoring (sInf {k : ℕ | Problem160.ProperColoring k}) :=
  Nat.sInf_mem (s := {k : ℕ | Problem160.ProperColoring k}) ⟨7, h7⟩

end Review508

#print axioms Review508.five_proper_iff_coordinates
#print axioms Review508.self_pair_vacuous
#print axioms Review508.plane_dist_eq
#print axioms Review508.pi_dist_diagonal
#print axioms Review508.plane_dist_diagonal
#print axioms Review508.seven_proper_iff_coordinates
#print axioms Review508.iso_apply
#print axioms Review508.proper_iff
#print axioms Review508.no_proper_any_small_palette
#print axioms Review508.chromatic_bounds
#print axioms Review508.chromatic_attained
