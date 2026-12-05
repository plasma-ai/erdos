module

public import Mathlib.Algebra.Field.ZMod
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Data.Finset.Prod
public import Mathlib.Data.Nat.Factorization.Basic
public import Mathlib.Data.Set.Card
public import Mathlib.GroupTheory.OrderOfElement
public import Mathlib.GroupTheory.Perm.Finite
public import Mathlib.LinearAlgebra.Dimension.Finrank
public import Mathlib.Probability.Distributions.Gaussian.Real

/-!
# Erdős Problem 1163: the law of uniform subgroup orders

Erdős and Turán asked: “Describe (by statistical means) the arithmetic structure of the
orders of subgroups of `S_n`.” Thomas F. Bloom catalogs the question as
[Erdős Problem 1163](https://www.erdosproblems.com/1163).

**Claim.** The complete asymptotic law for the order of a uniformly chosen subgroup of
the labelled `S_n` answers the question under uniform subgroup sampling. With probability
tending to one, the order is a positive power of two in even degree and three times a
positive power of two in odd degree. Its prime factors are exactly `{2}` and `{2, 3}`,
respectively.
The exponent of two in the order has a standard Gaussian limit after saddle-point
centering and scaling. The whole order distribution approaches the explicit finite
model below in total variation. For the set `D_n` of distinct attainable orders, the natural
logarithm of its cardinality is at least `(log 2)^2 / 4 · √(n / log n)` and at most
`125 * √(n / log n)` in large degree.

The question leaves the sampling rule open. Here every actual subgroup of permutations
of the labelled points has equal weight, with each conjugate counted separately.
In the distinct-order statements, each attainable integer counts once.
For `n ≥ 2` the saddle equation specifies a positive parameter, which gives a positive
scale. The values in degrees zero and one do not affect the limit.

We use the subgroup-counting asymptotic of Amir Sarid and the Gaussian limit for
the base-two logarithm of the subgroup order formalized in Erdős Problem 1162.
Erdős and Turán's count of distinct element orders already implies a stronger
lower bound for `D_n`, since element orders are orders of cyclic subgroups.

The theorems below have deliberate proof holes. `Solution.lean` supplies the proofs,
and Comparator checks that it proves these exact statements.
-/

@[expose] public section

open Filter ProbabilityTheory
open scoped BigOperators Topology

namespace Erdos1163

/-- The proportion of actual subgroups of `S_n` satisfying `P`, each subgroup counted once. -/
noncomputable def fraction (n : ℕ) (P : Subgroup (Equiv.Perm (Fin n)) → Prop) : ℝ :=
  (Nat.card {H : Subgroup (Equiv.Perm (Fin n)) // P H} : ℝ) /
    Nat.card (Subgroup (Equiv.Perm (Fin n)))

/-- The order is a power of two in even degree and three times a power of two in odd degree. -/
def goodOrder (n order : ℕ) : Prop :=
  ∃ k : ℕ, order = (if n % 2 = 0 then 1 else 3) * 2 ^ k

/-- The center of the exponent of two, with `r` the positive saddle parameter. -/
noncomputable def exponentCenter (n : ℕ) (r : ℝ) : ℝ :=
  3 * ((n / 2 : ℕ) : ℝ) / 4 + r ^ 2 / 24 - r / 8

/-- The set of group orders attained by actual subgroups of the symmetric group. -/
def attainableOrders (n : ℕ) : Set ℕ :=
  Set.range fun H : Subgroup (Equiv.Perm (Fin n)) => Nat.card H

/-- The natural logarithm of the number of distinct subgroup orders of `S_n`. -/
noncomputable def logCount (n : ℕ) : ℝ := Real.log (attainableOrders n).ncard

/-- The configuration probability of an order event. The profile coordinates
are the numbers of dihedral, Klein, two-point, and eight-point orbits, followed
by the Boolean marker for the three-point orbit. Given a profile, the binary
subspace is uniform. -/
noncomputable def orderModelProbability (n : ℕ) (orders : Set ℕ) : ℝ :=
  let R := n / 2
  let box := Finset.range (R + 1)
  let profiles := ((((box ×ˢ box) ×ˢ box) ×ˢ box) ×ˢ (Finset.univ : Finset Bool)).filter
    (fun p => (p.2 = true → n % 2 = 1) ∧
      p.1.1.2 + 2 * (p.1.1.1.1 + p.1.1.1.2) + p.2.toNat + 4 * p.1.2 = R)
  let w (d k : ℕ) : ℝ := (1 / (d : ℝ)) ^ k / k.factorial
  let weight (p : (((ℕ × ℕ) × ℕ) × ℕ) × Bool) : ℝ :=
    w 8 p.1.1.1.1 * w 24 p.1.1.1.2 * w 2 p.1.1.2 * w 384 p.1.2 * (1 / 6) ^ p.2.toNat
  letI : AddCommGroup (ZMod 2) := Ring.toAddCommGroup
  let U := Submodule (ZMod 2) (Fin R → ZMod 2)
  (∑ p ∈ profiles, weight p *
    ((Nat.card {u : U // 2 ^ (Module.finrank (ZMod 2) u + p.1.1.1.1 + p.1.2) *
      3 ^ p.2.toNat ∈ orders} : ℝ) / Nat.card U)) /
    (∑ p ∈ profiles, weight p)

/-- The parity-dependent order event has probability tending to one. -/
theorem uniform_subgroup_order :
    Tendsto (fun n => fraction n (fun H => goodOrder n (Nat.card H))) atTop (𝓝 1) := by
  sorry

/-- With probability tending to one, the prime factors are exactly `{2}` in even
degree and `{2, 3}` in odd degree. -/
theorem uniform_subgroup_prime_factors :
    Tendsto (fun n => fraction n (fun H =>
      (Nat.card H).primeFactors = if n % 2 = 0 then {2} else {2, 3})) atTop (𝓝 1) := by
  sorry

/-- The normalized exponent of two converges in distribution to the standard normal,
with centering and scaling given by a positive saddle parameter in every degree `n ≥ 2`. -/
theorem uniform_subgroup_exponent_gaussian :
    ∃ r : ℕ → ℝ, (∀ n ≥ 2, 0 < r n) ∧
      (∀ n ≥ 2, ((n / 2 : ℕ) : ℝ) = r n / 2 + (r n)^2 / 3 + (r n)^4 / 96) ∧
      ∀ t : ℝ, Tendsto (fun n => fraction n (fun H =>
        (((Nat.card H).factorization 2 : ℝ) - exponentCenter n (r n)) /
          (r n / Real.sqrt 24) ≤ t))
        atTop (𝓝 (((gaussianReal 0 1) (Set.Iic t)).toReal)) := by
  sorry

/-- The uniform subgroup order law approaches the explicit model in total variation. -/
theorem uniform_subgroup_order_total_variation_model :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ n in atTop, ∀ orders : Set ℕ,
      |fraction n (fun H => Nat.card H ∈ orders) - orderModelProbability n orders| < ε := by
  sorry

/-- The explicit lower bound for the number of distinct subgroup orders in large degree. -/
theorem distinct_order_count_lower :
    ∃ N : ℕ, ∀ n ≥ N,
      (Real.log 2)^2 / 4 * Real.sqrt ((n : ℝ) / Real.log n) ≤ logCount n := by
  sorry

/-- The matching upper bound for the logarithmic count of distinct subgroup orders. -/
theorem distinct_order_count_upper :
    ∃ C : ℝ, 0 < C ∧ ∃ N : ℕ, ∀ n ≥ N,
      logCount n ≤ C * Real.sqrt ((n : ℝ) / Real.log n) := by
  sorry

/-- The logarithmic count of distinct subgroup orders is at most
`125 * √(n / log n)` in large degree. -/
theorem distinct_order_count_upper_explicit :
    ∃ N : ℕ, ∀ n ≥ N, logCount n ≤ 125 * Real.sqrt ((n : ℝ) / Real.log n) := by
  sorry

end Erdos1163
