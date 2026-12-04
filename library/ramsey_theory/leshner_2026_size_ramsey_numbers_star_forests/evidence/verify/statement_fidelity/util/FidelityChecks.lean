import Challenge

/-!
# Statement-fidelity checks for `Erdos561.erdos_561`

Checks of what the target that `Challenge.lean` states means, for the statement-fidelity
review of the Problem 561 target. The file imports `Challenge` only. It reads the target's
type and never uses its proof, which `Challenge.lean` leaves as `sorry`; `#print axioms` at
the end shows that no check here depends on `sorryAx`.
-/

open SimpleGraph Finset

namespace Review561

/-- The graph that `Challenge.lean`'s local notation `F(s, n)` writes, as a definition. -/
def starF (s : ℕ) (n : Fin s → ℕ) : SimpleGraph (Σ i : Fin s, Fin (n i + 1)) :=
  fromRel (fun (u v : Σ i : Fin s, Fin (n i + 1)) ↦
    Sigma.fst u = Sigma.fst v ∧
      (Fin.val (Sigma.snd u) = 0 ∨ Fin.val (Sigma.snd v) = 0))

/-- The right-hand side of the target, as a definition. -/
def rhs (s t : ℕ) (n : Fin s → ℕ) (m : Fin t → ℕ) : ℕ :=
  ∑ k ∈ Finset.Icc 2 (s + t),
    ((Finset.univ : Finset (Fin s × Fin t)).filter
      (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = k)).sup
        (fun p ↦ n p.1 + m p.2 - 1)

/-- The set whose infimum `sizeRamsey` takes: the edge counts of host graphs on `Fin N` that
arrow `(G, H)`. -/
def hostSet {α β : Type*} (G : SimpleGraph α) (H : SimpleGraph β) : Set ℕ :=
  { e | ∃ (N : ℕ) (F : SimpleGraph (Fin N)), F.edgeSet.ncard = e ∧
    ∀ (R : SimpleGraph (Fin N)), R ≤ F → G.IsContained R ∨ H.IsContained (F \ R) }

/-! ## 1. The target's type -/

-- The constants the target names, printed with their full names.
set_option pp.fullNames true in
#check @Erdos561.erdos_561

/-- The target's type is this proposition, up to unfolding `starF` and `rhs`. -/
theorem target_type :
    (type_of% @Erdos561.erdos_561) =
      ∀ (s t : ℕ), 1 ≤ s → 1 ≤ t →
      ∀ (n : Fin s → ℕ) (m : Fin t → ℕ),
        Antitone n → Antitone m → (∀ i, 1 ≤ n i) → (∀ j, 1 ≤ m j) →
        sizeRamsey (starF s n) (starF t m) = rhs s t n m := rfl

/-- `sizeRamsey` is the infimum of `hostSet`. -/
theorem sizeRamsey_eq_sInf {α β : Type*} [Fintype α] [Fintype β]
    (G : SimpleGraph α) (H : SimpleGraph β) : sizeRamsey G H = sInf (hostSet G H) := rfl

end Review561

-- The statement's text, elaborated in the context of the development's `Erdos561.lean`
-- (`namespace Erdos561`, `open SimpleGraph Finset`, `open scoped Classical`), is the
-- challenge's type up to renaming bound variables: the classical instance does not replace
-- the decidability instance of the filter.
namespace Erdos561
open SimpleGraph Finset
open scoped Classical
#guard_expr (type_of% @Erdos561.erdos_561) =ₐ
    ∀ (s t : ℕ), 1 ≤ s → 1 ≤ t →
    ∀ (n : Fin s → ℕ) (m : Fin t → ℕ),
      Antitone n → Antitone m → (∀ i, 1 ≤ n i) → (∀ j, 1 ≤ m j) →
      sizeRamsey
        (fromRel (fun (u v : Σ i : Fin s, Fin (n i + 1)) ↦
          Sigma.fst u = Sigma.fst v ∧
            (Fin.val (Sigma.snd u) = 0 ∨ Fin.val (Sigma.snd v) = 0)))
        (fromRel (fun (u v : Σ i : Fin t, Fin (m i + 1)) ↦
          Sigma.fst u = Sigma.fst v ∧
            (Fin.val (Sigma.snd u) = 0 ∨ Fin.val (Sigma.snd v) = 0))) =
        ∑ k ∈ Finset.Icc 2 (s + t),
          ((Finset.univ : Finset (Fin s × Fin t)).filter
            (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = k)).sup
              (fun p ↦ n p.1 + m p.2 - 1)

-- The guard above can fail. With indices from `0` in the filter it fails:
/-- is not alpha-equivalent to -/
#guard_msgs (substring := true) in
#guard_expr (type_of% @Erdos561.erdos_561) =ₐ
    ∀ (s t : ℕ), 1 ≤ s → 1 ≤ t →
    ∀ (n : Fin s → ℕ) (m : Fin t → ℕ),
      Antitone n → Antitone m → (∀ i, 1 ≤ n i) → (∀ j, 1 ≤ m j) →
      sizeRamsey
        (fromRel (fun (u v : Σ i : Fin s, Fin (n i + 1)) ↦
          Sigma.fst u = Sigma.fst v ∧
            (Fin.val (Sigma.snd u) = 0 ∨ Fin.val (Sigma.snd v) = 0)))
        (fromRel (fun (u v : Σ i : Fin t, Fin (m i + 1)) ↦
          Sigma.fst u = Sigma.fst v ∧
            (Fin.val (Sigma.snd u) = 0 ∨ Fin.val (Sigma.snd v) = 0))) =
        ∑ k ∈ Finset.Icc 2 (s + t),
          ((Finset.univ : Finset (Fin s × Fin t)).filter
            (fun p ↦ p.1.val + p.2.val = k)).sup
              (fun p ↦ n p.1 + m p.2 - 1)

-- And with the classical decidability instance in the filter it fails too:
/-- is not alpha-equivalent to -/
#guard_msgs (substring := true) in
#guard_expr (type_of% @Erdos561.erdos_561) =ₐ
    ∀ (s t : ℕ), 1 ≤ s → 1 ≤ t →
    ∀ (n : Fin s → ℕ) (m : Fin t → ℕ),
      Antitone n → Antitone m → (∀ i, 1 ≤ n i) → (∀ j, 1 ≤ m j) →
      sizeRamsey
        (fromRel (fun (u v : Σ i : Fin s, Fin (n i + 1)) ↦
          Sigma.fst u = Sigma.fst v ∧
            (Fin.val (Sigma.snd u) = 0 ∨ Fin.val (Sigma.snd v) = 0)))
        (fromRel (fun (u v : Σ i : Fin t, Fin (m i + 1)) ↦
          Sigma.fst u = Sigma.fst v ∧
            (Fin.val (Sigma.snd u) = 0 ∨ Fin.val (Sigma.snd v) = 0))) =
        ∑ k ∈ Finset.Icc 2 (s + t),
          (@Finset.filter (Fin s × Fin t) (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = k)
            (fun _ ↦ Classical.propDecidable _) Finset.univ).sup
              (fun p ↦ n p.1 + m p.2 - 1)
end Erdos561

namespace Review561

/-! ## 2. The star forest -/

theorem starF_adj (s : ℕ) (n : Fin s → ℕ) (u v : Σ i : Fin s, Fin (n i + 1)) :
    (starF s n).Adj u v ↔ u ≠ v ∧ u.1 = v.1 ∧ (u.2.val = 0 ∨ v.2.val = 0) := by
  simp only [starF, fromRel_adj]
  constructor
  · rintro ⟨hne, ⟨h1, h2⟩ | ⟨h1, h2⟩⟩
    · exact ⟨hne, h1, h2⟩
    · exact ⟨hne, h1.symm, h2.symm⟩
  · rintro ⟨hne, h1, h2⟩
    exact ⟨hne, Or.inl ⟨h1, h2⟩⟩

/-- The centre `(i, 0)` is adjacent exactly to the vertices `(i, b)` with `b ≠ 0`. -/
theorem centre_adj (s : ℕ) (n : Fin s → ℕ) (i j : Fin s) (b : Fin (n j + 1)) :
    (starF s n).Adj ⟨i, 0⟩ ⟨j, b⟩ ↔ i = j ∧ b.val ≠ 0 := by
  rw [starF_adj]
  constructor
  · rintro ⟨hne, h1, -⟩
    have hij : i = j := h1
    subst hij
    refine ⟨rfl, fun hb => hne ?_⟩
    have hb0 : b = 0 := Fin.ext (by simp [hb])
    subst hb0
    rfl
  · rintro ⟨rfl, hb⟩
    refine ⟨fun h => hb ?_, rfl, Or.inl (by simp)⟩
    have h0 := eq_of_heq (Sigma.mk.inj_iff.mp h).2
    rw [← h0]
    simp

/-- A leaf `(i, a)` with `a ≠ 0` is adjacent exactly to the centre `(i, 0)`. -/
theorem leaf_adj (s : ℕ) (n : Fin s → ℕ) (i j : Fin s) (a : Fin (n i + 1))
    (b : Fin (n j + 1)) (ha : a.val ≠ 0) :
    (starF s n).Adj ⟨i, a⟩ ⟨j, b⟩ ↔ i = j ∧ b.val = 0 := by
  rw [starF_adj]
  constructor
  · rintro ⟨-, h1, h2⟩
    exact ⟨h1, h2.resolve_left ha⟩
  · rintro ⟨rfl, hb⟩
    refine ⟨fun h => ha ?_, rfl, Or.inr hb⟩
    have h0 := eq_of_heq (Sigma.mk.inj_iff.mp h).2
    rw [h0]
    exact hb

/-! ## 3. The order hypotheses -/

theorem antitone_iff {s : ℕ} (n : Fin s → ℕ) :
    Antitone n ↔ ∀ i j : Fin s, i.val ≤ j.val → n j ≤ n i :=
  ⟨fun h _ _ hij => h hij, fun h i j hij => h i j hij⟩

/-! ## 4. The maximum, the indexing and the subtraction -/

/-- Every `k` with `2 ≤ k ≤ s + t` has a pair in range. -/
theorem filter_nonempty {s t : ℕ} (hs : 1 ≤ s) (ht : 1 ≤ t) {k : ℕ}
    (hk : k ∈ Finset.Icc 2 (s + t)) :
    ((Finset.univ : Finset (Fin s × Fin t)).filter
      (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = k)).Nonempty := by
  rw [Finset.mem_Icc] at hk
  by_cases h : k ≤ t
  · refine ⟨(⟨0, by omega⟩, ⟨k - 2, by omega⟩), ?_⟩
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    omega
  · refine ⟨(⟨k - t - 1, by omega⟩, ⟨t - 1, by omega⟩), ?_⟩
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    omega

/-- The claim's `l_k` with indices from `1`: the largest `N i + M j - 1` over
`1 ≤ i ≤ s`, `1 ≤ j ≤ t`, `i + j = k`, where `N i` stands for `n_i` and `M j` for `m_j`. -/
def lOne (s t : ℕ) (N M : ℕ → ℕ) (k : ℕ) : ℕ :=
  ((Finset.Icc 1 s ×ˢ Finset.Icc 1 t).filter (fun q : ℕ × ℕ ↦ q.1 + q.2 = k)).sup
    (fun q ↦ N q.1 + M q.2 - 1)

/-- Each summand of the target is the claim's `l_k`, read with indices from `1`. -/
theorem sup_eq_lOne (s t : ℕ) (n : Fin s → ℕ) (m : Fin t → ℕ) (N M : ℕ → ℕ)
    (hN : ∀ i : Fin s, N (i.val + 1) = n i) (hM : ∀ j : Fin t, M (j.val + 1) = m j)
    (k : ℕ) :
    ((Finset.univ : Finset (Fin s × Fin t)).filter
      (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = k)).sup (fun p ↦ n p.1 + m p.2 - 1)
      = lOne s t N M k := by
  apply le_antisymm
  · apply Finset.sup_le
    intro p hp
    rw [Finset.mem_filter] at hp
    have h1 := p.1.isLt
    have h2 := p.2.isLt
    have hmem : (p.1.val + 1, p.2.val + 1) ∈
        (Finset.Icc 1 s ×ˢ Finset.Icc 1 t).filter (fun q : ℕ × ℕ ↦ q.1 + q.2 = k) := by
      simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_Icc]
      omega
    have := Finset.le_sup (f := fun q : ℕ × ℕ ↦ N q.1 + M q.2 - 1) hmem
    simp only [hN, hM] at this
    exact this
  · apply Finset.sup_le
    intro q hq
    simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_Icc] at hq
    have h1 : q.1 - 1 < s := by omega
    have h2 : q.2 - 1 < t := by omega
    have e1 : N q.1 = n ⟨q.1 - 1, h1⟩ := by
      rw [← hN ⟨q.1 - 1, h1⟩]
      congr 1
      show q.1 = q.1 - 1 + 1
      omega
    have e2 : M q.2 = m ⟨q.2 - 1, h2⟩ := by
      rw [← hM ⟨q.2 - 1, h2⟩]
      congr 1
      show q.2 = q.2 - 1 + 1
      omega
    have hmem : ((⟨q.1 - 1, h1⟩ : Fin s), (⟨q.2 - 1, h2⟩ : Fin t)) ∈
        (Finset.univ : Finset (Fin s × Fin t)).filter
          (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = k) := by
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      omega
    have := Finset.le_sup (f := fun p : Fin s × Fin t ↦ n p.1 + m p.2 - 1) hmem
    rw [e1, e2]
    exact this

/-- The target's right-hand side is the claim's `∑_{k=2}^{s+t} l_k` with indices from `1`. -/
theorem rhs_eq_one_indexed (s t : ℕ) (n : Fin s → ℕ) (m : Fin t → ℕ) (N M : ℕ → ℕ)
    (hN : ∀ i : Fin s, N (i.val + 1) = n i) (hM : ∀ j : Fin t, M (j.val + 1) = m j) :
    rhs s t n m = ∑ k ∈ Finset.Icc 2 (s + t), lOne s t N M k :=
  Finset.sum_congr rfl (fun k _ => sup_eq_lOne s t n m N M hN hM k)

/-- Under the hypotheses each truncated difference is the true one. -/
theorem sub_exact {a b : ℕ} (ha : 1 ≤ a) (hb : 1 ≤ b) : (a + b - 1 : ℕ) + 1 = a + b := by
  omega

/-- Under the hypotheses the right-hand side is at least `1`. -/
theorem rhs_pos {s t : ℕ} (hs : 1 ≤ s) (ht : 1 ≤ t) (n : Fin s → ℕ) (m : Fin t → ℕ)
    (hn1 : ∀ i, 1 ≤ n i) (hm1 : ∀ j, 1 ≤ m j) : 1 ≤ rhs s t n m := by
  have h2 : 2 ∈ Finset.Icc 2 (s + t) := Finset.mem_Icc.mpr ⟨le_rfl, by omega⟩
  have hp : ((⟨0, hs⟩ : Fin s), (⟨0, ht⟩ : Fin t)) ∈
      (Finset.univ : Finset (Fin s × Fin t)).filter
        (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = 2) := by
    simp
  have a := hn1 ⟨0, hs⟩
  have b := hm1 ⟨0, ht⟩
  calc 1 ≤ n ⟨0, hs⟩ + m ⟨0, ht⟩ - 1 := by omega
    _ ≤ _ := Finset.le_sup (f := fun p : Fin s × Fin t ↦ n p.1 + m p.2 - 1) hp
    _ ≤ rhs s t n m :=
      Finset.single_le_sum (f := fun k ↦ ((Finset.univ : Finset (Fin s × Fin t)).filter
          (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = k)).sup (fun p ↦ n p.1 + m p.2 - 1))
        (fun _ _ ↦ Nat.zero_le _) h2

/-! ## 5. The size Ramsey number and its default value -/

/-- For a value `e ≥ 1`, `sizeRamsey G H = e` says exactly that some host graph with `e` edges
arrows `(G, H)` and every arrowing host graph has at least `e` edges. The default value `0` of
an empty infimum cannot produce such an `e`. -/
theorem sizeRamsey_eq_iff {α β : Type*} [Fintype α] [Fintype β]
    (G : SimpleGraph α) (H : SimpleGraph β) (e : ℕ) (he : 1 ≤ e) :
    sizeRamsey G H = e ↔
      (∃ (N : ℕ) (F : SimpleGraph (Fin N)), F.edgeSet.ncard = e ∧
          ∀ R : SimpleGraph (Fin N), R ≤ F → G.IsContained R ∨ H.IsContained (F \ R)) ∧
      (∀ (N : ℕ) (F : SimpleGraph (Fin N)),
          (∀ R : SimpleGraph (Fin N), R ≤ F → G.IsContained R ∨ H.IsContained (F \ R)) →
          e ≤ F.edgeSet.ncard) := by
  rw [sizeRamsey_eq_sInf]
  constructor
  · intro h
    rcases Set.eq_empty_or_nonempty (hostSet G H) with hc | hne
    · rw [hc, Nat.sInf_empty] at h
      omega
    refine ⟨?_, ?_⟩
    · have hmem := Nat.sInf_mem hne
      rw [h] at hmem
      exact hmem
    · intro N F hF
      rw [← h]
      exact Nat.sInf_le ⟨N, F, rfl, hF⟩
  · rintro ⟨hmem, hlow⟩
    apply le_antisymm
    · exact Nat.sInf_le hmem
    · apply le_csInf ⟨e, hmem⟩
      rintro x ⟨N, F, rfl, hF⟩
      exact hlow N F hF

/-! ## 6. Concrete values of the right-hand side -/

-- `R̂(K₂, K₂) = 1`.
theorem rhs_K2_K2 : rhs 1 1 ![1] ![1] = 1 := by decide

-- With `t = 1` and `m₁ = 1` the second forest is one edge, and `R̂(F₁, K₂)` is the number of
-- edges of `F₁`, here `2 + 2 + 1 = 5`.
theorem rhs_forest_K2 : rhs 3 1 ![2, 2, 1] ![1] = 5 := by decide

-- `s = t = 2`, `n = (3, 1)`, `m = (2, 2)`: `l₂ = 4`, `l₃ = max (4, 2) = 4`, `l₄ = 2`.
theorem rhs_2_2 : rhs 2 2 ![3, 1] ![2, 2] = 10 := by decide

/-- A wrong reading of the indexing, with `i + j = k` taken on indices from `0`. -/
def rhsZeroIndexed (s t : ℕ) (n : Fin s → ℕ) (m : Fin t → ℕ) : ℕ :=
  ∑ k ∈ Finset.Icc 2 (s + t),
    ((Finset.univ : Finset (Fin s × Fin t)).filter
      (fun p ↦ p.1.val + p.2.val = k)).sup
        (fun p ↦ n p.1 + m p.2 - 1)

-- The wrong reading gives `1`, not the `5` edges of `F₁`: the test above can fail.
theorem rhsZeroIndexed_forest_K2 : rhsZeroIndexed 3 1 ![2, 2, 1] ![1] = 1 := by decide

end Review561

#print axioms Review561.target_type
#print axioms Review561.sizeRamsey_eq_sInf
#print axioms Review561.centre_adj
#print axioms Review561.leaf_adj
#print axioms Review561.antitone_iff
#print axioms Review561.filter_nonempty
#print axioms Review561.rhs_eq_one_indexed
#print axioms Review561.rhs_pos
#print axioms Review561.sizeRamsey_eq_iff
#print axioms Review561.rhs_K2_K2
#print axioms Review561.rhs_forest_K2
#print axioms Review561.rhs_2_2
#print axioms Review561.rhsZeroIndexed_forest_K2
