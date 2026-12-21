module

public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Algebra.Category.Grp.FiniteGrp
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.CategoryTheory.IsomorphismClasses
public import Mathlib.Data.Nat.Factorization.Basic
public import Mathlib.Data.Set.Card
public import Mathlib.GroupTheory.Index
public import Mathlib.GroupTheory.Rank
public import Mathlib.GroupTheory.Solvable
public import Mathlib.GroupTheory.Subgroup.Simple

/-!
# Erdős Problem 1160: group counts below powers of two

Let `g n` be the number of isomorphism classes of groups of order `n`. The problem asks
whether `g n ≤ g (2^m)` whenever `1 ≤ n ≤ 2^m`. Thomas F. Bloom catalogs the question as
[Erdős Problem 1160](https://www.erdosproblems.com/1160).
Blackburn, Neumann and Venkataraman also ask whether `g(1) + ... + g(2^m - 1) ≤ g(2^m)`
for all large `m`, perhaps from `m = 7`.

The definition of `g` is copied verbatim from `formal-conjectures`
(`FormalConjectures/ErdosProblems/1160.lean` at commit
`9097e2f90e66d2f6244209cb1c07f7120d17ec53`, Copyright 2026 The Formal Conjectures Authors,
under the Apache License 2.0).

The computer-assisted written proof gives the pointwise comparison for every exponent.
The full result in Lean remains conditional.
In `Solution.lean`, `erdos_1160_of_written_proof` derives the pointwise comparison from
four hypotheses. `Erdos1160/CumulativeReductions.lean` gives separate reductions for the
eventual weak sum and the strict sum from `m = 7`. Their hypotheses use project definitions,
so these reductions are outside the comparison.

Three statements have explicit hypotheses on nonabelian simple groups.
The 41 theorems below have deliberate proof holes. `Solution.lean` supplies their proofs, and
Comparator checks them against these statements.
-/

@[expose] public section

open Finset

namespace Erdos1160

/-- $g(n)$, the number of groups of order $n$ up to isomorphism: the number of isomorphism
classes of finite groups $G$ with $\lvert G\rvert = n$. The groups are the objects of
`FiniteGrp.{0}`, and two objects are identified when they are isomorphic. -/
noncomputable def g (n : ℕ) : ℕ :=
  (Quotient.mk (CategoryTheory.isIsomorphicSetoid FiniteGrp.{0}) ''
    {G : FiniteGrp.{0} | Nat.card G = n}).ncard

/-- The number of isomorphism classes of groups of order `n` that satisfy `P`. -/
noncomputable def gWith (P : FiniteGrp.{0} → Prop) (n : ℕ) : ℕ :=
  (Quotient.mk (CategoryTheory.isIsomorphicSetoid FiniteGrp.{0}) ''
    {G : FiniteGrp.{0} | Nat.card G = n ∧ P G}).ncard

/-- The group has a normal subgroup of odd order and index at most 1024. -/
def HasOddNormalSubgroupOfSmallIndex (G : FiniteGrp.{0}) : Prop :=
  ∃ N : Subgroup G, N.Normal ∧ Odd (Nat.card N) ∧ N.index ≤ 1024

/-- `g n ≤ g (2 * n)` for every `n`, and the inequality is strict for positive even `n`. -/
theorem erdos_1160_two_mul :
    ∀ n : ℕ, g n ≤ g (2 * n) ∧ (0 < n → 2 ∣ n → g n < g (2 * n)) := by
  sorry

/-- `g (2^r) < g (2^s)` whenever `r < s` and `s ≥ 2`. -/
theorem erdos_1160_two_pow_lt : ∀ r s : ℕ, r < s → 2 ≤ s → g (2 ^ r) < g (2 ^ s) := by
  sorry

/-- **Li and Qiao's refinement of Higman's lower bound.** `g(2^n) ≥ 2^(2n³/27 - 4n²/9 + 2n/9 - 2)` for every `n ≥ 7`. -/
theorem erdos_1160_higman : ∀ n : ℕ, 7 ≤ n →
    (2 : ℝ) ^ ((2 : ℝ) / 27 * n ^ 3 - 4 / 9 * n ^ 2 + 2 / 9 * n - 2) ≤ g (2 ^ n) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 2`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_two : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 2 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 4`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_four : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 4 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 5`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_five : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 5 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 6`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_six : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 6 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 7`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_seven : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 7 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 8`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_eight : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 8 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 9`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_nine : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 9 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 11`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_eleven : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 11 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 12`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_twelve : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 12 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 13`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_thirteen : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 13 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 14`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_fourteen : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 14 → g n ≤ g (2 ^ m) := by
  sorry

/-- For `1 ≤ n ≤ 2^m`, `g n ≤ g (2^m)` if `n` is divisible by neither `8` nor `12`. -/
theorem erdos_1160_of_not_eight_or_twelve_dvd :
    ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → ¬ 8 ∣ n → ¬ 12 ∣ n → g n ≤ g (2 ^ m) := by
  sorry

/-- For `1 ≤ n ≤ 2^m`, `g n ≤ g (2^m)` if `n` has at most five prime factors, counted with
multiplicity. -/
theorem erdos_1160_of_primeFactorsList_length_le_five :
    ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → n.primeFactorsList.length ≤ 5 → g n ≤ g (2 ^ m) := by
  sorry

/-- If `p` is a prime greater than `2^a` and `2^a * p ≤ 2^m`, then `g (2^a * p) ≤ g (2^m)`. -/
theorem erdos_1160_two_pow_mul_prime :
    ∀ a p m : ℕ, p.Prime → 2 ^ a < p → 2 ^ a * p ≤ 2 ^ m → g (2 ^ a * p) ≤ g (2 ^ m) := by
  sorry

/-- If `1 ≤ n < 2^15`, then `g n < g (2^15)`. -/
theorem erdos_1160_fifteen_strict : ∀ n : ℕ, 0 < n → n < 2 ^ 15 → g n < g (2 ^ 15) := by
  sorry

/-- For `1 ≤ n < 2^15`, the number of nonsimple groups of order `n` up to isomorphism
is strictly less than `g (2^15)`. -/
theorem erdos_1160_nonsimple_fifteen : ∀ n : ℕ, 0 < n → n < 2 ^ 15 →
    gWith (fun G => ¬ IsSimpleGroup G) n < g (2 ^ 15) := by
  sorry

/-- If `1 ≤ n ≤ 2^m` and `m ≤ 15`, then `g n ≤ g (2^m)`. -/
theorem erdos_1160_of_le_fifteen : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → m ≤ 15 → g n ≤ g (2 ^ m) := by
  sorry

/-- For `1 ≤ n ≤ 2^m`, the comparison holds if none of `12`, `32`, `56` and `80` divides `n`. -/
theorem erdos_1160_of_not_dvd : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m →
    ¬ 12 ∣ n → ¬ 32 ∣ n → ¬ 56 ∣ n → ¬ 80 ∣ n → g n ≤ g (2 ^ m) := by
  sorry

/-- For solvable groups of order `n`, write `a` for the exponent of two in `n`. The comparison
holds if `m ≤ 15`, `m ≥ 35740`, `4a + 16 ≤ 3m`, or `m ≥ 27` and `4a + 12 ≤ 3m`. -/
theorem erdos_1160_solvable : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m →
    (m ≤ 15 ∨ 35740 ≤ m ∨ 4 * n.factorization 2 + 16 ≤ 3 * m ∨
      27 ≤ m ∧ 4 * n.factorization 2 + 12 ≤ 3 * m) →
    gWith (fun G => Group.IsSolvable G) n ≤ g (2 ^ m) := by
  sorry

/-- If `n` has at most two distinct prime divisors and `a` is the exponent of two in `n`, the
comparison holds if `m ≤ 15`, `m ≥ 35740`, `4a + 16 ≤ 3m`, or `m ≥ 27` and `4a + 12 ≤ 3m`. -/
theorem erdos_1160_of_two_prime_divisors : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m →
    n.primeFactors.card ≤ 2 →
    (m ≤ 15 ∨ 35740 ≤ m ∨ 4 * n.factorization 2 + 16 ≤ 3 * m ∨
      27 ≤ m ∧ 4 * n.factorization 2 + 12 ≤ 3 * m) → g n ≤ g (2 ^ m) := by
  sorry

/-- From exponent 35740, the strict comparison holds for `1 ≤ n < 2^m` when
seven times the odd part of `n` is at most `m * m.log2`. -/
theorem erdos_1160_of_bounded_odd_part : ∀ n m : ℕ, 0 < n → n < 2 ^ m →
    35740 ≤ m → 7 * (n / 2 ^ n.factorization 2) ≤ m * m.log2 → g n < g (2 ^ m) := by
  sorry

/-- For `m ≥ 35740`, the strict cumulative comparison counts all solvable groups and all
nonsolvable groups whose orders have odd part `q` with `7q ≤ m * m.log2`. -/
theorem cumulative_solvable_and_bounded_odd_part : ∀ m : ℕ, 35740 ≤ m →
    (∑ n ∈ Ico 1 (2 ^ m), if 7 * (n / 2 ^ n.factorization 2) ≤ m * m.log2 then g n
      else gWith (fun G => Group.IsSolvable G) n) < g (2 ^ m) := by
  sorry

/-- For `2^a q ≤ 2^m` with `q` odd and coprime to each `2^i - 1` for `1 ≤ i ≤ a`, the comparison
holds if `m ≤ 15`, `m ≥ 35740`, `4a + 16 ≤ 3m`, `m ≥ 27` and `4a + 12 ≤ 3m`, or both
`a + 12 ≤ m` and `6a + 22 ≤ 5m`. -/
theorem erdos_1160_of_coprime : ∀ a q m : ℕ, Odd q → 2 ^ a * q ≤ 2 ^ m →
    (∀ i, 1 ≤ i → i ≤ a → q.Coprime (2 ^ i - 1)) →
    (m ≤ 15 ∨ 35740 ≤ m ∨ 4 * a + 16 ≤ 3 * m ∨ 27 ≤ m ∧ 4 * a + 12 ≤ 3 * m ∨
      a + 12 ≤ m ∧ 6 * a + 22 ≤ 5 * m) → g (2 ^ a * q) ≤ g (2 ^ m) := by
  sorry

/-- At every exponent the comparison holds for groups with a normal subgroup
of odd order and index at most 1024. -/
theorem erdos_1160_odd_normal_subgroup : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m →
    gWith HasOddNormalSubgroupOfSmallIndex n ≤ g (2 ^ m) := by
  sorry

/-- For an odd prime `p` and `1 ≤ b ≤ 1024` prime to `p`, the comparison holds at
order `p^a b` if the only divisor of `b` congruent to one modulo `p` is one. -/
theorem erdos_1160_of_unique_odd_sylow : ∀ p a b m : ℕ, p.Prime → Odd p → 0 < b →
    b ≤ 1024 → ¬ p ∣ b → (∀ d, d ∣ b → d ≡ 1 [MOD p] → d = 1) →
    p ^ a * b ≤ 2 ^ m → g (p ^ a * b) ≤ g (2 ^ m) := by
  sorry

/-- For an odd prime `p` and `1 ≤ b ≤ 1024` with `b < p`, the comparison holds at order `p^a b`. -/
theorem erdos_1160_of_odd_prime_power : ∀ p a b m : ℕ, p.Prime → Odd p → 0 < b →
    b ≤ 1024 → b < p → p ^ a * b ≤ 2 ^ m → g (p ^ a * b) ≤ g (2 ^ m) := by
  sorry

/-- Let `a` be the exponent of two in `n`. Assume `m ≥ 16` and `4a + 12 ≤ 3m`, with
`4a + 16 ≤ 3m` if `m < 27`. It suffices that the nonabelian simple groups of order
dividing `n` have at most two generators and at most fifteen types per order. -/
theorem erdos_1160_of_simple_census : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → 16 ≤ m →
    4 * n.factorization 2 + 12 ≤ 3 * m → (m < 27 → 4 * n.factorization 2 + 16 ≤ 3 * m) →
    (∀ H : FiniteGrp.{0}, Nat.card H ∣ n → IsSimpleGroup H → ¬ IsMulCommutative H →
      Group.rank H ≤ 2) →
    (∀ s, s ∣ n → gWith (fun H => IsSimpleGroup H ∧ ¬ IsMulCommutative H) s ≤ 15) →
    g n ≤ g (2 ^ m) := by
  sorry

/-- From exponent 35740, two generators and at most fifteen isomorphism types
per order for nonabelian simple groups suffice for the pointwise comparison. -/
theorem erdos_1160_tail_of_simple_census :
    (∀ H : FiniteGrp.{0}, IsSimpleGroup H → ¬ IsMulCommutative H → Group.rank H ≤ 2) →
    (∀ s, gWith (fun H => IsSimpleGroup H ∧ ¬ IsMulCommutative H) s ≤ 15) →
    ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → 35740 ≤ m → g n ≤ g (2 ^ m) := by
  sorry

/-- From exponent 35740, two generators and at most fifteen isomorphism types
per order for nonabelian simple groups suffice for the strict cumulative comparison. -/
theorem cumulative_tail_of_simple_census :
    (∀ H : FiniteGrp.{0}, IsSimpleGroup H → ¬ IsMulCommutative H → Group.rank H ≤ 2) →
    (∀ s, gWith (fun H => IsSimpleGroup H ∧ ¬ IsMulCommutative H) s ≤ 15) →
    ∀ m : ℕ, 35740 ≤ m → ∑ n ∈ Ico 1 (2 ^ m), g n < g (2 ^ m) := by
  sorry

/-- The sum of `g(n)` over `1 ≤ n < 2^7` is strictly less than `g(2^7)`. -/
theorem cumulative_seven : ∑ n ∈ Ico 1 (2 ^ 7), g n < g (2 ^ 7) := by
  sorry

/-- The sum of `g(n)` over `1 ≤ n < 2^8` is strictly less than `g(2^8)`. -/
theorem cumulative_eight : ∑ n ∈ Ico 1 (2 ^ 8), g n < g (2 ^ 8) := by
  sorry

/-- The sum of `g(n)` over `1 ≤ n < 2^9` is strictly less than `g(2^9)`. -/
theorem cumulative_nine_lt : ∑ n ∈ Ico 1 (2 ^ 9), g n < g (2 ^ 9) := by
  sorry

/-- The sum of `g(n)` over `1 ≤ n < 2^10` is strictly less than `g(2^10)`. -/
theorem cumulative_ten_lt : ∑ n ∈ Ico 1 (2 ^ 10), g n < g (2 ^ 10) := by
  sorry

/-- The sum of `g(n)` over `1 ≤ n < 2^11` is strictly less than `g(2^11)`. -/
theorem cumulative_eleven_lt : ∑ n ∈ Ico 1 (2 ^ 11), g n < g (2 ^ 11) := by
  sorry

/-- The sum of `g(n)` over `1 ≤ n < 2^12` is strictly less than `g(2^12)`. -/
theorem cumulative_twelve_lt : ∑ n ∈ Ico 1 (2 ^ 12), g n < g (2 ^ 12) := by
  sorry

/-- The sum of `g(n)` over `1 ≤ n < 2^13` is strictly less than `g(2^13)`. -/
theorem cumulative_thirteen_lt : ∑ n ∈ Ico 1 (2 ^ 13), g n < g (2 ^ 13) := by
  sorry

/-- The sum of `g(n)` over `1 ≤ n < 2^14` is strictly less than `g(2^14)`. -/
theorem cumulative_fourteen_lt : ∑ n ∈ Ico 1 (2 ^ 14), g n < g (2 ^ 14) := by
  sorry

/-- The sum of `g(n)` over `1 ≤ n < 2^15` is strictly less than `g(2^15)`. -/
theorem cumulative_fifteen_lt : ∑ n ∈ Ico 1 (2 ^ 15), g n < g (2 ^ 15) := by
  sorry

end Erdos1160
