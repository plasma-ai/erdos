module

public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Data.Nat.PrimeFin
public import Mathlib.Data.Nat.Totient
public import Mathlib.NumberTheory.ArithmeticFunction.Misc
public import Mathlib.Order.Interval.Finset.Nat

/-!
# Erdős Problem 122: a density criterion for growing interval widths

For a function `f` on the positive integers, a start `x` and a width `h`, let
`hits f x h` be the number of positive integers `n` with `x < n + f n < x + h`.
Bloom's catalog, following Erdős, asks for which number theoretic functions `f`
every width `F` with `F(n)/f(n) → 0` for almost all `n` has infinitely many `x`
at which `hits f x (F x) / F x` tends to infinity. As a comment of July 24, 2026
in the problem's discussion thread observes, the catalog's statement, read
literally with integer starts `x`, fails for every positive-integer-valued `f`:
the width `F(x) = 1/x` qualifies, and the interval `(x, x + 1/x)` contains no
integer. Bloom notes in the discussion thread that Erdős's *Problems in number
theory* (1997) has the width tend to infinity, there faster than the normal
order of `f`, a direction the catalog's corrected ratio reverses.

[Plasma AI's wiki](https://erdosproblems.ai/wiki/problems/arithmetic_functions/E0122)
states the modified problem, which adds `F(x) → ∞`, and the theorems concern
it. An admissible width (`Admissible`) is positive at positive starts, tends to
infinity, and for every positive integer `m` eventually satisfies
`m * F(u) ≤ f(u)` at integer starts outside one set of natural density zero.
The inequalities express `F(u)/f(u) → 0` on that tail, where `f` is positive.
`f` clusters (`Clustering`) if every admissible width has unbounded normalized
counts `hits f x (F x) / F x` on every tail of real starts.

**Claim.** A nonnegative real-valued `f` clusters exactly when, for each integer
count bound `C ≥ 2`, there are positive integers `L` and `m` such that the set
of integer starts `u` at which every integer width `w` with `L ≤ w ≤ f u / m`
gives more than `C w` hits has positive upper natural density (`Criterion`).
There are positive integer-valued clustering functions that diverge arbitrarily
slowly. Every nondecreasing, diverging positive integer-valued function fails to
cluster. The distinct prime factor count ω and the prime factor count with
multiplicity Ω, Euler's totient φ, the sum of divisors σ₁, and the number of
divisors τ all fail to cluster.

Erdős reported joint work with Pomerance and Sárközy on unbounded exact fibers
for τ and ω and on the existence of intervals with growing normalized counts
and widths above the stated normal-order scale. He expected failure for Euler's
totient and the divisor sum. A single admissible width with bounded normalized
counts is compatible with the existence of the reported intervals. To our
knowledge, the criterion is new. Thomas F. Bloom catalogs the question as
[Erdős Problem 122](https://www.erdosproblems.com/122). As of November 25,
2026, `formal-conjectures` has no statement on its main branch, and its open
pull request 6654 states the problem for natural-valued `f` at integer starts,
also requiring `F(x) → ∞`, without a proof. The definitions here were written
independently.

Starts `x` and widths are real, and `f` is real-valued. Indices start at one,
so `f 0` has no effect, and each index counts once, even when several indices
have the same shifted value. `hits` searches only the indices up to
`⌈x + h⌉₊`, which contain every hit when `f` is nonnegative. "Almost all"
means outside a single set of natural density zero that serves every accuracy
`m`, and density zero is measured by counts in the initial segments `[0, n)`.
The ratio condition applies only at integer starts outside that set, so an
admissible width may be arbitrarily large on it. Unbounded normalized counts on
every tail of real starts are equivalent to a sequence of starts tending to
infinity along which the normalized counts tend to infinity. Restricting starts
and widths to integers gives the same property (`badWidth_of_not_clustering`,
`not_clustering_of_badWidth`).

The eight theorems below have deliberate proof holes. `Solution.lean` supplies
their proofs, and Comparator checks them against these statements.
-/

@[expose] public section

namespace Erdos122

/-- Natural density zero, measured on the initial segments `[0, n)`. -/
def DensityZero (S : Set ℕ) : Prop := by
  classical
  exact ∀ k : ℕ, ∃ N : ℕ, ∀ n ≥ N,
    k * ((Finset.range n).filter (fun u => u ∈ S)).card ≤ n

/-- Number of positive indices with shifted value in the open interval `(x, x+h)`.
For nonnegative `f`, every hit has index below the right endpoint. -/
noncomputable def hits (f : ℕ → ℝ) (x h : ℝ) : ℕ := by
  classical
  exact ((Finset.Icc 1 ⌈x + h⌉₊).filter
    (fun n : ℕ => x < (n : ℝ) + f n ∧ (n : ℝ) + f n < x + h)).card

/-- A positive width grows to infinity at real starts. Its ratio to `f`
tends to zero at integer starts outside one set of density zero. -/
def Admissible (f : ℕ → ℝ) (F : ℝ → ℝ) : Prop :=
  (∀ x : ℝ, 0 < x → 0 < F x) ∧
  (∀ L : ℕ, ∃ N : ℕ, ∀ x : ℝ, (N : ℝ) ≤ x → (L : ℝ) ≤ F x) ∧
  ∃ S : Set ℕ, DensityZero S ∧ ∀ m : ℕ, ∃ N : ℕ, ∀ u ≥ N, u ∉ S →
    (m : ℝ) * F u ≤ f u

/-- Every admissible width has arbitrarily large normalized counts on every tail. -/
def Clustering (f : ℕ → ℝ) : Prop :=
  ∀ F : ℝ → ℝ, Admissible f F → ∀ C N : ℕ, ∃ x : ℝ,
    (N : ℝ) ≤ x ∧ (C : ℝ) * F x < (hits f x (F x) : ℝ)

/-- Starts where every integer width between `L` and `f u / m` gives more
than `C` hits per unit of width. The criterion uses positive `m`. -/
def obstructions (f : ℕ → ℝ) (C L m : ℕ) : Set ℕ :=
  {u | ∀ w : ℕ, L ≤ w → (m : ℝ) * (w : ℝ) ≤ f u → C * w < hits f u w}

/-- For every count bound, some fixed minimum width and scale give an
obstruction set of positive upper natural density. -/
def Criterion (f : ℕ → ℝ) : Prop :=
  ∀ C : ℕ, 2 ≤ C → ∃ L m : ℕ, 1 ≤ L ∧ 1 ≤ m ∧
    ¬ DensityZero (obstructions f C L m)

/-- A nonnegative arithmetic function clusters, in the growing-width formulation of Erdős
Problem 122 stated on Plasma AI's wiki, exactly when it satisfies the density criterion. -/
theorem width_classification {f : ℕ → ℝ} (hf : ∀ n : ℕ, 0 < n → 0 ≤ f n) :
    Clustering f ↔ Criterion f := by
  sorry

/-- The distinct prime factor count ω fails to cluster under density-one width smallness. -/
theorem omega_not_clustering : ¬ Clustering (fun n : ℕ => (n.primeFactors.card : ℝ)) := by
  sorry

/-- Every nondecreasing bound tending to infinity eventually dominates some
positive integer-valued clustering function that tends to infinity. -/
theorem exists_clustering_below {B : ℕ → ℝ} (hmono : Monotone B)
    (hB : ∀ L : ℕ, ∃ N : ℕ, ∀ n ≥ N, (L : ℝ) ≤ B n) :
    ∃ f : ℕ → ℕ, (∀ n : ℕ, 0 < f n) ∧
      (∀ L : ℕ, ∃ N : ℕ, ∀ n ≥ N, L ≤ f n) ∧
      (∃ N : ℕ, ∀ n ≥ N, (f n : ℝ) ≤ B n) ∧
      Clustering (fun n : ℕ => (f n : ℝ)) := by
  sorry

/-- A nondecreasing, positive integer-valued function that tends to infinity
fails to cluster. -/
theorem monotone_not_clustering {f : ℕ → ℕ} (hmono : Monotone f)
    (hpos : ∀ n : ℕ, 0 < n → 0 < f n)
    (hf : ∀ L : ℕ, ∃ N : ℕ, ∀ n ≥ N, L ≤ f n) :
    ¬ Clustering (fun n : ℕ => (f n : ℝ)) := by
  sorry

/-- The prime factor count Ω, with multiplicity, fails to cluster under
density-one width smallness. -/
theorem big_omega_not_clustering :
    ¬ Clustering (fun n : ℕ => (ArithmeticFunction.cardFactors n : ℝ)) := by
  sorry

/-- Euler's totient fails to cluster under density-one width smallness. -/
theorem totient_not_clustering : ¬ Clustering (fun n : ℕ => (Nat.totient n : ℝ)) := by
  sorry

/-- The sum of positive divisors fails to cluster under density-one width smallness. -/
theorem sigma_not_clustering :
    ¬ Clustering (fun n : ℕ => (ArithmeticFunction.sigma 1 n : ℝ)) := by
  sorry

/-- The number of positive divisors fails to cluster under density-one width smallness. -/
theorem tau_not_clustering : ¬ Clustering (fun n : ℕ => (n.divisors.card : ℝ)) := by
  sorry

end Erdos122
