import Challenge

/-!
# Grader's checks for the statement-fidelity review of `Erdos561.erdos_561`

Two attacks of the grader's own on the target that `Challenge.lean` states. The file imports
`Challenge` only. It reads the target's type and never uses its proof, which `Challenge.lean`
leaves as `sorry`; `#print axioms` at the end shows that no check here depends on `sorryAx`.

1. Instance choice. The target's meaning could depend on which `Fintype` instances
   `sizeRamsey` receives and which decidability instance the filter receives, for instance
   under the development's `open scoped Classical`. `sizeRamsey_fintype_irrel` and
   `filter_decidable_irrel` show that it does not: any two choices give equal values.
2. The size Ramsey number on the target's own graphs. `sizeRamsey_K2_K2` computes
   `sizeRamsey F(1, (1)) F(1, (1)) = 1` from the definitions, with no use of the target, and
   `target_holds_at_K2` shows that the target's conclusion holds at `s = t = 1`,
   `n = m = (1)`. It would fail if `R ≤ F`, `F \ R`, `IsContained` or the infimum meant
   anything that does not give `R̂(K₂, K₂) = 1`.
-/

open SimpleGraph Finset

namespace Grader561

/-- `F(s, n)` of `Challenge.lean`, written out. -/
abbrev forestF (s : ℕ) (n : Fin s → ℕ) : SimpleGraph (Σ i : Fin s, Fin (n i + 1)) :=
  fromRel (fun (u v : Σ i : Fin s, Fin (n i + 1)) ↦
    Sigma.fst u = Sigma.fst v ∧
      (Fin.val (Sigma.snd u) = 0 ∨ Fin.val (Sigma.snd v) = 0))

/-- The target's right-hand side, written out. -/
abbrev rhs (s t : ℕ) (n : Fin s → ℕ) (m : Fin t → ℕ) : ℕ :=
  ∑ k ∈ Finset.Icc 2 (s + t),
    ((Finset.univ : Finset (Fin s × Fin t)).filter
      (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = k)).sup
        (fun p ↦ n p.1 + m p.2 - 1)

/-- The target's conclusion for given parameters. -/
abbrev concl (s t : ℕ) (n : Fin s → ℕ) (m : Fin t → ℕ) : Prop :=
  sizeRamsey (forestF s n) (forestF t m) = rhs s t n m

/-- The target says that `concl` holds under its hypotheses. -/
theorem target_is_concl :
    (type_of% @Erdos561.erdos_561) =
      ∀ (s t : ℕ), 1 ≤ s → 1 ≤ t → ∀ (n : Fin s → ℕ) (m : Fin t → ℕ),
        Antitone n → Antitone m → (∀ i, 1 ≤ n i) → (∀ j, 1 ≤ m j) →
          concl s t n m := rfl

/-! ## 1. Instance choice -/

/-- `sizeRamsey` does not depend on the `Fintype` instances it receives. -/
theorem sizeRamsey_fintype_irrel {α β : Type*} (i₁ i₂ : Fintype α) (j₁ j₂ : Fintype β)
    (G : SimpleGraph α) (H : SimpleGraph β) :
    @sizeRamsey α β i₁ j₁ G H = @sizeRamsey α β i₂ j₂ G H := rfl

/-- A filter does not depend on the decidability instance it receives. -/
theorem filter_decidable_irrel {ι : Type*} (s : Finset ι) (p : ι → Prop)
    (d₁ d₂ : DecidablePred p) :
    @Finset.filter ι p d₁ s = @Finset.filter ι p d₂ s := by
  congr

/-! ## 2. The size Ramsey number of two single edges -/

/-- The vertices of `F(1, (1))`: the centre `(0, 0)` and the leaf `(0, 1)`. -/
abbrev V1 := Σ i : Fin 1, Fin ((![1] : Fin 1 → ℕ) i + 1)

/-- The map sending the centre to `0` and the leaf to `1`. -/
def toFin2 (v : V1) : Fin 2 := if v.2.val = 0 then 0 else 1

theorem toFin2_injective : Function.Injective toFin2 := by decide

/-- Each edge of `F(1, (1))` goes to the pair `{0, 1}`. -/
theorem toFin2_adj : ∀ u v : V1, (forestF 1 ![1]).Adj u v →
    (toFin2 u = 0 ∧ toFin2 v = 1) ∨ (toFin2 u = 1 ∧ toFin2 v = 0) := by
  decide

/-- A graph on `Fin 2` with the edge `{0, 1}` contains `F(1, (1))`. -/
theorem isContained_of_adj (B : SimpleGraph (Fin 2)) (h : B.Adj 0 1) :
    (forestF 1 ![1]).IsContained B := by
  refine ⟨⟨⟨toFin2, fun {u v} huv => ?_⟩, toFin2_injective⟩⟩
  rcases toFin2_adj u v huv with ⟨hu, hv⟩ | ⟨hu, hv⟩
  · rw [hu, hv]
    exact h
  · rw [hu, hv]
    exact h.symm

/-- The complete graph on `Fin 2` has one edge. -/
theorem top_fin2_ncard : (⊤ : SimpleGraph (Fin 2)).edgeSet.ncard = 1 := by
  have hset : (⊤ : SimpleGraph (Fin 2)).edgeSet = {s(0, 1)} := by
    ext e
    induction e using Sym2.ind with
    | h a b =>
      simp only [mem_edgeSet, top_adj, Set.mem_singleton_iff, Sym2.eq_iff]
      revert a b
      decide
  rw [hset, Set.ncard_singleton]

/-- The complete graph on `Fin 2` arrows `(F(1, (1)), F(1, (1)))`. -/
theorem top_fin2_arrows : ∀ R : SimpleGraph (Fin 2), R ≤ ⊤ →
    (forestF 1 ![1]).IsContained R ∨ (forestF 1 ![1]).IsContained (⊤ \ R) := by
  intro R _
  by_cases h : R.Adj 0 1
  · exact Or.inl (isContained_of_adj R h)
  · have hblue : (⊤ \ R).Adj 0 1 := (sdiff_adj _ _ _ _).mpr ⟨(top_adj _ _).mpr (by decide), h⟩
    exact Or.inr (isContained_of_adj _ hblue)

/-- Every host graph that arrows `(F(1, (1)), F(1, (1)))` has at least one edge. -/
theorem one_le_of_arrows (N : ℕ) (F : SimpleGraph (Fin N))
    (hF : ∀ R : SimpleGraph (Fin N), R ≤ F →
      (forestF 1 ![1]).IsContained R ∨ (forestF 1 ![1]).IsContained (F \ R)) :
    1 ≤ F.edgeSet.ncard := by
  by_contra h0
  have hzero : F.edgeSet.ncard = 0 := by omega
  have hempty : F.edgeSet = ∅ := (Set.ncard_eq_zero (Set.toFinite _)).mp hzero
  have hno : ∀ a b, ¬ F.Adj a b := fun a b hab => by
    have hmem : s(a, b) ∈ F.edgeSet := hab
    rw [hempty] at hmem
    simp at hmem
  have hadj : (forestF 1 ![1]).Adj ⟨0, 0⟩ ⟨0, 1⟩ := by decide
  rcases hF F le_rfl with h | h
  · obtain ⟨c⟩ := h
    exact hno _ _ (c.toHom.map_rel hadj)
  · obtain ⟨c⟩ := h
    exact hno _ _ (c.toHom.map_rel hadj).1

/-- `R̂(K₂, K₂) = 1`, computed from the definitions on the target's own graph. -/
theorem sizeRamsey_K2_K2 : sizeRamsey (forestF 1 ![1]) (forestF 1 ![1]) = 1 := by
  have hmem : 1 ∈ { m | ∃ (n : ℕ) (F : SimpleGraph (Fin n)), F.edgeSet.ncard = m ∧
      ∀ (R : SimpleGraph (Fin n)), R ≤ F →
        (forestF 1 ![1]).IsContained R ∨ (forestF 1 ![1]).IsContained (F \ R) } :=
    ⟨2, ⊤, top_fin2_ncard, top_fin2_arrows⟩
  unfold SimpleGraph.sizeRamsey
  apply le_antisymm (Nat.sInf_le hmem)
  apply le_csInf ⟨1, hmem⟩
  rintro e ⟨N, F, rfl, hF⟩
  exact one_le_of_arrows N F hF

/-- The target's conclusion holds at `s = t = 1`, `n = m = (1)`. -/
theorem target_holds_at_K2 : concl 1 1 ![1] ![1] := by
  show sizeRamsey (forestF 1 ![1]) (forestF 1 ![1]) = rhs 1 1 ![1] ![1]
  rw [sizeRamsey_K2_K2]
  decide

end Grader561

#print axioms Grader561.target_is_concl
#print axioms Grader561.sizeRamsey_fintype_irrel
#print axioms Grader561.filter_decidable_irrel
#print axioms Grader561.sizeRamsey_K2_K2
#print axioms Grader561.target_holds_at_K2
