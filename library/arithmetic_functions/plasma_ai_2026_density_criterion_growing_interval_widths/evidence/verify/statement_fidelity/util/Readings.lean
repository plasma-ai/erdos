import Solution

/-!
Support lemmas for the statement-fidelity review of the Problem 122 targets.
Each lemma checks one reading of the definitions that `Challenge.lean` states
and `Solution.lean` repeats unchanged.

* `hits_eq_ncard`: for `f ≥ 0` at positive indices, `hits` is the claim's
  `Q_f`, the number of all positive integers `n` with `x < n + f n < x + h`.
* `not_clustering_iff`: the negation of `Clustering` is the unfolding that item
  2 of the claim gives, with real `C` and `N`.
* `not_admissible_of_bounded`, `clustering_of_bounded`: a function bounded above
  has no admissible width and so clusters vacuously.
* `criterion_of_bounded`: such a function also satisfies `Criterion`, as item 1
  and the claim's closing convention require.
* `same_divergence_rate`: items 3 and 4 give a clustering function and a
  nondecreasing function that does not cluster, below it, that reach every
  level from the same index on.
-/

open Erdos122

namespace Erdos122Review

/-- For `f ≥ 0` at positive indices, `hits f x h` counts every positive integer
`n` with `x < n + f n < x + h`: the search bound `⌈x + h⌉₊` loses no hit. -/
theorem hits_eq_ncard {f : ℕ → ℝ} (hf : ∀ n : ℕ, 0 < n → 0 ≤ f n) (x h : ℝ) :
    hits f x h =
      Set.ncard {n : ℕ | 0 < n ∧ x < (n : ℝ) + f n ∧ (n : ℝ) + f n < x + h} := by
  unfold hits
  rw [← Set.ncard_coe_finset]
  congr 1
  ext n
  simp only [Finset.coe_filter, Finset.mem_Icc, Set.mem_ofPred]
  constructor
  · rintro ⟨⟨h1, _⟩, h2, h3⟩
    exact ⟨by omega, h2, h3⟩
  · rintro ⟨h1, h2, h3⟩
    refine ⟨⟨by omega, ?_⟩, h2, h3⟩
    have h4 := hf n h1
    have h5 := Nat.le_ceil (x + h)
    have h6 : (n : ℝ) ≤ (⌈x + h⌉₊ : ℝ) := by linarith
    exact_mod_cast h6

/-- Item 2's unfolding: `f` fails to cluster exactly when some admissible width
`F` and some real `C` and `N` have `hits f x (F x) ≤ C * F x` for every real
`x ≥ N`. -/
theorem not_clustering_iff (f : ℕ → ℝ) :
    ¬ Clustering f ↔ ∃ F : ℝ → ℝ, Admissible f F ∧
      ∃ C N : ℝ, ∀ x : ℝ, N ≤ x → (hits f x (F x) : ℝ) ≤ C * F x := by
  constructor
  · intro h
    unfold Clustering at h
    push Not at h
    obtain ⟨F, hF, C, N, hCN⟩ := h
    exact ⟨F, hF, (C : ℝ), (N : ℝ), hCN⟩
  · rintro ⟨F, hF, C, N, hCN⟩ hcl
    obtain ⟨x, hx, hlt⟩ := hcl F hF ⌈C⌉₊ (max ⌈N⌉₊ 1)
    have hm1 : (1 : ℝ) ≤ ((max ⌈N⌉₊ 1 : ℕ) : ℝ) := by exact_mod_cast le_max_right _ _
    have hm2 : ((⌈N⌉₊ : ℕ) : ℝ) ≤ ((max ⌈N⌉₊ 1 : ℕ) : ℝ) := by
      exact_mod_cast le_max_left _ _
    have hN := Nat.le_ceil N
    have hFpos : 0 < F x := hF.1 x (by linarith)
    have h1 := hCN x (by linarith)
    have h2 : C * F x ≤ (⌈C⌉₊ : ℝ) * F x :=
      mul_le_mul_of_nonneg_right (Nat.le_ceil C) hFpos.le
    linarith

/-- A function bounded above has no admissible width. -/
theorem not_admissible_of_bounded {f : ℕ → ℝ} {M : ℝ} (hM : ∀ n : ℕ, f n ≤ M)
    (F : ℝ → ℝ) : ¬ Admissible f F := by
  classical
  rintro ⟨_, hgrow, S, hS, hratio⟩
  obtain ⟨N1, hN1⟩ := hgrow (⌈M⌉₊ + 1)
  obtain ⟨N2, hN2⟩ := hratio 1
  obtain ⟨K, hK1, hK2⟩ : ∃ K : ℕ, N1 ≤ K ∧ N2 ≤ K :=
    ⟨max N1 N2, le_max_left _ _, le_max_right _ _⟩
  -- Every integer from `K` on lies in the exceptional set.
  have hin : ∀ u : ℕ, K ≤ u → u ∈ S := by
    intro u hu
    by_contra hnot
    have h1 := hN2 u (le_trans hK2 hu) hnot
    have h2 := hN1 u (by exact_mod_cast le_trans hK1 hu)
    have h3 := hM u
    have h4 := Nat.le_ceil M
    push_cast at h1 h2
    linarith
  -- A set containing every integer from `K` on does not have density zero.
  obtain ⟨N3, hN3⟩ := hS 2
  have hbound := hN3 (N3 + 2 * K + 1) (by omega)
  have hcard : (Finset.Ico K (N3 + 2 * K + 1)).card ≤
      ((Finset.range (N3 + 2 * K + 1)).filter (fun u => u ∈ S)).card := by
    apply Finset.card_le_card
    intro u hu
    rw [Finset.mem_Ico] at hu
    rw [Finset.mem_filter, Finset.mem_range]
    exact ⟨hu.2, hin u hu.1⟩
  rw [Nat.card_Ico] at hcard
  omega

/-- A function bounded above clusters vacuously. -/
theorem clustering_of_bounded {f : ℕ → ℝ} {M : ℝ} (hM : ∀ n : ℕ, f n ≤ M) :
    Clustering f :=
  fun F hF => absurd hF (not_admissible_of_bounded hM F)

/-- A function bounded above satisfies the criterion: with `L > M` no integer
width lies in the range, so every start is an obstruction. -/
theorem criterion_of_bounded {f : ℕ → ℝ} {M : ℝ} (hM : ∀ n : ℕ, f n ≤ M) :
    Criterion f := by
  classical
  intro C _
  refine ⟨⌈M⌉₊ + 1, 1, by omega, le_rfl, ?_⟩
  intro hdz
  obtain ⟨N, hN⟩ := hdz 2
  have h := hN (N + 1) (by omega)
  rw [Finset.filter_true_of_mem, Finset.card_range] at h
  · omega
  · intro u _
    simp only [obstructions, Set.mem_ofPred]
    intro w hw hmw
    exfalso
    have h1 := hM u
    have h2 := Nat.le_ceil M
    have h3 : ((⌈M⌉₊ + 1 : ℕ) : ℝ) ≤ (w : ℝ) := by exact_mod_cast hw
    push_cast at h3 hmw
    linarith

/-- The Covers sentence on growth: a clustering `f` given by item 3 and its
running minimum `g n = min {f k | k ≥ n}`, which item 4 shows does not cluster,
are at least each level `L` from the same index `N` on. -/
theorem same_divergence_rate :
    ∃ f g : ℕ → ℕ, Clustering (fun n : ℕ => (f n : ℝ)) ∧
      ¬ Clustering (fun n : ℕ => (g n : ℝ)) ∧ Monotone g ∧ (∀ n : ℕ, 0 < g n) ∧
      (∀ n : ℕ, g n ≤ f n) ∧
      ∀ L N : ℕ, (∀ n ≥ N, L ≤ f n) ↔ (∀ n ≥ N, L ≤ g n) := by
  obtain ⟨f, hpos, hgrow, -, hcl⟩ := exists_clustering_below (B := fun n : ℕ => (n : ℝ))
    (by intro a b hab; show (a : ℝ) ≤ (b : ℝ); exact_mod_cast hab)
    (fun L => ⟨L, fun n hn => show (L : ℝ) ≤ (n : ℝ) by exact_mod_cast hn⟩)
  let g : ℕ → ℕ := fun n => sInf (f '' Set.Ici n)
  have hmem : ∀ n : ℕ, ∃ k, n ≤ k ∧ f k = g n := by
    intro n
    obtain ⟨k, hk, hfk⟩ := Nat.sInf_mem (⟨f n, n, le_refl n, rfl⟩ : (f '' Set.Ici n).Nonempty)
    exact ⟨k, hk, hfk⟩
  have hle : ∀ n k : ℕ, n ≤ k → g n ≤ f k := fun n k hk => Nat.sInf_le ⟨k, hk, rfl⟩
  have hlevel : ∀ L N : ℕ, (∀ n ≥ N, L ≤ f n) ↔ (∀ n ≥ N, L ≤ g n) := by
    intro L N
    constructor
    · intro h n hn
      obtain ⟨k, hk, hfk⟩ := hmem n
      rw [← hfk]
      exact h k (le_trans hn hk)
    · intro h n hn
      exact le_trans (h n hn) (hle n n le_rfl)
  have hmono : Monotone g := by
    intro a b hab
    obtain ⟨k, hk, hfk⟩ := hmem b
    rw [← hfk]
    exact hle a k (le_trans hab hk)
  have hgpos : ∀ n : ℕ, 0 < g n := by
    intro n
    obtain ⟨k, _, hfk⟩ := hmem n
    rw [← hfk]
    exact hpos k
  have hggrow : ∀ L : ℕ, ∃ N : ℕ, ∀ n ≥ N, L ≤ g n := by
    intro L
    obtain ⟨N, hN⟩ := hgrow L
    exact ⟨N, (hlevel L N).1 hN⟩
  exact ⟨f, g, hcl, monotone_not_clustering hmono (fun n _ => hgpos n) hggrow, hmono,
    hgpos, fun n => hle n n le_rfl, hlevel⟩

end Erdos122Review
