module

public import Mathlib.Order.Antichain
public import Mathlib.Order.Interval.Finset.Nat
public import Mathlib.Data.Nat.GCD.Basic
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Data.Nat.Totient
public import Mathlib.Data.Nat.ModEq

public section

-- Comparison statement adapted from Ben Cresswell's Companion.lean
-- under Apache 2.0. The proof and project imports are omitted.
open Filter Topology
open scoped Classical

theorem ErdosLewin.full_problem (p q : ℕ) (hp : 2 ≤ p) (hq : 2 ≤ q) (hc : p.Coprime q) :
    let represented := fun n : ℕ =>
      ∃ s : Finset ℕ, (s : Set ℕ) ⊆ {x | ∃ i j : ℕ, x = p ^ i * q ^ j} ∧
        IsAntichain (· ∣ ·) (s : Set ℕ) ∧ s.sum id = n
    let locally := fun n : ℕ =>
      ∀ m : ℕ, 0 < m → ∃ t : ℕ, t ≡ n [MOD m] ∧ represented t
    let a := min p q
    let b := max p q
    let d : ℝ :=
      if a = 2 then
        if b = 3 ∨ b = 5 then 1 else if b = 7 then 1 / 2 else if b = 9 then 3 / 4 else 0
      else if a = 3 then
        if b = 4 then 1 / 3 else if b = 5 then 1 else 0
      else 0
    Tendsto (fun N : ℕ => (((Finset.Icc 1 N).filter represented).card : ℝ) / N)
      atTop (𝓝 d) ∧
    Tendsto (fun N : ℕ =>
      (((Finset.Icc 1 N).filter fun n => ¬ represented n).card : ℝ) / N)
      atTop (𝓝 (1 - d)) ∧
    (∃ A : ℕ, 0 < A ∧
      let M := (p*q)^A
      let U := ((Finset.Icc 1 M).filter fun n => n.Coprime (p*q) ∧ locally n).card
      let e := (U : ℝ) * p * q / ((M : ℝ) * (p-1 : ℝ) * (q-1 : ℝ))
      (∀ n : ℕ, n.Coprime (p*q) → (locally n ↔
        ∃ s : Finset ℕ, (s : Set ℕ) ⊆ {x | ∃ i j : ℕ,
          i < A + (2*A+1)*(q^A).totient ∧ j < A + (2*A+1)*(p^A).totient ∧
            x = p^i * q^j} ∧ IsAntichain (· ∣ ·) (s : Set ℕ) ∧ s.sum id ≡ n [MOD M])) ∧
      0 < e ∧ Tendsto (fun N : ℕ => (((Finset.Icc 1 N).filter locally).card : ℝ) / N)
        atTop (𝓝 e) ∧
      Tendsto (fun N : ℕ =>
        (((Finset.Icc 1 N).filter fun n => locally n ∧ ¬represented n).card : ℝ) / N)
        atTop (𝓝 (e-d)) ∧ (e = d ↔ 0 < d)) ∧
    (a = 2 ∧ b = 3 → ∀ n, represented n) ∧
    (¬(a = 2 ∧ b = 3) → ∀ D : ℕ, 0 < D →
      ∃ S : Set ℕ, S.Infinite ∧ S.Pairwise Nat.Coprime ∧
        ∀ n ∈ S, 1 < n ∧ n.Coprime (p*q*D) ∧
          (∀ m B : ℕ, 0 < m → ∃ t : ℕ, B < t ∧ t ≡ n [MOD m] ∧ represented t) ∧
          ¬represented n) := by
  sorry
