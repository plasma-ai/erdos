/-
Copyright (c) 2026 midhatn. MIT license, see LICENSE.

Plasma AI adapted Erdos415/Defs.lean and Erdos415.lean from
midhatn/jsp-000342-erdos415-lean at
97ec99b1de98660944c625dbc999b3eb895364a8. This file keeps the definitions and
the theorem statement and replaces the proof with a placeholder.
-/

import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Nat.Totient
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.NumberTheory.Harmonic.EulerMascheroni
import Mathlib.NumberTheory.SumPrimeReciprocals

namespace Erdos415

open Filter

/-- The `i`-th entry of the length-`k` block of consecutive totient values starting at `m + 1`:
`φ(m + 1), φ(m + 2), ..., φ(m + k)`. -/
def totientBlock (m k : ℕ) (i : Fin k) : ℕ :=
  Nat.totient (m + i.val + 1)

/-- A block `φ(m + 1), ..., φ(m + k)` realizes the strict permutation pattern `π : Perm (Fin k)`
if `φ(m + i + 1) < φ(m + j + 1) ↔ π i < π j` for all `i, j : Fin k`.
Note that this automatically forces all `k` values in the block to be pairwise distinct. -/
def RealizesStrict (m k : ℕ) (π : Equiv.Perm (Fin k)) : Prop :=
  ∀ i j : Fin k, totientBlock m k i < totientBlock m k j ↔ π i < π j

/-- Every strict permutation pattern of length `k` occurs in some block `φ(m+1), ..., φ(m+k)`
with `m + k ≤ n`. -/
def AllStrictPatterns (n k : ℕ) : Prop :=
  ∀ π : Equiv.Perm (Fin k), ∃ m : ℕ, m + k ≤ n ∧ RealizesStrict m k π

/-- `F_str n` is the largest `k ≤ n` such that all `k!` strict ordering patterns occur among
`φ(m + 1), ..., φ(m + k)` with `m + k ≤ n`. -/
noncomputable def F_str (n : ℕ) : ℕ := by
  classical
  exact ((Finset.range (n + 1)).filter (fun k => AllStrictPatterns n k)).sup id

/-- There exists a strictly decreasing block `φ(m + 1) > φ(m + 2) > ... > φ(m + k)`
with `m + k ≤ n`. -/
def HasDecreasing (n k : ℕ) : Prop :=
  ∃ m : ℕ, m + k ≤ n ∧ ∀ i j : Fin k, i < j → totientBlock m k j < totientBlock m k i

/-- There exists a strictly increasing block `φ(m + 1) < φ(m + 2) < ... < φ(m + k)`
with `m + k ≤ n`. -/
def HasIncreasing (n k : ℕ) : Prop :=
  ∃ m : ℕ, m + k ≤ n ∧ ∀ i j : Fin k, i < j → totientBlock m k i < totientBlock m k j

/-- `D_str n` is the largest `k ≤ n` such that a strictly decreasing block of length `k`
occurs with `m + k ≤ n`. -/
noncomputable def D_str (n : ℕ) : ℕ := by
  classical
  exact ((Finset.range (n + 1)).filter (fun k => HasDecreasing n k)).sup id

/-- Iterated natural logarithm: `iterLog 0 x = x`, `iterLog (r + 1) x = Real.log (iterLog r x)`. -/
noncomputable def iterLog : ℕ → ℝ → ℝ
  | 0, x => x
  | r + 1, x => Real.log (iterLog r x)

/-- The convergent constant `α = ∑_p (1/p) * log((1 - 1/p)⁻¹)` appearing in the second-order
asymptotic term of `F_str` and `D_str` (Pollack–Pomerance–Treviño 2013; Chojecki 2026). -/
noncomputable def alphaConst : ℝ :=
  ∑' p : Nat.Primes, Real.log ((1 - 1 / (p : ℝ))⁻¹) / (p : ℝ)

/-- Count of `m ∈ {1, ..., x}` with `φ(m) < φ(m + 1)`. -/
def N_lt (x : ℕ) : ℕ :=
  ((Finset.Icc 1 x).filter (fun m => Nat.totient m < Nat.totient (m + 1))).card

/-- Count of `m ∈ {1, ..., x}` with `φ(m) > φ(m + 1)`. -/
def N_gt (x : ℕ) : ℕ :=
  ((Finset.Icc 1 x).filter (fun m => Nat.totient (m + 1) < Nat.totient m)).card

/-- Count of `m ∈ {1, ..., x}` with `φ(m) = φ(m + 1)`. -/
def N_eq (x : ℕ) : ℕ :=
  ((Finset.Icc 1 x).filter (fun m => Nat.totient m = Nat.totient (m + 1))).card

/-- A weak ordering pattern on `Fin k` is given by pairwise comparisons. -/
def RealizesWeak (m k : ℕ) (w : Fin k → Fin k → Ordering) : Prop :=
  ∀ i j : Fin k, compare (totientBlock m k i) (totientBlock m k j) = w i j

/-- The "natural" weak ordering pattern of length `k`, mimicking `φ(1), ..., φ(k)`. -/
def naturalWeakOrder (k : ℕ) (i j : Fin k) : Ordering :=
  compare (Nat.totient (i.val + 1)) (Nat.totient (j.val + 1))

/-- Count of starting positions `m ∈ {0, ..., x - 1}` (i.e. `m + 1 ∈ {1, ..., x}`)
realizing a weak ordering pattern `w` of length `k`. -/
noncomputable def countWeak (w : Fin k → Fin k → Ordering) (x : ℕ) : ℕ := by
  classical
  exact ((Finset.range x).filter (fun m => RealizesWeak m k w)).card

open Topology

theorem erdos_415_complete :
    Tendsto (fun x : ℕ =>
      ((F_str x : ℝ) - iterLog 3 (x : ℝ) / iterLog 6 (x : ℝ)) /
        (iterLog 3 (x : ℝ) / (iterLog 6 (x : ℝ)) ^ 2))
      atTop (𝓝 (alphaConst - Real.eulerMascheroniConstant)) ∧
    Tendsto (fun x : ℕ =>
      ((D_str x : ℝ) - iterLog 3 (x : ℝ) / iterLog 6 (x : ℝ)) /
        (iterLog 3 (x : ℝ) / (iterLog 6 (x : ℝ)) ^ 2))
      atTop (𝓝 (alphaConst - Real.eulerMascheroniConstant)) ∧
    Tendsto (fun x : ℕ => (F_str x : ℝ) / (iterLog 3 (x : ℝ) / iterLog 6 (x : ℝ))) atTop (𝓝 1) ∧
    Tendsto (fun x : ℕ => (D_str x : ℝ) / (iterLog 3 (x : ℝ) / iterLog 6 (x : ℝ))) atTop (𝓝 1) ∧
    Tendsto (fun x : ℕ => (F_str x : ℝ) / iterLog 3 (x : ℝ)) atTop (𝓝 0) ∧
    (¬ ∃ c : ℝ, 0 < c ∧
      Tendsto (fun n : ℕ => (F_str n : ℝ) / iterLog 3 (n : ℝ)) atTop (𝓝 c)) ∧
    (∀ (r : ℕ) (σ : Equiv.Perm (Fin r)), Set.Infinite {m : ℕ | RealizesStrict m r σ}) ∧
    (F_str 826 = 3 ∧ HasDecreasing 826 4 ∧ ¬ HasIncreasing 826 4) ∧
    (¬ ∀ n ≥ 1, ¬ HasDecreasing n (F_str n + 1)) ∧
    Tendsto (fun x : ℕ => (N_lt x : ℝ) / (x : ℝ)) atTop (𝓝 (1 / 2)) ∧
    Tendsto (fun x : ℕ => (N_gt x : ℝ) / (x : ℝ)) atTop (𝓝 (1 / 2)) ∧
    Tendsto (fun x : ℕ => (N_eq x : ℝ) / (x : ℝ)) atTop (𝓝 0) ∧
    Tendsto (fun x : ℕ => (countWeak (naturalWeakOrder 2) x : ℝ) / (x : ℝ)) atTop (𝓝 0) ∧
    (¬ ∃ d > 0, Tendsto (fun x : ℕ => (countWeak (naturalWeakOrder 2) x : ℝ) / (x : ℝ)) atTop (𝓝 d)) := by
  sorry

end Erdos415
