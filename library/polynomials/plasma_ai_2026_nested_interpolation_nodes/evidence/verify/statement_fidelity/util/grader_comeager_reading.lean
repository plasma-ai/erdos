import Solution
import Mathlib.Topology.Baire.BaireMeasurable

/-!
# Grader's probes for the Problem 1132 target

Checks written by the grader of the statement-fidelity review. They import the external
development's `Solution` module, whose statement module defines `Erdos1132.lebesgue` with the
same text as `Challenge.lean`, and test two readings of the claim that the review did not test.

* `preimage_mem_residual_iff` and `target_iff_relative_reading`: "a comeager subset `G` of
  `(-1, 1)`" read as "`G ⊆ (-1, 1)` and `(-1, 1) \ G` is meagre in `ℝ`" is the target's
  residual filter of the subspace `(-1, 1)`; `relative_reading` instantiates it with the
  proved theorem.
* `target_iff_set_after_thresholds`: choosing the comeager set after the threshold `M` and the
  tail start `N`, with `M` a natural number, gives the same statement as the target, which
  chooses it first.
-/

open Filter Set

namespace GraderProbe

/-- A set `G ⊆ ℝ` is comeager in the subspace `(-1, 1)` exactly when `(-1, 1) \ G` is meagre
in `ℝ`. -/
theorem preimage_mem_residual_iff (G : Set ℝ) :
    (Subtype.val ⁻¹' G : Set (Ioo (-1 : ℝ) 1)) ∈ residual (Ioo (-1 : ℝ) 1) ↔
      IsMeagre (Ioo (-1 : ℝ) 1 \ G) := by
  have hset : Subtype.val '' (Subtype.val ⁻¹' G : Set (Ioo (-1 : ℝ) 1))ᶜ =
      Ioo (-1 : ℝ) 1 \ G := by
    ext x
    constructor
    · rintro ⟨y, hy, rfl⟩
      exact ⟨y.property, hy⟩
    · rintro ⟨hx, hxG⟩
      exact ⟨⟨x, hx⟩, hxG, rfl⟩
  constructor
  · intro h
    have hm : IsMeagre ((Subtype.val ⁻¹' G : Set (Ioo (-1 : ℝ) 1))ᶜ) := by
      unfold IsMeagre
      rw [compl_compl]
      exact h
    rw [← hset]
    exact hm.image_val
  · intro h
    have hm : IsMeagre (Subtype.val ⁻¹' (Ioo (-1 : ℝ) 1 \ G) : Set (Ioo (-1 : ℝ) 1)) :=
      IsMeagre.preimage_of_isOpenMap continuous_subtype_val
        (isOpen_Ioo (a := (-1 : ℝ)) (b := 1)).isOpenMap_subtype_val h
    have hpre : (Subtype.val ⁻¹' (Ioo (-1 : ℝ) 1 \ G) : Set (Ioo (-1 : ℝ) 1)) =
        (Subtype.val ⁻¹' G)ᶜ := by
      ext x
      constructor
      · rintro ⟨-, hxG⟩
        exact hxG
      · intro hxG
        exact ⟨x.property, hxG⟩
    rw [hpre] at hm
    unfold IsMeagre at hm
    rw [compl_compl] at hm
    exact hm

/-- The target's predicate at a point: the excess is unbounded above on every tail. -/
def Unbounded (nodes : ℕ → ℝ) (x : ℝ) : Prop :=
  ∀ M : ℝ, ∀ N : ℕ, ∃ n ≥ N,
    M < Erdos1132.lebesgue (fun i : Fin n => nodes i.val) x - 2 / Real.pi * Real.log n

/-- The target's conclusion says exactly: some `G ⊆ (-1, 1)` whose complement in `(-1, 1)` is
meagre in `ℝ` has the predicate at each of its points. -/
theorem target_iff_relative_reading (nodes : ℕ → ℝ) :
    (∀ᶠ x in residual (Ioo (-1 : ℝ) 1), ∀ M : ℝ, ∀ N : ℕ, ∃ n ≥ N,
      M < Erdos1132.lebesgue (fun i : Fin n => nodes i.val) x.val - 2 / Real.pi * Real.log n) ↔
    ∃ G ⊆ Ioo (-1 : ℝ) 1, IsMeagre (Ioo (-1 : ℝ) 1 \ G) ∧ ∀ x ∈ G, Unbounded nodes x := by
  constructor
  · intro h
    refine ⟨Ioo (-1 : ℝ) 1 ∩ {x | Unbounded nodes x}, inter_subset_left, ?_,
      fun x hx => hx.2⟩
    have hG : (Subtype.val ⁻¹' (Ioo (-1 : ℝ) 1 ∩ {x | Unbounded nodes x}) :
        Set (Ioo (-1 : ℝ) 1)) ∈ residual (Ioo (-1 : ℝ) 1) :=
      mem_of_superset h fun x hx => Set.mem_inter x.property hx
    exact (preimage_mem_residual_iff _).mp hG
  · rintro ⟨G, -, hG, hp⟩
    exact mem_of_superset ((preimage_mem_residual_iff G).mpr hG) fun x hx => hp x.val hx

/-- The proved target in the relative reading of "comeager subset of `(-1, 1)`". -/
theorem relative_reading (nodes : ℕ → ℝ) (hdistinct : Function.Injective nodes)
    (hbounds : ∀ i, nodes i ∈ Icc (-1 : ℝ) 1) :
    ∃ G ⊆ Ioo (-1 : ℝ) 1, IsMeagre (Ioo (-1 : ℝ) 1 \ G) ∧ ∀ x ∈ G, Unbounded nodes x :=
  (target_iff_relative_reading nodes).mp
    (Erdos1132.nested_unbounded_excess nodes hdistinct hbounds)

/-- Choosing the comeager set before or after the threshold and the tail start gives the same
statement, since the residual filter is closed under countable intersections. -/
theorem target_iff_set_after_thresholds (nodes : ℕ → ℝ) :
    (∀ᶠ x in residual (Ioo (-1 : ℝ) 1), ∀ M : ℝ, ∀ N : ℕ, ∃ n ≥ N,
      M < Erdos1132.lebesgue (fun i : Fin n => nodes i.val) x.val - 2 / Real.pi * Real.log n) ↔
    ∀ M : ℕ, ∀ N : ℕ, ∀ᶠ x in residual (Ioo (-1 : ℝ) 1), ∃ n ≥ N,
      (M : ℝ) < Erdos1132.lebesgue (fun i : Fin n => nodes i.val) x.val -
        2 / Real.pi * Real.log n := by
  constructor
  · intro h M N
    exact h.mono fun x hx => hx M N
  · intro h
    have h' : ∀ᶠ x in residual (Ioo (-1 : ℝ) 1), ∀ M : ℕ, ∀ N : ℕ, ∃ n ≥ N,
        (M : ℝ) < Erdos1132.lebesgue (fun i : Fin n => nodes i.val) x.val -
          2 / Real.pi * Real.log n := by
      rw [eventually_countable_forall]
      intro M
      rw [eventually_countable_forall]
      exact h M
    refine h'.mono fun x hx M N => ?_
    obtain ⟨n, hn, hlt⟩ := hx ⌈M⌉₊ N
    exact ⟨n, hn, (Nat.le_ceil M).trans_lt hlt⟩

end GraderProbe

#print axioms GraderProbe.target_iff_relative_reading
#print axioms GraderProbe.relative_reading
#print axioms GraderProbe.target_iff_set_after_thresholds
