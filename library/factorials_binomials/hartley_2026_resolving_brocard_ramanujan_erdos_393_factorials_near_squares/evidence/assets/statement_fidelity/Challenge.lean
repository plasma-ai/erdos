module

public import Mathlib

@[expose] public section

/-!
# Factorials near squares and products of nearby integers

Statements of the main results of J. S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393:
factorials near squares and products of nearby integers* (2026), as proved in this repository.
Every statement uses only Mathlib. The proofs (in `Solution.lean`) rest on the height inequality
`Spectral.inequality` of OpenAI's Lean formalization of Beal's conjecture.

## Erdős Problem #393

Erdős and Graham asked for `f(n)`, the least `m` such that `n! = a₁ ⋯ a_t` with integers
`a₁ < ⋯ < a_t ≤ a₁ + m` (erdosproblems.com/393). Two predicates are used:

* `SpreadProduct N m`: `N` is the product of a set of at least two natural numbers lying in one
  window `[a, a + m]`;
* `IsWindow n K`: `n!` is the product of a set of at least two integers in a window `[a, a + K]`
  with `a ≥ 1`; and `f393 n` is the least such `K`.
-/

namespace BrocardErdos

open Finset Real Filter Topology

/-- `N` is the product of at least two distinct natural numbers lying in a window `[a, a + m]`. -/
def SpreadProduct (N m : ℕ) : Prop :=
  ∃ s : Finset ℕ, 2 ≤ s.card ∧ (∏ x ∈ s, x) = N ∧ ∃ a, s ⊆ Icc a (a + m)

/-- `n!` is the product of at least two distinct integers in a window `[a, a + K]`, `a ≥ 1`. -/
def IsWindow (n K : ℕ) : Prop :=
  ∃ (S : Finset ℕ) (a : ℕ), 1 ≤ a ∧ 2 ≤ S.card ∧ (∀ x ∈ S, a ≤ x ∧ x ≤ a + K) ∧
    ∏ x ∈ S, x = n.factorial

/-- Erdős's `f(n)` (Problem #393): the least width of such a window. -/
noncomputable def f393 (n : ℕ) : ℕ := sInf {K | IsWindow n K}

/-! ## Factorials near squares and products of consecutive integers -/

/-- **Theorem A** (Brocard–Ramanujan). `n! + 1` is a square only for `n = 4, 5, 7`. -/
theorem brocard_ramanujan (n : ℕ) :
    (∃ m, n.factorial + 1 = m ^ 2) ↔ n = 4 ∨ n = 5 ∨ n = 7 := by
  sorry

/-- **Theorem B.** `n! = x (x + 1)` only for `n = 2, 3`. -/
theorem factorial_eq_two_consecutive :
    {n : ℕ | ∃ x, n.factorial = x * (x + 1)} = {2, 3} := by
  sorry

/-- **Theorem C.** `n! = x (x + 1) (x + 2)` only for `n = 3, 4, 5, 6`. -/
theorem factorial_eq_three_consecutive :
    {n : ℕ | ∃ x, n.factorial = x * (x + 1) * (x + 2)} = {3, 4, 5, 6} := by
  sorry

/-! ## Erdős Problem #393 -/

/-- **Theorem D**, first level: a window of width 1 works only for `n = 2, 3`. -/
theorem spread_one (n : ℕ) : SpreadProduct n.factorial 1 ↔ n = 2 ∨ n = 3 := by
  sorry

/-- **Theorem D**, second level: a window of width 2 works exactly for `2 ≤ n ≤ 7`. -/
theorem spread_two (n : ℕ) : SpreadProduct n.factorial 2 ↔ 2 ≤ n ∧ n ≤ 7 := by
  sorry

/-- **Theorem F.** `f(n) → ∞`: for every width `K`, no window of width `K` works for large `n`. -/
theorem spread_eventually_false (K : ℕ) : ∃ N : ℕ, ∀ n ≥ N, ¬ SpreadProduct n.factorial K := by
  sorry

/-- **Theorem I** (limit form). `f(n) / n → 1`. -/
theorem f393_div_tendsto_one : Tendsto (fun n : ℕ => (f393 n : ℝ) / n) atTop (𝓝 1) := by
  sorry

/-- **Theorem J(a).** If `n + 1 = k! r` with `k ≥ 3` and `r = 1` or `r ≥ k + 1`, then
`f(n) ≤ n - k`. -/
theorem f393_le_of_dvd (k n r : ℕ) (hk : 3 ≤ k) (hr : n + 1 = k.factorial * r)
    (hr' : r = 1 ∨ k + 1 ≤ r) : f393 n ≤ n - k := by
  sorry

/-- **Theorem J(a).** `n - f(n)` is unbounded. -/
theorem f393_gap_unbounded : ∀ C : ℕ, ∃ n, f393 n + C < n := by
  sorry

/-- **Theorem J(b)** (weak form). For every `δ > 0`, `n - f(n) ≤ (2 + δ) log₂ n` for large `n`. -/
theorem f393_gap_upper (δ : ℝ) (hδ : 0 < δ) :
    ∃ N : ℕ, ∀ n ≥ N, (n : ℝ) ≤ f393 n + (2 + δ) * Real.logb 2 n := by
  sorry

/-- **Proposition 8.3** (2-adic count). A window `[a, b]` whose elements multiply to `n!` has
`n ≤ (b - a) + ⌊log₂ b⌋ + 2 + s₂(n)`. -/
theorem two_adic_window {n a b : ℕ} (S : Finset ℕ) (ha : 1 ≤ a) (hab : a ≤ b)
    (hS : ∀ x ∈ S, a ≤ x ∧ x ≤ b) (hprod : ∏ x ∈ S, x = n.factorial) :
    n ≤ (b - a) + Nat.log 2 b + 2 + (Nat.digits 2 n).sum := by
  sorry

/-- **Proposition 8.8** (windows for `(2^r)!`). A window of width at most `2^r - 3` whose
elements multiply to `(2^r)!` lies above `2^r + 3` and reaches `2 · 2^r`. -/
theorem pow2_window (r a b : ℕ) (S : Finset ℕ) (ha : 1 ≤ a) (hab : a ≤ b)
    (hS : ∀ x ∈ S, a ≤ x ∧ x ≤ b) (hprod : ∏ x ∈ S, x = (2 ^ r).factorial)
    (hw : b - a + 3 ≤ 2 ^ r) :
    2 * 2 ^ r ≤ b ∧ 2 ^ r + 3 ≤ a := by
  sorry

/-! ## Products of factorials -/

/-- **Corollary E.** `a! b! = c!` with `a ≤ b ≤ c - 2` and `c - b ≤ 4` only for `(6, 7, 10)`. -/
theorem factorial_mul_factorial_near {a b c : ℕ} (hab : a ≤ b) (hbc : b + 2 ≤ c)
    (hc4 : c ≤ b + 4) (he : a.factorial * b.factorial = c.factorial) :
    a = 6 ∧ b = 7 ∧ c = 10 := by
  sorry

/-- **Corollary 8.7** (two-factorial case of Erdős #373). `a! b! = c!` has only finitely many
solutions with `2 ≤ a ≤ b ≤ c - 2`. -/
theorem factorial_mul_factorial_finite :
    {p : ℕ × ℕ × ℕ | 2 ≤ p.1 ∧ p.1 ≤ p.2.1 ∧ p.2.1 + 2 ≤ p.2.2 ∧
      p.1.factorial * p.2.1.factorial = p.2.2.factorial}.Finite := by
  sorry

/-! ## Dąbrowski's equation and Erdős #977 -/

/-- **Theorem K** (asymptotic form). For large `n`, every solution of `n! + a² = y²` with `a ≥ 1`
has `n! ≤ a^18`. -/
theorem dabrowski_log : ∃ N : ℕ, ∀ n ≥ N, ∀ a y : ℕ, 1 ≤ a → n.factorial + a ^ 2 = y ^ 2 →
    Real.log (n.factorial : ℝ) ≤ 18 * Real.log (a : ℝ) := by
  sorry

/-- **Theorem K** (asymptotic form). For large `n`, every solution of `n! + a² = y²` with `a ≥ 1`
has `n ≤ a`. -/
theorem dabrowski_le : ∃ N : ℕ, ∀ n ≥ N, ∀ a y : ℕ, 1 ≤ a → n.factorial + a ^ 2 = y ^ 2 →
    n ≤ a := by
  sorry

/-- **Theorem L** (Erdős #977), `n! + 1`: a prime factor at least `0.12 n log n` for large `n`. -/
theorem large_prime_factorial_add_one : ∃ N : ℕ, ∀ n ≥ N, ∃ p : ℕ,
    p.Prime ∧ p ∣ n.factorial + 1 ∧ 0.12 * n * Real.log n ≤ p := by
  sorry

/-- **Theorem L** (Erdős #977), `n! − 1`: a prime factor at least `0.12 n log n` for large `n`. -/
theorem large_prime_factorial_sub_one : ∃ N : ℕ, ∀ n ≥ N, ∃ p : ℕ,
    p.Prime ∧ p ∣ n.factorial - 1 ∧ 0.12 * n * Real.log n ≤ p := by
  sorry

end BrocardErdos
