import ComparatorChallenges.EuclideanFiveColor
import ComparatorChallenges.PlaneColoring
import Mathlib

/-!
# Grader's checks for the Problem 508 targets

Two checks made by the grade of the statement-fidelity review of the two Lean
targets of Problem 508, beside those of `StatementChecks.lean`. The file
imports the two statement files and Mathlib only. It never uses the two target
theorems: the lower-bound target enters as an explicit hypothesis, so nothing
here rests on a `sorry`.
-/

namespace Grade508

open OAI

/-! ## Colors counted as the colors a coloring uses -/

/-- The lower-bound target, read for the Statement's "number of colours": a
coloring of the plane into any color type whatever, finite or not, in any
universe, that uses at most five colors has two points at distance one with
the same color. -/
theorem plane_monochromatic_of_range_le_five
    (h5 : ¬ ∃ c : ℂ → Fin 5, EuclideanFiveColor.ProperColoring 5 c)
    {α : Type*} (c : Problem160.Plane → α) [Finite (Set.range c)]
    (hcard : Nat.card (Set.range c) ≤ 5) :
    ∃ x y : Problem160.Plane, dist x y = 1 ∧ c x = c y := by
  by_contra hne
  push Not at hne
  let iso : ℂ ≃ₗᵢ[ℝ] Problem160.Plane := Complex.orthonormalBasisOneI.repr
  let e := Finite.equivFin (Set.range c)
  let f : ℂ → Fin 5 := fun z => Fin.castLE hcard (e ⟨c (iso z), iso z, rfl⟩)
  refine h5 ⟨f, fun x y hxy hfxy => hne (iso x) (iso y) ?_ ?_⟩
  · rw [iso.isometry.dist_eq, Complex.dist_eq]
    exact hxy
  · exact congrArg Subtype.val (e.injective (Fin.castLE_injective hcard hfxy))

/-! ## The first target's definition is satisfiable -/

/-- The square-grid coloring: `z` gets `⌊2 re z⌋` and `⌊2 im z⌋` modulo `4`. -/
noncomputable def gridPair (z : ℂ) : ZMod 4 × ZMod 4 :=
  (((⌊2 * z.re⌋ : ℤ) : ZMod 4), ((⌊2 * z.im⌋ : ℤ) : ZMod 4))

/-- The grid coloring uses sixteen colors. -/
theorem grid_card : Fintype.card (ZMod 4 × ZMod 4) = 16 := by
  rw [Fintype.card_prod, ZMod.card]

/-- The grid coloring is proper in the sense of the first target's own
definition, proved without either target: the definition can be met with
finitely many colors, so the lower-bound target is not empty of content. -/
theorem grid_proper :
    EuclideanFiveColor.ProperColoring (Fintype.card (ZMod 4 × ZMod 4))
      (fun z => Fintype.equivFin (ZMod 4 × ZMod 4) (gridPair z)) := by
  unfold EuclideanFiveColor.ProperColoring
  intro x y hxy hc
  have hg : gridPair x = gridPair y := (Fintype.equivFin _).injective hc
  simp only [gridPair, Prod.mk.injEq] at hg
  obtain ⟨h1, h2⟩ := hg
  rw [ZMod.intCast_eq_intCast_iff_dvd_sub] at h1 h2
  push_cast at h1 h2
  have hre : |x.re - y.re| ≤ 1 := by
    have := Complex.abs_re_le_norm (x - y)
    rw [Complex.sub_re, hxy] at this
    exact this
  have him : |x.im - y.im| ≤ 1 := by
    have := Complex.abs_im_le_norm (x - y)
    rw [Complex.sub_im, hxy] at this
    exact this
  rw [abs_le] at hre him
  have fx1 := Int.floor_le (2 * x.re)
  have fx2 := Int.lt_floor_add_one (2 * x.re)
  have fy1 := Int.floor_le (2 * y.re)
  have fy2 := Int.lt_floor_add_one (2 * y.re)
  have gx1 := Int.floor_le (2 * x.im)
  have gx2 := Int.lt_floor_add_one (2 * x.im)
  have gy1 := Int.floor_le (2 * y.im)
  have gy2 := Int.lt_floor_add_one (2 * y.im)
  have ha1 : ⌊2 * x.re⌋ - ⌊2 * y.re⌋ < 3 := by
    have : ((⌊2 * x.re⌋ - ⌊2 * y.re⌋ : ℤ) : ℝ) < 3 := by push_cast; linarith
    exact_mod_cast this
  have ha2 : ⌊2 * y.re⌋ - ⌊2 * x.re⌋ < 3 := by
    have : ((⌊2 * y.re⌋ - ⌊2 * x.re⌋ : ℤ) : ℝ) < 3 := by push_cast; linarith
    exact_mod_cast this
  have hb1 : ⌊2 * x.im⌋ - ⌊2 * y.im⌋ < 3 := by
    have : ((⌊2 * x.im⌋ - ⌊2 * y.im⌋ : ℤ) : ℝ) < 3 := by push_cast; linarith
    exact_mod_cast this
  have hb2 : ⌊2 * y.im⌋ - ⌊2 * x.im⌋ < 3 := by
    have : ((⌊2 * y.im⌋ - ⌊2 * x.im⌋ : ℤ) : ℝ) < 3 := by push_cast; linarith
    exact_mod_cast this
  have ha : ⌊2 * x.re⌋ = ⌊2 * y.re⌋ := by omega
  have hb : ⌊2 * x.im⌋ = ⌊2 * y.im⌋ := by omega
  rw [ha] at fx1 fx2
  rw [hb] at gx1 gx2
  have r1 : -(1 / 2) < x.re - y.re := by linarith
  have r2 : x.re - y.re < 1 / 2 := by linarith
  have i1 : -(1 / 2) < x.im - y.im := by linarith
  have i2 : x.im - y.im < 1 / 2 := by linarith
  have hn : ‖x - y‖ ^ 2 = (x.re - y.re) ^ 2 + (x.im - y.im) ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply, Complex.sub_re, Complex.sub_im]
    ring
  rw [hxy] at hn
  nlinarith [mul_pos (sub_pos.mpr r1) (sub_pos.mpr r2),
    mul_pos (sub_pos.mpr i1) (sub_pos.mpr i2)]

/-- Some finite number of colors admits a proper coloring of `ℂ` in the first
target's sense. -/
theorem first_definition_satisfiable :
    ∃ k : ℕ, ∃ c : ℂ → Fin k, EuclideanFiveColor.ProperColoring k c :=
  ⟨_, _, grid_proper⟩

end Grade508

#print axioms Grade508.plane_monochromatic_of_range_le_five
#print axioms Grade508.grid_card
#print axioms Grade508.grid_proper
#print axioms Grade508.first_definition_satisfiable
