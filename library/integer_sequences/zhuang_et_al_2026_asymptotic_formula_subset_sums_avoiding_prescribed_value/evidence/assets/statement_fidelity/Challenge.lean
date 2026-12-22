module
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.MeasureTheory.Measure.Typeclasses.Finite
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Topology.Algebra.InfiniteSum.Basic
public import Mathlib.Analysis.SpecificLimits.Basic
public import Mathlib.Data.Nat.Prime.Basic

/-! Erdős problem 361. For every fixed c > 0, the maximum size of a subset of
{1,...,⌊cn⌋} with no subset summing to n, divided by n, differs from the
explicit main term below by a quantity tending to zero. The main term
depends on the divisibility of n. -/

@[expose] public section
noncomputable section
open MeasureTheory
namespace Erdos361.W0Contract

/-- Lebesgue measure of the part of A between zero and d, as a real number. -/
def intervalMass (A : Set ℝ) (d : ℝ) : ℝ :=
  (volume (A ∩ Set.Icc 0 d)).toReal

/-- Union for positive integers a of the open intervals (a/(k+2), a/(k+1)). -/
def gamma (k : ℕ) : Set ℝ :=
  ⋃ j : ℕ, Set.Ioo (((j : ℝ) + 1) / ((k : ℝ) + 2))
    (((j : ℝ) + 1) / ((k : ℝ) + 1))

/-- Supremum of the truncated interval masses over nonnegative integer indices. -/
def envelope (d : ℝ) : ℝ :=
  sSup (Set.range (fun k : ℕ => intervalMass (gamma k) d))

end Erdos361.W0Contract
open Filter Set
open scoped BigOperators Topology
namespace Erdos361.Final
open Erdos361.W0Contract

/-- No subset of A has sum n. Each member of A can be used at most once. -/
def AvoidsSubsetSum (n : ℕ) (A : Finset ℕ) : Prop :=
  ∀ B ∈ A.powerset, n ≠ ∑ a ∈ B, a

instance (n : ℕ) (A : Finset ℕ) : Decidable (AvoidsSubsetSum n A) := by
  unfold AvoidsSubsetSum
  infer_instance

/-- Maximum cardinality of an avoiding subset of the integers from 1 to N. -/
def maxSubsetSumAvoidingCard (N n : ℕ) : ℕ :=
  ((Finset.Icc 1 N).powerset.filter (AvoidsSubsetSum n)).sup Finset.card

/-- The extremal cardinality with upper endpoint the floor of c times n. -/
def subsetSumAvoidanceNumber (c : ℝ) (n : ℕ) : ℕ :=
  maxSubsetSumAvoidingCard ⌊c * n⌋₊ n

/-- The extremal cardinality divided by n. Only the limit at infinity is relevant. -/
def fNorm (c : ℝ) (n : ℕ) : ℝ := (subsetSumAvoidanceNumber c n : ℝ) / n

theorem exists_nondivisor {n : ℕ} (hn : 0 < n) : ∃ q : ℕ, 0 < q ∧ ¬q ∣ n :=
  ⟨n + 1, by omega, Nat.not_dvd_of_pos_of_lt hn (by omega)⟩

/-- Least positive nondivisor; value 0 at n=0 is immaterial for n→∞. -/
def snd (n : ℕ) : ℕ :=
  if hn : 0 < n then Nat.find (exists_nondivisor hn) else 0

/-- Sum of the p−1 positive parts of d−j/(p−1), j from 0 through p−2, with normalization by p. -/
def stair (p : ℕ) (d : ℝ) : ℝ :=
  (∑ j ∈ Finset.range (p - 1), max 0 (d - (j : ℝ) / (p - 1 : ℕ))) / p

/-- Zero and all staircase values at primes that do not divide n. -/
def primeValues (n : ℕ) (d : ℝ) : Set ℝ :=
  {0} ∪ {x | ∃ p : ℕ, p.Prime ∧ ¬p ∣ n ∧ x = stair p d}

/-- Least upper bound of the candidate values from missing prime divisors, including zero. -/
def primeEnvelope (n : ℕ) (d : ℝ) : ℝ := sSup (primeValues n d)

/-- Largest of the least-nondivisor contribution, missing-prime envelope and interval envelope. -/
def mPrime (n : ℕ) (d : ℝ) : ℝ :=
  max (d / (snd n : ℝ)) (max (primeEnvelope n d) (envelope d))

-- Keep the numeral evidence local to the main term, as in the separate
-- statement module of the formalization.
theorem finalMainTerm._proof_1 : Nat.AtLeastTwo (1 + 1) :=
  @Nat.instAtLeastTwoHAddOfNat 1 (@Nat.instNeZeroSucc 0)
attribute [local instance] finalMainTerm._proof_1

/-- Main term for c up to one half, reflected correction up to one, and linear term above one. -/
def finalMainTerm (c : ℝ) (n : ℕ) : ℝ :=
  if c ≤ 1 / 2 then mPrime n c
  else if c < 1 then c - 1 / 2 + mPrime n (1 - c)
  else c - 1 / 2

/-- The difference of the two sequences tends to zero as n tends to infinity. -/
def ErrorTendsToZero (f g : ℕ → ℝ) : Prop :=
  Tendsto (fun n => f n - g n) atTop (𝓝 0)

/-- Asymptotic formula for every fixed positive real c. -/
def Erdos361Asymptotic : Prop :=
  ∀ c : ℝ, 0 < c → ErrorTendsToZero (fNorm c) (finalMainTerm c)

theorem erdos361_unconditional : Erdos361Asymptotic := by
  sorry

end Erdos361.Final
end
end
