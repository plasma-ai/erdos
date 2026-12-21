module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Algebra.GCDMonoid.Finset
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Computability.Partrec
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Data.Nat.Find
public import Mathlib.Data.Nat.Prime.Defs
public import Mathlib.Data.Nat.Sqrt
public import Mathlib.Order.Interval.Finset.Nat
public import Mathlib.Topology.MetricSpace.Pseudo.Defs

/-!
# Erdős Problem 361: exact values for forbidden subset sums

For `c > 0` and a large positive integer `n`, let `f_c(n)` be the largest size
of a set `A ⊆ {1, …, ⌊c n⌋}` such that `n` is not the sum of any subset of `A`.
Erdős and Graham (1980, p. 59) ask how many positive integers strictly below
`n / k` can be chosen this way for fixed `k` and large `n`. They also ask how
the answer varies with `n`. Bloom's catalog states the question for a real
parameter and with the inclusive upper bound `⌊c n⌋`.

**Claim.** For every fixed real `c > 0` and all sufficiently large `n`,
the exact maximum is `Counts.directValue c n`. The threshold depends on
`c` and is not explicit. The separate recurrence `Exact.finiteMaximum`
computes the answer for every integer endpoint and target. For `c ≥ 1`
and every positive `n`, the maximum is `⌊c n⌋₊ - (n + 1) / 2`, with natural
number division.

The difference between `f_c(n)` and
`n · leadingCoefficient c n + Counts.squareRootCorrection c n` is
bounded for each fixed `c`. The leading coefficient comes from the band,
prime ramp and prime power constructions below, with a reflection when
`1 / 2 < c < 1`. The normalized maximum has no limit for `0 < c < 1`.

At `c = 1 / k`, the leading term is `n / (k * min (leastNondivisor n) (k + 1))`
for both endpoint conventions. The exact values for large `n` are given by
`Reciprocal.davisValue` at their respective integer endpoints.

For every real `c > 0` and `ε > 0` there are
positive integers `Q` and `N` and a table `b` of rational numbers such that

  `|f_c(n) / n - b (gcd n Q)| ≤ ε` for every `n ≥ N`.

The theorem `limiting_profile` gives a unique profile `Φ_c` with
`f_c(n) = Φ_c(n) · n + o(n)` and rational gcd table approximations to `Φ_c`
that hold for every `n`. Each computability theorem asserts that a total
computable function returns the period, cutoff and table from positive
rational input codes. The real-parameter form uses a rational approximation
of specified accuracy.

Matijasevick (arXiv:2611.17205) gives limits along subsequences with a fixed
small least non-divisor. These agree with the reciprocal formula where both
apply.

Thomas F. Bloom catalogs the question as
[Erdős Problem 361](https://www.erdosproblems.com/361).
This project defines `maximumSizeReal` directly. The `formal-conjectures`
statement `erdos_361` uses `subsetSumAvoidanceNumber` in
`FormalConjectures/ErdosProblems/361.lean` at commit
`3fa745850e48108a793e2fd06e1e5560650a1a50`. The proof in
`scripts/StatementCheck.lean` identifies the two definitions and transfers
the exact and asymptotic results to that quantity.

The sets `A` are finite sets of distinct positive integers, and the empty subset is
included, so no set avoids `n = 0` and all three maxima are `0` there. The approximation
to the normalized maximum holds for `n ≥ N > 0`, and the profile's table
approximation includes `n = 0`. `⌊c n⌋₊` is the floor in `ℕ`, which is `0` when
`c n < 1`.

The fourteen comparison targets below have deliberate proof holes. `Solution.lean` supplies
their proofs, and Comparator checks them against these statements.
-/

@[expose] public section

namespace Erdos361

/-- No subset of A has sum n. -/
def Avoids (A : Finset ℕ) (n : ℕ) : Prop :=
  ∀ B ∈ A.powerset, ∑ b ∈ B, b ≠ n

-- Use the same lattice instance for the three natural-number maxima as
-- Erdos361.Statement, whose imports do not include the square-root theory.
attribute [local instance high] DistribLattice.toLattice in
/-- Maximum cardinality of a subset of [1, floor(c n)] avoiding sum n. -/
noncomputable def maximumSize (c : ℚ) (n : ℕ) : ℕ := by
  classical
  exact (((Finset.Icc 1 ⌊c * n⌋₊).powerset).filter (fun A => Avoids A n)).sup Finset.card

attribute [local instance high] DistribLattice.toLattice in
/-- Maximum cardinality for a real endpoint parameter. -/
noncomputable def maximumSizeReal (c : ℝ) (n : ℕ) : ℕ := by
  classical
  exact (((Finset.Icc 1 ⌊c * n⌋₊).powerset).filter (fun A => Avoids A n)).sup Finset.card

/-- A finite table indexed by the greatest common divisor with a fixed period
approximates the normalized maximum on every sufficiently large input. -/
theorem gcd_table_approximation (c ε : ℚ) (hc : 0 < c) (hε : 0 < ε) :
    ∃ Q N : ℕ, 0 < Q ∧ 0 < N ∧ ∃ table : ℕ → ℚ, ∀ n ≥ N,
      |(maximumSize c n : ℚ) / n - table (n.gcd Q)| ≤ ε := by
  sorry

/-- Every positive real parameter and tolerance also admit a rational table. -/
theorem real_gcd_table_approximation (c ε : ℝ) (hc : 0 < c) (hε : 0 < ε) :
    ∃ Q N : ℕ, 0 < Q ∧ 0 < N ∧ ∃ table : ℕ → ℚ, ∀ n ≥ N,
      |(maximumSizeReal c n : ℝ) / n - table (n.gcd Q)| ≤ ε := by
  sorry

/-- The normalized maximum has exactly one limiting profile. The difference
between `f_c(n) / n` and the profile at `n` tends to zero, and to within any
accuracy the profile depends on `n` only through its greatest common divisor
with one fixed period. -/
theorem limiting_profile (c : ℝ) (hc : 0 < c) :
    ∃! profile : ℕ → ℝ,
      (∀ ε : ℝ, 0 < ε → ∃ Q : ℕ, 0 < Q ∧ ∃ table : ℕ → ℚ, ∀ n : ℕ,
        |profile n - table (n.gcd Q)| ≤ ε) ∧
      ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N, |(maximumSizeReal c n : ℝ) / n - profile n| ≤ ε := by
  sorry

/-- A nonnegative rational is encoded by its numerator and its denominator minus one. -/
abbrev NonnegRatCode := ℕ × ℕ

/-- Decode a nonnegative rational. -/
def NonnegRatCode.decode (q : NonnegRatCode) : ℚ :=
  (q.1 : ℚ) / ((q.2 : ℚ) + 1)

/-- Codes for a rational parameter and tolerance. -/
abbrev ComputedTableInput := NonnegRatCode × NonnegRatCode

/-- The period, cutoff, and list of entries in a computed table. -/
abbrev ComputedTableOutput := ℕ × ℕ × List NonnegRatCode

/-- Read a table entry at a gcd index. -/
def computedTableAt (table : List NonnegRatCode) (g : ℕ) : ℚ :=
  (table[g]?.getD (0, 0)).decode

/-- One computable function returns a period, a cutoff and a finite gcd table
for every positive rational parameter and tolerance. -/
theorem computed_gcd_table_approximation :
    ∃ run : ComputedTableInput → ComputedTableOutput, Computable run ∧
      ∀ x : ComputedTableInput, 0 < x.1.decode → 0 < x.2.decode →
        let (Q, N, table) := run x
        0 < Q ∧ 0 < N ∧ table.length = Q + 1 ∧
          ∀ n : ℕ, N ≤ n →
            |(maximumSize x.1.decode n : ℚ) / n - computedTableAt table (n.gcd Q)| ≤
              x.2.decode := by
  sorry

/-- A rational approximation to a positive real parameter within one third of
the tolerance suffices to compute a gcd table and its cutoff. -/
theorem computed_real_gcd_table_approximation :
    ∃ run : ComputedTableInput → ComputedTableOutput, Computable run ∧
      ∀ (c : ℝ) (x : ComputedTableInput), 0 < c → 0 < x.1.decode → 0 < x.2.decode →
        |c - (x.1.decode : ℝ)| ≤ (x.2.decode : ℝ) / 3 →
        let (Q, N, table) := run x
        0 < Q ∧ 0 < N ∧ table.length = Q + 1 ∧
          ∀ n : ℕ, N ≤ n →
            |(maximumSizeReal c n : ℝ) / n - (computedTableAt table (n.gcd Q) : ℝ)| ≤
              (x.2.decode : ℝ) := by
  sorry

/-- Every positive natural number has a non-divisor that is at least `2`. At `n = 0` the
statement holds with `d = 2`. -/
theorem exists_nondivisor (n : ℕ) : ∃ d : ℕ, 2 ≤ d ∧ (n = 0 ∨ ¬ d ∣ n) :=
  (Nat.eq_zero_or_pos n).elim (fun h => ⟨2, Nat.le_refl 2, Or.inl h⟩) fun h =>
    ⟨n + 1, Nat.succ_le_succ h, Or.inr (Nat.not_dvd_of_pos_of_lt h (Nat.lt_succ_self n))⟩

/-- The least positive non-divisor of a positive `n`, with value `2` at `n = 0`. -/
noncomputable def leastNondivisor (n : ℕ) : ℕ :=
  Nat.find (exists_nondivisor n)

attribute [local instance high] DistribLattice.toLattice in
/-- Maximum cardinality for positive integers strictly below `n / k` when `k > 0`. -/
noncomputable def strictMaximumSize (k n : ℕ) : ℕ := by
  classical
  exact (((Finset.Icc 1 ((n - 1) / k)).powerset).filter (fun A => Avoids A n)).sup Finset.card

/-- The leading coefficient at the reciprocal `1 / k`. -/
noncomputable def reciprocalCoefficient (k n : ℕ) : ℚ :=
  1 / ((k : ℚ) * (min (leastNondivisor n) (k + 1) : ℕ))

/-- The leading term at `c = 1 / k` for the inclusive cutoff. -/
theorem reciprocal_leading_term (k : ℕ) (ε : ℚ) (hk : 0 < k) (hε : 0 < ε) :
    ∃ N : ℕ, 0 < N ∧ ∀ n ≥ N,
      |(maximumSize (1 / (k : ℚ)) n : ℚ) / n - reciprocalCoefficient k n| ≤ ε := by
  sorry

/-- The leading term at `c = 1 / k` for the book's strict cutoff. -/
theorem strict_reciprocal_leading_term (k : ℕ) (ε : ℚ) (hk : 0 < k) (hε : 0 < ε) :
    ∃ N : ℕ, 0 < N ∧ ∀ n ≥ N,
      |(strictMaximumSize k n : ℚ) / n - reciprocalCoefficient k n| ≤ ε := by
  sorry

/-- The density of the band construction of order `k` at cutoff `s`. -/
noncomputable def bandDensity (k : ℕ) (s : ℝ) : ℝ :=
  ∑ j ∈ Finset.Icc 1 k, max 0 (min s ((j : ℝ) / k) - (j : ℝ) / (k + 1))

/-- The density of the prime ramp of order `p` at cutoff `s`. -/
noncomputable def rampDensity (p : ℕ) (s : ℝ) : ℝ :=
  (∑ j ∈ Finset.range p, max 0 (s - (j : ℝ) / (p - 1))) / p

/-- Densities of bands, prime ramps and proper prime powers that miss the target. -/
def constructionDensities (s : ℝ) (n : ℕ) : Set ℝ :=
  {x | ∃ k : ℕ, 0 < k ∧ x = bandDensity k s} ∪
    {x | ∃ p : ℕ, p.Prime ∧ ¬ p ∣ n ∧ x = rampDensity p s} ∪
    {x | ∃ p e : ℕ, p.Prime ∧ 2 ≤ e ∧ ¬ p ^ e ∣ n ∧ x = s / (p : ℝ) ^ e}

/-- The largest construction density at a reduced cutoff. -/
noncomputable def constructionCoefficient (s : ℝ) (n : ℕ) : ℝ :=
  sSup (constructionDensities s n)

/-- The leading coefficient, using the reduced cutoff above one half. -/
noncomputable def leadingCoefficient (c : ℝ) (n : ℕ) : ℝ :=
  if c ≤ 1 / 2 then constructionCoefficient c n
  else if c < 1 then c - 1 / 2 + constructionCoefficient (1 - c) n
  else c - 1 / 2

/-- The explicit leading term for every real cutoff with the inclusive endpoint. -/
def LeadingTerm : Prop :=
  ∀ c ε : ℝ, 0 < c → 0 < ε → ∃ N : ℕ, 0 < N ∧ ∀ n ≥ N,
    |(maximumSizeReal c n : ℝ) / n - leadingCoefficient c n| ≤ ε

/-- The explicit leading coefficient applies to every positive real cutoff. -/
theorem leading_term : LeadingTerm := by
  sorry

/-- The normalized maximum has no limit at any cutoff strictly between zero and one. -/
theorem maximumSizeReal_no_limit {c : ℝ} (hc : 0 < c) (hu : c < 1) :
    ¬∃ L : ℝ, Filter.Tendsto (fun n : ℕ => (maximumSizeReal c n : ℝ) / n)
      Filter.atTop (nhds L) := by
  sorry

/-- The exact upper-range formula holds for every real `c ≥ 1`. -/
theorem maximumSizeReal_eq_of_one_le {c : ℝ} (hc : 1 ≤ c) {n : ℕ} (hn : 0 < n) :
    maximumSizeReal c n = ⌊c * n⌋₊ - (n + 1) / 2 := by
  sorry

/-! ## The integer counts and their parameters -/

namespace Reciprocal

open Finset

inductive OuterRow where
  | active
  | plateau
  | power (q : ℕ)
  | prime (p : ℕ)
  deriving DecidableEq

/-- The integer just below the upper interval in Davis's Theorem 1. -/
def intervalFloor (k n : ℕ) : ℕ :=
  (n - k * (k + 1) / 2) / (k + 1)

/-- The reciprocal count, with E the strict or inclusive endpoint. When k is
below the least nondivisor, k divides n and the endpoint terms cancel. -/
noncomputable def davisValue (k n E : ℕ) : ℕ :=
  if k = 1 then n / 2
  else if leastNondivisor n ≤ k then E / leastNondivisor n + leastNondivisor n - 2
  else n / k - intervalFloor k n + k - 2

/-- The additional term allowed by a small remainder at odd order. -/
def complementBonus (k n : ℕ) : ℕ :=
  if Odd (k + 1) ∧ (n % (k + 1) = 1 ∨ n % (k + 1) = 2) then 1 else 0

/-- The reflected prefix matters only when an integer through k fails
to divide the target. -/
noncomputable def complementValue (k n M : ℕ) : ℕ :=
  let q := leastNondivisor n
  let N := n - M - 1
  if q ≤ k then n / 2 - N + N / q
  else n / 2 - n / k + 1 + n / k / (k + 1) + complementBonus k n

/-- The modulus of the targets outside the strict outer ranges. -/
noncomputable def outerModulus (c : ℝ) : ℕ :=
  (Finset.Icc 1 ⌈1 / min c (1 - c)⌉₊).lcm id

/-- In an open band the exceptional progression consists of multiples
of the least common multiple through the next integer above 1/s. -/
def SmallTargets (s : ℝ) (n : ℕ) : Prop :=
  s = 1 / (⌈1 / s⌉₊ : ℝ) ∨ ¬ outerModulus s ∣ n

/-- The largest L whose triangular number is at most z. -/
def triangularInverse (z : ℕ) : ℕ :=
  (Nat.sqrt (8 * z + 1) - 1) / 2

/-- The prefix interval and its initial segment. -/
def outerActiveLow (k N n : ℕ) : ℕ :=
  N - n / (k + 1) + (k + 1) / 2 + triangularInverse (n - k * N + (k - 1) * k / 2 - 1)

def outerPrimeCount (p N n : ℕ) : ℕ :=
  N / p + ((N + n) / p - n / (p - 1))

def outerPrimeAdjust (p n : ℕ) : ℕ :=
  (2 * n / (p - 1)) % 2

def outerPrimeLow (p N n : ℕ) : ℕ :=
  outerPrimeCount p N n + p / 2 - outerPrimeAdjust p n

def outerPrimeHigh (p N n : ℕ) : ℕ :=
  n / 2 - N + outerPrimeCount p N n + 1 - outerPrimeAdjust p n

/-- An upper bound on the prime indices tested in a band. -/
def outerPrimeLimit (k : ℕ) : ℕ :=
  if k ≤ 9 then 2 * k + 1 else 2 * k - 3

def outerRowList (k : ℕ) : Finset OuterRow :=
  {.active, .plateau} ∪ (Icc (k + 2) (k + 3)).image OuterRow.power ∪
    (Icc (k + 2) (outerPrimeLimit k)).image OuterRow.prime

/-- The number of multiples and strict label-one sites. -/
def sevenCount (N n : ℕ) : ℕ :=
  N / 7 + ((N + n) / 7 - n / 6)

/-- The two progressions modulo eleven. -/
def fifthEleven (N n : ℕ) : ℕ :=
  N / 11 + ((N + n) / 11 - n / 10)

/-- The three progressions modulo thirteen. -/
def fifthThirteen (N n : ℕ) : ℕ :=
  N / 13 + (N - n / 12) / 13 + (N - 2 * (n / 12)) / 13

/-- The maximum of the available prefix counts. -/
def fifthLow (N n : ℕ) : ℕ :=
  max (max (N - n / 6 + 3 + triangularInverse (n - 5 * N + 9)) (n / 42 + 7))
    (max (if 8 ∣ n then 0 else N / 8 + 6)
      (max (if 11 ∣ n then 0 else fifthEleven N n + 5)
        (if 13 ∣ n then 0 else fifthThirteen N n + 4)))

/-- The reflected count uses the integer prefix through N. -/
def fifthHigh (N n : ℕ) : ℕ :=
  max (max (n / 2 - n / 6 + 1) (n / 2 - N + n / 42 + 1))
    (max (if 8 ∣ n then 0 else n / 2 - N + N / 8)
      (max (if 11 ∣ n then 0 else n / 2 - N + fifthEleven N n + 1)
        (if 13 ∣ n then 0 else n / 2 - N + fifthThirteen N n + 1)))

/-- The strict progressions of labels zero through l for p - 1 dividing n. -/
def finalRampCount (p l M n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (l + 1), (M - i * (n / (p - 1))) / p

noncomputable def fourthTableLow (p : ℕ) (s l b : ℝ) (N n : ℕ) : ℕ :=
  if b ≤ s then N - n / 5 + 2 + triangularInverse (n - 4 * N + 5)
  else if s ≤ l then n / 30 + 6 else finalRampCount p 2 N n + 4

noncomputable def fourthTableHigh (p : ℕ) (s l b : ℝ) (N n : ℕ) : ℕ :=
  if s ≤ l then n / 2 - N + n / 30 + 1
  else if b ≤ s then n / 2 - n / 5 + 1 else n / 2 - N + finalRampCount p 2 N n + 1

/-- Count the strict model through the integer endpoint N. -/
def rampFiveCount (N n : ℕ) : ℕ :=
  N / 5 + ((N + n) / 5 - n / 4)

/-- Count the model together with the boundary site when it exists. -/
def rampFiveMoreCount (N n : ℕ) : ℕ :=
  rampFiveCount N n + if 4 ∣ n then 1 else 0

/-- The counts at three tenths and seven tenths. -/
def tenthsValues (n : ℕ) : ℕ × ℕ :=
  let M := 3 * n / 10
  let N := n - 7 * n / 10 - 1
  if 420 ∣ n then ((3 * n + 280) / 55, (14 * n + 85) / 55)
  else if 60 ∣ n then
    let R := fun x => x / 7 + ((x + n) / 7 - n / 6)
    (R M + 3, n / 2 - N + R N + 1)
  else if 12 ∣ n then
    (rampFiveCount M n + 2, n / 2 - N + rampFiveCount N n + 1)
  else
    let q := if 2 ∣ n then (if 3 ∣ n then 4 else 3) else 2
    (M / q + q - 2, n / 2 - N + N / q)

/-- The three strict progressions through the lower cutoff. -/
def sevenMoreCount (N n : ℕ) : ℕ :=
  N / 7 + (N - n / 6) / 7 + (N - n / 3) / 7

/-- Linear coefficient of the interval ending at the lower cutoff. -/
noncomputable def intervalSlope (c : ℝ) : ℝ :=
  c - 1 / ((⌊1 / c⌋₊ : ℝ) + 1)

end Reciprocal

/-! ## Exact counts

For `0 < c < 1`, the tables give a pair of counts at `s = min c (1 - c)`.
The first uses `M = ⌊s * n⌋₊`. The second uses the endpoint `⌊(1 - s) * n⌋₊`,
so its reflected prefix ends at `N = n - ⌊(1 - s) * n⌋₊ - 1`. In particular,
when `s * n` is a positive integer, `N` is one less than `M`. All
divisions and subtractions in the integer counts are in `ℕ`. The definition `directValue`
selects the applicable column and uses pairing at and above one.
-/

namespace Counts

open Reciprocal

abbrev Row := Reciprocal.OuterRow

-- Give the proof used in the real numeral 2 the same name in both modules.
local instance twoAtLeastTwo : Nat.AtLeastTwo 2 := Nat.instAtLeastTwoHAddOfNat 1

/-- The common base at the join of the two affine pieces of a reciprocal band. -/
noncomputable def bandBaseline (k : ℕ) : ℝ := 1 / (((k : ℝ) + 1) * ((k : ℝ) + 2))

/-- The join of the constant and slope-one pieces of a reciprocal band. -/
noncomputable def bandJoin (k : ℕ) : ℝ := ((k : ℝ) + 3) * bandBaseline k

/-- Use the reflected prefix above half and the original prefix otherwise. -/
noncomputable def outerValue (c : ℝ) (n : ℕ) : ℕ :=
  let M := ⌊c * n⌋₊
  let N := n - M - 1
  let q := leastNondivisor n
  if c ≤ 1 / 2 then M / q + q - 2
  else n / 2 - N + N / q

noncomputable def smallCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let k := ⌈1 / s⌉₊
  if s = 1 / (k : ℝ) then
    (davisValue k n (n / k), complementValue k n ⌊(1 - s) * n⌋₊)
  else (outerValue s n, outerValue (1 - s) n)

/-! ## Outer bands below one sixth and their reflections -/

open Finset
open scoped Classical

def Row.Valid (k : ℕ) (s : ℝ) (n : ℕ) : Row → Prop
  | .active => bandJoin k ≤ s
  | .plateau => s ≤ bandJoin k ∧ k + 2 ∣ n
  | .power q => k + 2 ≤ q ∧ q ≤ k + 3 ∧ ¬ q.Prime ∧ leastNondivisor n = q
  | .prime p => p.Prime ∧ k + 2 ≤ p ∧ p ≤ outerPrimeLimit k ∧ ¬ p ∣ n

def Row.low (k N n : ℕ) : Row → ℕ
  | .active => outerActiveLow k N n
  | .plateau => n / (k + 1) - n / (k + 2) + (k + 2) / 2 + (k + 1 - 2)
  | .power q => N / q + q - 2
  | .prime p => outerPrimeLow p N n

def Row.high (k N n : ℕ) : Row → ℕ
  | .active => n / 2 - n / (k + 1) + 1
  | .plateau => n / 2 - N + (n / (k + 1) - n / (k + 2)) + 1
  | .power q => n / 2 - N + N / q
  | .prime p => outerPrimeHigh p N n

noncomputable def outerRows (k : ℕ) (s : ℝ) (n : ℕ) : Finset Row :=
  (outerRowList k).filter (Row.Valid k s n)

noncomputable def outerBandLow (k : ℕ) (s : ℝ) (N n : ℕ) : ℕ :=
  (outerRows k s n).sup (Row.low k N n)

noncomputable def outerBandHigh (k : ℕ) (s : ℝ) (N n : ℕ) : ℕ :=
  (outerRows k s n).sup (Row.high k N n)

/-- At a reciprocal or off the exceptional progression use the
small-cutoff counts. For all other targets take the best valid row. -/
noncomputable def outerDirectCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  if SmallTargets s n then smallCounts s n
  else (outerBandLow ⌊1 / s⌋₊ s ⌊s * n⌋₊ n,
    outerBandHigh ⌊1 / s⌋₊ s (n - ⌊(1 - s) * n⌋₊ - 1) n)

/-! ## Counts between one sixth and one quarter -/

/-- The order-seven progression starts as soon as the prefix exceeds one sixth. -/
noncomputable def fifthCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let M := ⌊s * n⌋₊
  let N := n - ⌊(1 - s) * n⌋₊ - 1
  if 420 ∣ n then (fifthLow M n, fifthHigh N n)
  else if 60 ∣ n then (sevenCount M n + 3, n / 2 - N + sevenCount N n + 1)
  else (outerValue s n, outerValue (1 - s) n)

/-- The exceptional progression for the order-seven count splits
according to divisibility by eleven and thirteen. -/
noncomputable def fourthCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let M := ⌊s * n⌋₊
  let N := n - ⌊(1 - s) * n⌋₊ - 1
  if 420 ∣ n then
    let both (p : ℕ) (l b : ℝ) := (fourthTableLow p s l b M n, fourthTableHigh p s l b N n)
    if 11 ∣ n then
      if 13 ∣ n then both 9 (7 / 30) (7 / 30) else both 13 (41 / 180) (47 / 200)
    else both 11 (2 / 9) (19 / 80)
  else if 60 ∣ n then
    if s < 37 / 150 then (sevenCount M n + 3, n / 2 - N + sevenCount N n + 1)
    else (M - n / 5 + 2 + triangularInverse (n - 4 * M + 5), 3 * n / 10 + 1)
  else (outerValue s n, outerValue (1 - s) n)

/-! ## Order five and the counts around one third -/

/-- The four cases for targets not divisible by six. -/
noncomputable def residueValue (c : ℝ) (n : ℕ) : ℕ :=
  let M := ⌊c * n⌋₊
  let N := n - M - 1
  if ¬ 2 ∣ n then M / 2
  else if c < 1 / 2 then M / 3 + 1
  else if c = 1 / 2 then (n / 2 + 2) / 3 + 1
  else n / 2 - N + N / 3

/-- The two columns of the order-five table, with the residue formulas
on targets outside the multiples of six. -/
noncomputable def orderFiveCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let M := ⌊s * n⌋₊
  let N := n - ⌊(1 - s) * n⌋₊ - 1
  if ¬ 6 ∣ n then (residueValue s n, residueValue (1 - s) n)
  else if s < 1 / 4 ∨ (¬ 4 ∣ n ∧ s < 1 / 3) then
    let q := if 4 ∣ n then 5 else 4
    (M / q + q - 2, n / 2 - N + N / q)
  else if s = 1 / 4 then
    (n / 4 - n / 5 + 4, n / 4 + 1 + n / 20 + if n % 5 = 1 ∨ n % 5 = 2 then 1 else 0)
  else if s = 1 / 3 then
    (n / 3 - n / 4 + 2 + if 4 ∣ n then 1 else 0, n / 4 + 1)
  else if s < 17 / 36 then
    (rampFiveMoreCount M n + 1, n / 2 - N + rampFiveMoreCount N n)
  else (M - n / 3 + 1 + triangularInverse (n - 2 * M), n / 6 + 1)

/-- Select the column for the original cutoff, with the pairing count
when the interval contains the target. -/
noncomputable def directOffThirty (c : ℝ) (n : ℕ) : ℕ :=
  if 1 ≤ c then ⌊c * n⌋₊ - (n + 1) / 2
  else if c ≤ 1 / 2 then (orderFiveCounts c n).1
  else (orderFiveCounts (1 - c) n).2

/-- Use the reflected integer prefix at the higher cutoff. -/
noncomputable def thirdOuterValue (c : ℝ) (n : ℕ) : ℕ :=
  let M := ⌊c * n⌋₊
  let N := n - M - 1
  if 12 ∣ n then
    if c < 1 / 2 then rampFiveCount M n + 2
    else n / 2 - N + rampFiveCount N n + 1
  else outerValue c n

/-- The lower value, including the reciprocal endpoint. -/
noncomputable def thirdValue (c : ℝ) (n : ℕ) : ℕ :=
  let M := ⌊c * n⌋₊
  if c = 1 / 3 then davisValue 3 n (n / 3)
  else if 60 ∣ n then M - n / 4 + 2 + triangularInverse (n - 3 * M + 2)
  else thirdOuterValue c n

/-- The reflected value, including the complementary endpoint. -/
noncomputable def twoThirdsValue (c : ℝ) (n : ℕ) : ℕ :=
  if c = 2 / 3 then
    if 6 ∣ n then n / 4 + 1 else residueValue c n
  else if 60 ∣ n then n / 4 + 1
  else thirdOuterValue c n

/-- The third and its reflection have separate endpoint formulas.
Above the third, the plateau applies on multiples of sixty and
the order-four count applies on the other multiples of thirty. -/
noncomputable def thirdCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let M := ⌊s * n⌋₊
  let N := n - ⌊(1 - s) * n⌋₊ - 1
  if s ≤ 1 / 3 then (thirdValue s n, twoThirdsValue (1 - s) n)
  else if 60 ∣ n then (n / 12 + 3, n / 2 - N + n / 12 + 2)
  else if 30 ∣ n then (M / 4 + 2, n / 2 - N + N / 4)
  else orderFiveCounts s n

noncomputable def thirdTable (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  if 19 / 60 ≤ s then thirdCounts s n
  else if s = 3 / 10 then tenthsValues n
  else if 60 ∣ n then
    let N := n - ⌊(1 - s) * n⌋₊ - 1
    (sevenCount ⌊s * n⌋₊ n + 3, n / 2 - N + sevenCount N n + 1)
  else (thirdOuterValue s n, thirdOuterValue (1 - s) n)

/-- At 13/36 the interval wins on every multiple of sixty.
Above it the target residue decides between the two shapes. -/
noncomputable def thirdBridge (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let M := ⌊s * n⌋₊
  let N := n - ⌊(1 - s) * n⌋₊ - 1
  if s < 13 / 36 then
    if 420 ∣ n ∧ s < 19 / 60 ∧ s ≠ 3 / 10 then
      (M - n / 4 + 2 + triangularInverse (n - 3 * M + 2), n / 4 + 1)
    else thirdTable s n
  else if 60 ∣ n ∧ ¬ 7 ∣ n ∧ 13 / 36 < s then
    (sevenMoreCount M n + 2, n / 2 - N + sevenMoreCount N n + 1)
  else thirdCounts s n

/-- At the join with order thirteen the reflected count has two exceptional residues. -/
noncomputable def thirdSideCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let M := ⌊s * n⌋₊
  let H := ⌊(1 - s) * n⌋₊
  if 420 ∣ n ∧ ¬ 11 ∣ n ∧ s < 43 / 140 ∧ s ≠ 3 / 10 then
    if s < 3 / 10 then (finalRampCount 11 2 M n + 4, finalRampCount 11 7 H n + 4)
    else (finalRampCount 11 3 M n + 3, finalRampCount 11 6 H n + 4)
  else if 4620 ∣ n ∧ s = 11 / 36 then
    (M - n / 4 + 2 + triangularInverse (n - 3 * M + 2),
      n / 4 + 1 + if n / 4620 % 39 = 31 ∨ n / 4620 % 39 = 34 then 1 else 0)
  else thirdBridge s n

def ThirdSideCovered (s : ℝ) (n : ℕ) : Prop :=
  ¬ 420 ∣ n ∨ s = 3 / 10 ∨ (83 / 280 < s ∧ ¬ 11 ∣ n) ∨ 11 / 36 ≤ s

noncomputable def tenSideRealLow (s : ℝ) (n : ℕ) : ℕ :=
  let N := ⌊s * n⌋₊
  if 13 ∣ n then
    if s < 67 / 220 then 3 * n / 55 + 5
    else N - n / 4 + 2 + triangularInverse (n - 3 * N + 2)
  else
    if s ≤ 133 / 440 then 3 * n / 55 + 5
    else finalRampCount 13 3 N n + 4

noncomputable def tenSideRealHigh (s : ℝ) (n : ℕ) : ℕ :=
  let M := ⌊(1 - s) * n⌋₊
  let bands := n / 2 - (n - M - 1) + 3 * n / 55 + 1
  if 13 ∣ n then
    if s < 67 / 220 then bands else if s = 67 / 220 then n / 4 + 2 else n / 4 + 1
  else
    if s ≤ 133 / 440 then bands else finalRampCount 13 8 M n + 5

/-- Three rows fill the gap below one third on multiples of 420.
Divisibility by eleven determines where the two-band count ends. -/
noncomputable def thirdRangeCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  if ThirdSideCovered s n then thirdSideCounts s n
  else if s ≤ 921 / 3080 then
    (if s = 921 / 3080 then 3 * n / 56 + 7 else (3 * n + 55) / 56 + 4,
      n / 2 - (n - ⌊(1 - s) * n⌋₊ - 1) + (3 * n + 55) / 56 + 1)
  else if s < 3 / 10 then (⌊s * n⌋₊ - 27 * n / 110 + 7, 14 * n / 55 + 1)
  else (tenSideRealLow s n, tenSideRealHigh s n)

/-! ## The intervals adjacent to the one-third table -/

/-- The reflected count has an extra site at 79/280 on multiples of
eight. At two sevenths the short column uses the untruncated band. -/
noncomputable def earlyMultipleCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  if s < 79 / 280 then
    (n / 20 + 4, n / 2 - (n - ⌊(1 - s) * n⌋₊ - 1) + n / 20 + 1)
  else if s ≤ 2 / 7 then
    (⌊s * n⌋₊ - 13 * n / 56 + (if s = 2 / 7 then 4 else 8),
      (15 * n + 55) / 56 + (if s = 79 / 280 ∧ 8 ∣ n then 2 else 1))
  else thirdRangeCounts s n

noncomputable def earlyCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let N := n - ⌊(1 - s) * n⌋₊ - 1
  if ¬ 60 ∣ n then (thirdOuterValue s n, thirdOuterValue (1 - s) n)
  else if 420 ∣ n then earlyMultipleCounts s n
  else if s ≤ 31 / 120 then (n / 20 + 4, n / 2 - N + n / 20 + 1)
  else (sevenCount ⌊s * n⌋₊ n + 3, n / 2 - N + sevenCount N n + 1)

/-- On multiples of 420 there is a single switch when eleven divides
the target. Otherwise the order-eleven ramp lies between the two bands. -/
noncomputable def eighthCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let M := ⌊s * n⌋₊
  let N := n - ⌊(1 - s) * n⌋₊ - 1
  let plateau := (n / 12 + 3, n / 2 - N + n / 12 + 2)
  let rise := (M - 3 * n / 10 + 5, n / 5 + 1)
  if ¬ 420 ∣ n then thirdBridge s n
  else if 11 ∣ n then
    if s < 23 / 60 then plateau
    else if s = 23 / 60 then (n / 12 + 5, n / 5 + 3)
    else rise
  else if s ≤ 91 / 240 then plateau
  else if s < 27 / 70 then
    (finalRampCount 11 3 M n + 3, finalRampCount 11 6 ⌊(1 - s) * n⌋₊ n + 4)
  else rise

/-! ## Counts from two fifths to one half -/

/-- Both floor cutoffs, indexed by the smaller real cutoff. -/
noncomputable def centralCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let M := ⌊s * n⌋₊
  let N := n - ⌊(1 - s) * n⌋₊ - 1
  if ¬ 30 ∣ n then orderFiveCounts s n
  else if s < 11 / 24 ∧ ¬ 7 ∣ n then
    (sevenMoreCount M n + 2, n / 2 - N + sevenMoreCount N n + 1)
  else (M - n / 3 + 1 + triangularInverse (n - 2 * M), n / 6 + 1)

/-- The two columns of the table on multiples of 420. -/
noncomputable def finalSwitchCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let M := ⌊s * n⌋₊
  let H := ⌊(1 - s) * n⌋₊
  let N := n - H - 1
  let bands := (3 * n / 28 + 3, n / 2 - N + 3 * n / 28 + 2)
  let low := M - n / 3 + 1 + triangularInverse (n - 2 * M)
  if 11 ∣ n then
    if s < 37 / 84 then bands
    else if s = 37 / 84 then (low, n / 6 + 3)
    else (low, n / 6 + 1)
  else if s ≤ 61 / 140 then bands
  else (finalRampCount 11 4 M n + 3, finalRampCount 11 5 H n + 3)

/-- Both literal floors. At three sevenths the reflected count on
multiples of 420 loses one compared with the plateau to its right. -/
noncomputable def middleCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  if s < 4 / 9 ∧ 210 ∣ n then
    if 4 ∣ n then
      if s = 3 / 7 then (3 * n / 28 + 3, 5 * n / 28 + 2) else finalSwitchCounts s n
    else
      let N := n - ⌊(1 - s) * n⌋₊ - 1
      let e := if s = 3 / 7 then 1 else 0
      (⌊s * n⌋₊ / 4 + 2 + e, n / 2 - N + N / 4 + e)
  else centralCounts s n

noncomputable def fifthsBridgeCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  let M := ⌊s * n⌋₊
  let H := ⌊(1 - s) * n⌋₊
  let N := n - H - 1
  let two := (n / 10 + 2, n / 2 - N + n / 10 + 1)
  let three := (M - 9 * n / 28 + 4, 5 * n / 28 + 2)
  if 11 ∣ n then
    if s < 59 / 140 then two else three
  else if s ≤ 21 / 50 then two
  else if s < 71 / 168 then (finalRampCount 11 4 M n + 3, finalRampCount 11 5 H n + 3)
  else three

/-- Between two fifths and three sevenths use the five-row table
for the two rounded cutoffs on multiples of 420. -/
noncomputable def middleClosedCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  if s = 2 / 5 then
    if 30 ∣ n then (n / 10 + 2, n / 5 + 1)
    else (directOffThirty (2 / 5) n, directOffThirty (3 / 5) n)
  else if s < 3 / 7 ∧ 420 ∣ n then
    fifthsBridgeCounts s n
  else middleCounts s n

/-! ## Selection of the count -/

/-- The first column uses the floor at the smaller cutoff. The second
uses the floor at its reflection, even when the product is an integer. -/
noncomputable def middleDirectCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  if 2 / 5 ≤ s then middleClosedCounts s n
  else if 3 / 8 ≤ s then eighthCounts s n
  else if 8 / 27 ≤ s then thirdRangeCounts s n
  else if 1 / 4 < s then earlyCounts s n
  else if s = 1 / 4 then
    (davisValue 4 n (n / 4), complementValue 4 n ⌊(1 - 1 / 4 : ℝ) * n⌋₊)
  else if 60 ∣ n then
    let M := ⌊s * n⌋₊
    (M - n / 5 + 2 + triangularInverse (n - 4 * M + 5), 3 * n / 10 + 1)
  else (outerValue s n, outerValue (1 - s) n)

/-- At a reciprocal endpoint use the inclusive formula for the first
column and the complementary formula for the second. -/
noncomputable def sixthCounts (s : ℝ) (n : ℕ) : ℕ × ℕ :=
  if 37 / 150 ≤ s then middleDirectCounts s n
  else if 1 / 5 < s then fourthCounts s n
  else if s = 1 / 5 then
    (davisValue 5 n (n / 5), complementValue 5 n ⌊(1 - 1 / 5 : ℝ) * n⌋₊)
  else if 1 / 6 < s then fifthCounts s n
  else if s = 1 / 6 then
    (davisValue 6 n (n / 6), complementValue 6 n ⌊(1 - 1 / 6 : ℝ) * n⌋₊)
  else smallCounts s n

noncomputable def sixthValue (c : ℝ) (n : ℕ) : ℕ :=
  if 1 ≤ c then ⌊c * n⌋₊ - (n + 1) / 2
  else if c ≤ 1 / 2 then (sixthCounts c n).1
  else (sixthCounts (1 - c) n).2

/-- Use the outer columns on (0, 1/6) and (5/6, 1). The middle
table includes the endpoints 1/6 and 5/6. At and above one,
the count is given by pairing. -/
noncomputable def directValue (c : ℝ) (n : ℕ) : ℕ :=
  if c < 1 / 6 then (outerDirectCounts c n).1
  else if 5 / 6 < c ∧ c < 1 then (outerDirectCounts (1 - c) n).2
  else sixthValue c n

/-! ## The square-root correction -/

/-- Amount contributed by the initial segment in the interval construction. -/
noncomputable def intervalRoot (c : ℝ) (n : ℕ) : ℝ :=
  Real.sqrt (2 * ((1 - (⌊1 / c⌋₊ : ℝ) * c) * n))

/-- The interval contributes the square-root term even when its leading
coefficient only ties another construction. -/
noncomputable def squareRootCorrection (c : ℝ) (n : ℕ) : ℝ :=
  if c < 1 / 2 ∧ leadingCoefficient c n = intervalSlope c then intervalRoot c n else 0

end Counts

/-- At every fixed positive cutoff the arithmetic count is eventually exact. -/
theorem eventual_exact (c : ℝ) (hc : 0 < c) :
    ∃ N : ℕ, 0 < N ∧ ∀ n ≥ N, maximumSizeReal c n = Counts.directValue c n := by
  sorry

/-- The absolute error after the linear and square-root terms is bounded
uniformly in all sufficiently large targets at each fixed positive cutoff. -/
theorem square_root_bound (c : ℝ) (hc : 0 < c) :
    ∃ C : ℝ, ∃ N : ℕ, 0 < N ∧ ∀ n ≥ N,
      |(maximumSizeReal c n : ℝ) -
        (leadingCoefficient c n * n + Counts.squareRootCorrection c n)| ≤ C := by
  sorry

/-- The exact counts at the strict and inclusive reciprocal endpoints
hold above a common threshold for each fixed positive denominator. -/
theorem reciprocal_exact (k : ℕ) (hk : 0 < k) :
    ∃ N : ℕ, 0 < N ∧ ∀ n ≥ N,
      strictMaximumSize k n = Reciprocal.davisValue k n ((n - 1) / k) ∧
      maximumSize (1 / (k : ℚ)) n = Reciprocal.davisValue k n (n / k) := by
  sorry

namespace Exact

/-- Extend the reachable sums by one new summand and discard sums above the target. -/
def extend (n x : ℕ) (S : Finset ℕ) : Finset ℕ :=
  S ∪ ((S.image (x + ·)).filter (· ≤ n))

/-- Search the remaining interval from its largest element down. -/
def search (n : ℕ) : ℕ → ℕ → Finset ℕ → ℕ
  | 0, count, S => if n ∈ S then 0 else count
  | m + 1, count, S =>
    if n ∈ S then 0 else
      max (search n m count S) (search n m (count + 1) (extend n (m + 1) S))

/-- Start with the empty set. -/
def finiteMaximum (m n : ℕ) : ℕ :=
  search n m 0 {0}

end Exact

/-- The finite search evaluates the maximum on every target, including
those below the threshold for the arithmetic formula. -/
theorem all_targets (c : ℝ) (_hc : 0 < c) :
    maximumSizeReal c = fun n : ℕ => Exact.finiteMaximum ⌊c * n⌋₊ n := by
  sorry

end Erdos361
