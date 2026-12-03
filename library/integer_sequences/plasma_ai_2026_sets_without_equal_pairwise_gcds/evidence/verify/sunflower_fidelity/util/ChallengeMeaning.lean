import Mathlib

/-!
# What the challenge statement of `erdosRadoSunflower` says (Problem 20)

Statement-fidelity checks over Mathlib alone.

Part 1 copies the challenge file's statement verbatim, proof hole included, and
prints its elaborated type with every implicit argument, instance and universe
shown, for comparison with the same print of the ported theorem.

Part 2 writes Problem 20's Statement independently, with a sunflower as an
injectively indexed family, and proves that the challenge statement implies it
for every `k`; that the Statement fails at `n = 0` for every `k ≥ 1`, so it is
read for `n ≥ 1`; that the challenge's subfamily form of a sunflower and the
indexed form agree; and that the target's hypothesis and conclusion are not
vacuous.
-/

-- Part 1: the challenge file, verbatim.

open scoped Classical

namespace OAI
namespace Combinatorics
namespace Sunflower

universe u

/-- A family of more than `C ^ k` distinct `k`-sets contains an `r`-sunflower.
The natural base is chosen before the uniformity and ground type. -/
theorem erdosRadoSunflower (r : ℕ) (hr : 3 ≤ r) :
    ∃ C : ℕ, 1 ≤ C ∧ ∀ (k : ℕ) (α : Type u) (F : Finset (Finset α)),
      (∀ A ∈ F, A.card = k) → C ^ k < F.card →
      ∃ G ⊆ F, G.card = r ∧ ∃ K : Finset α,
        ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K := by
  sorry

end Sunflower
end Combinatorics
end OAI

set_option pp.all true in
#check @OAI.Combinatorics.Sunflower.erdosRadoSunflower

-- Part 2: Problem 20 written independently, and its relation to the target.

namespace Review

/-- The target's conclusion: `r` distinct members of `F`, as a subfamily, with
one common pairwise intersection. -/
def SubfamilySunflower {α : Type} (r : ℕ) (F : Finset (Finset α)) : Prop :=
  ∃ G ⊆ F, G.card = r ∧ ∃ K : Finset α, ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K

/-- A `k`-sunflower in `F` as the Statement words it: `k` distinct members,
indexed injectively, whose pairwise intersections all equal one set. -/
def IndexedSunflower {α : Type} (k : ℕ) (F : Finset (Finset α)) : Prop :=
  ∃ s : Fin k → Finset α, Function.Injective s ∧ (∀ i, s i ∈ F) ∧
    ∃ K : Finset α, ∀ i j, i ≠ j → s i ∩ s j = K

/-- The two forms of a sunflower agree. -/
theorem subfamily_iff_indexed {α : Type} (k : ℕ) (F : Finset (Finset α)) :
    SubfamilySunflower k F ↔ IndexedSunflower k F := by
  constructor
  · rintro ⟨G, hGF, hG, K, hK⟩
    let e : Fin k ≃ G := (Finset.equivFinOfCardEq hG).symm
    refine ⟨fun i => (e i : Finset α), ?_, fun i => hGF (e i).2, K, ?_⟩
    · intro i j hij
      exact e.injective (Subtype.ext hij)
    · intro i j hij
      apply hK _ (e i).2 _ (e j).2
      intro h
      exact hij (e.injective (Subtype.ext h))
  · rintro ⟨s, hs, hsF, K, hK⟩
    refine ⟨Finset.univ.image s, Finset.image_subset_iff.mpr (fun i _ => hsF i), ?_, K, ?_⟩
    · rw [Finset.card_image_of_injective _ hs]
      simp
    · intro A hA B hB hAB
      obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hA
      obtain ⟨j, -, rfl⟩ := Finset.mem_image.mp hB
      exact hK i j (fun h => hAB (congrArg s h))

/-- Problem 20's Statement for uniformity `n ≥ 1`: for each `k` there are a real
`c > 0` and, for each `n ≥ 1`, a number `m < c ^ n` such that every family of at
least `m` distinct `n`-element sets contains a `k`-sunflower. The property is
upward closed in `m`, so this says that the least such number, `f(n,k)`, exists
and is below `c ^ n`. -/
def Problem20 : Prop :=
  ∀ k : ℕ, ∃ c : ℝ, 0 < c ∧ ∀ n : ℕ, 1 ≤ n → ∃ m : ℕ, (m : ℝ) < c ^ n ∧
    ∀ (α : Type) (F : Finset (Finset α)), (∀ A ∈ F, A.card = n) → m ≤ F.card →
      IndexedSunflower k F

/-- The challenge statement at universe zero. -/
def ChallengeStatement : Prop :=
  ∀ (r : ℕ), 3 ≤ r → ∃ C : ℕ, 1 ≤ C ∧ ∀ (k : ℕ) (α : Type) (F : Finset (Finset α)),
    (∀ A ∈ F, A.card = k) → C ^ k < F.card →
    ∃ G ⊆ F, G.card = r ∧ ∃ K : Finset α, ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K

/-- `ChallengeStatement` is the type of the challenge theorem at universe zero. -/
theorem challengeStatement_holds : ChallengeStatement := by
  intro r hr
  exact OAI.Combinatorics.Sunflower.erdosRadoSunflower.{0} r hr

/-- For `k ≤ 2`, any `k` distinct members form a `k`-sunflower. -/
theorem small_sunflower {α : Type} (k : ℕ) (hk : k ≤ 2) (F : Finset (Finset α))
    (hF : k ≤ F.card) : SubfamilySunflower k F := by
  obtain ⟨G, hGF, hG⟩ := Finset.exists_subset_card_eq hF
  refine ⟨G, hGF, hG, ?_⟩
  rcases Nat.lt_or_ge k 2 with hk2 | hk2
  · have h1 : G.card ≤ 1 := by omega
    exact ⟨∅, fun A hA B hB hAB => absurd (Finset.card_le_one.mp h1 A hA B hB) hAB⟩
  · obtain ⟨x, y, hxy, rfl⟩ := Finset.card_eq_two.mp (by omega : G.card = 2)
    refine ⟨x ∩ y, fun A hA B hB hAB => ?_⟩
    simp only [Finset.mem_insert, Finset.mem_singleton] at hA hB
    rcases hA with rfl | rfl <;> rcases hB with rfl | rfl
    · exact absurd rfl hAB
    · rfl
    · exact Finset.inter_comm _ _
    · exact absurd rfl hAB

/-- The challenge statement answers Problem 20 for every `k`: with `c = C + 2`
and `m = C ^ n + 1` when `k ≥ 3`, and with `c = 3` and `m = k` when `k ≤ 2`. -/
theorem problem20_of_challenge (h : ChallengeStatement) : Problem20 := by
  intro k
  rcases Nat.lt_or_ge k 3 with hk | hk
  · refine ⟨3, by norm_num, fun n hn => ⟨k, ?_, fun α F _ hF =>
      (subfamily_iff_indexed k F).mp (small_sunflower k (by omega) F hF)⟩⟩
    have h3 : 3 ≤ 3 ^ n := Nat.le_self_pow (by omega : n ≠ 0) 3
    exact_mod_cast (by omega : k < 3 ^ n)
  · obtain ⟨C, hC, hsun⟩ := h k hk
    refine ⟨(C : ℝ) + 2, by positivity, fun n hn => ⟨C ^ n + 1, ?_, fun α F hA hF =>
      (subfamily_iff_indexed k F).mp (hsun n α F hA (by omega))⟩⟩
    obtain ⟨j, rfl⟩ : ∃ j, n = j + 1 := ⟨n - 1, by omega⟩
    have h1 : C ^ j ≤ (C + 2) ^ j := Nat.pow_le_pow_left (by omega) j
    have h2 : 1 ≤ C ^ j := Nat.one_le_pow _ _ (by omega)
    have h3 : C ^ (j + 1) + 1 < (C + 2) ^ (j + 1) := by
      rw [pow_succ, pow_succ]
      calc C ^ j * C + 1 < C ^ j * (C + 2) := by rw [Nat.mul_add]; omega
        _ ≤ (C + 2) ^ j * (C + 2) := Nat.mul_le_mul_right _ h1
    exact_mod_cast h3

/-- At `n = 0` the bound fails for every `k ≥ 1` and every `c`: `c ^ 0 = 1`
forces `m = 0`, and the empty family has at least `0` members and no
`k`-sunflower. So the Statement is read for `n ≥ 1`. -/
theorem fails_at_zero (k : ℕ) (hk : 1 ≤ k) (c : ℝ) (m : ℕ) (hm : (m : ℝ) < c ^ 0) :
    ¬ ∀ (α : Type) (F : Finset (Finset α)), (∀ A ∈ F, A.card = 0) → m ≤ F.card →
      IndexedSunflower k F := by
  intro h
  have h1 : (m : ℝ) < 1 := by simpa using hm
  have hm0 : m < 1 := by exact_mod_cast h1
  obtain ⟨s, -, hsF, -⟩ := h ℕ ∅ (by simp) (by omega)
  have h0 := hsF ⟨0, by omega⟩
  simp at h0

/-- The target's hypothesis can be met for every base: `C + 1` singletons. -/
theorem hypothesis_satisfiable (C : ℕ) :
    ∃ F : Finset (Finset ℕ), (∀ A ∈ F, A.card = 1) ∧ C ^ 1 < F.card := by
  refine ⟨(Finset.range (C + 1)).image (fun i => ({i} : Finset ℕ)), ?_, ?_⟩
  · intro A hA
    obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hA
    exact Finset.card_singleton i
  · rw [Finset.card_image_of_injective _ (fun a b h => Finset.singleton_injective h),
      Finset.card_range, pow_one]
    omega

/-- The target's conclusion is not automatic: the triangle
`{{0,1},{0,2},{1,2}}` has three members and no `3`-sunflower. -/
theorem triangle_no_sunflower :
    ¬ SubfamilySunflower 3 ({{0, 1}, {0, 2}, {1, 2}} : Finset (Finset ℕ)) := by
  rintro ⟨G, hGT, hG, K, hK⟩
  have hT : ({{0, 1}, {0, 2}, {1, 2}} : Finset (Finset ℕ)).card = 3 := by decide
  have hGeq := Finset.eq_of_subset_of_card_le hGT (by omega)
  subst hGeq
  have h1 := hK {0, 1} (by simp) {0, 2} (by simp) (by decide)
  have h2 := hK {0, 1} (by simp) {1, 2} (by simp) (by decide)
  -- The intersection inside the predicate uses the classical decision of
  -- equality, so `Finset.mem_inter` is applied at that instance.
  have hmem := @Finset.mem_inter ℕ (fun a b => Classical.propDecidable (a = b))
  have h0 : (0 : ℕ) ∈ K := by
    rw [← h1, hmem]
    simp
  rw [← h2, hmem] at h0
  simp at h0

end Review

#print axioms Review.problem20_of_challenge
#print axioms Review.fails_at_zero
#print axioms Review.subfamily_iff_indexed
#print axioms Review.hypothesis_satisfiable
#print axioms Review.triangle_no_sunflower
#print axioms Review.challengeStatement_holds
