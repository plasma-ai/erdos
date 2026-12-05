module

public import Mathlib.Analysis.SpecialFunctions.Log.Base
public import Mathlib.Data.ZMod.Basic
public import Mathlib.GroupTheory.OrderOfElement
public import Mathlib.GroupTheory.Perm.Finite
public import Mathlib.Probability.Distributions.Gaussian.Real
public import Mathlib.RingTheory.PowerSeries.Exp
public import Mathlib.RingTheory.PowerSeries.Substitution

/-!
# Erdős Problem 1162: counts and orders of subgroups of the symmetric group

Erdős and Turán posed both questions listed in [Erdős Problem 1162](https://erdosproblems.ai/problems/1162)
on erdosproblems.ai, which Plasma AI maintains.

> Give an asymptotic formula for the number of subgroups of $S_n$.
> Is there a statistical theorem on their order?

The [formulation on erdosproblems.ai](https://erdosproblems.ai/wiki/problems/group_theory/E1162),
maintained by Plasma AI, reads the second question as asking for a limit law for
the order of a uniformly chosen subgroup of `S_n`. We use that interpretation.

Pyber proved that the logarithm of the subgroup count has order `n²`, and Roney-Dougal and
Tracey proved that its base-two logarithm is `(1/16 + o(1)) n²`. They also gave a
lower bound on the order of a Sylow 2-subgroup of a uniformly chosen subgroup with
probability tending to one. In Theorem 1.3 of his manuscript, Amir Sarid gives the
explicit leading term `L_n`, written here as
`M_n = n! G_R [y^R] (1 + y/6)^ε exp(y/2 + y²/6 + y⁴/384)`
(`subgroupCountBenchmark` below), where `R = ⌊n/2⌋`, `ε = n mod 2` and `G_R` is the
number of subspaces of `(ZMod 2)^R`. His counting theorem gives relative error
`O(2^(-cn))` for some `c > 0`.

**Claim.** The number of subgroups of `S_n` divided by `M_n` tends to one. For a
uniformly chosen subgroup `H` of `S_n`, `(log₂ |H| - μ_n) / σ_n` converges in
distribution to the standard normal law, where `μ_n = 3R/4 + r²/24 - r/8`,
`σ_n = r/√24` and `r` is the positive root of `R = r/2 + r²/3 + r⁴/96`. In particular,
`log₂ |H| / n` tends to `3/8` in probability.

The first two theorems below state the counting asymptotic and the Gaussian law. The
other five record which steps need the upper half of the count.
`subgroup_count_benchmark_lower`, `subgroup_order_count_lower` and
`subgroup_order_concentration_count_lower` are lower bounds proved without it. The two
`_of_counting_asymptotic` theorems derive the order law and the concentration at `3/8`
from the counting asymptotic, which `subgroup_count_asymptotic` supplies.

The counting asymptotic is Sarid's theorem without its rate of convergence. Thomas F.
Bloom catalogs the question as [Erdős Problem 1162](https://www.erdosproblems.com/1162).
`formal-conjectures` (`FormalConjectures/ErdosProblems/1162.lean` at commit
`a02e7e522c5b06d487a9038b74ad0712e67ba674`) counts the same subgroups but leaves the
intended formula as an unspecified term, and it does not state the question about
orders. Nothing here is copied from it.

Each subgroup of `Equiv.Perm (Fin n)` counts once, so conjugate subgroups count
separately. `(n / 2 : ℕ)` is floor division. The hypotheses `hpos` and `hsaddle`
constrain `r n` only for `n ≥ 2`, where they have exactly one solution; the values at
`n = 0` and `n = 1` do not affect the limits. The leading term `M_n` is positive for
every `n`, so the ratio in `SubgroupCountingAsymptotic` never divides by zero, and
`Nat.card H ≥ 1`, so `Real.logb 2` is applied only to positive orders.

The seven theorems below have deliberate proof holes. `Solution.lean` supplies their
proofs, and Comparator checks them against these statements.
-/

@[expose] public section

open Filter ProbabilityTheory

open PowerSeries

namespace Erdos1162

/-- The proportion of subgroups of `Equiv.Perm (Fin n)` that satisfy `P`, each subgroup
counted once. -/
noncomputable def fraction (n : ℕ) (P : Subgroup (Equiv.Perm (Fin n)) → Prop) : ℝ :=
  (Nat.card {H : Subgroup (Equiv.Perm (Fin n)) // P H} : ℝ) /
    Nat.card (Subgroup (Equiv.Perm (Fin n)))

/-- The center `3 ⌊n/2⌋ / 4 + r² / 24 - r / 8` of the base-two logarithm of the
subgroup order. -/
noncomputable def center (n : ℕ) (r : ℝ) : ℝ :=
  3 * ((n / 2 : ℕ) : ℝ) / 4 + r ^ 2 / 24 - r / 8

/-- Sarid's explicit leading term `n! G_R [y^R] (1 + y/6)^ε exp(y/2 + y²/6 + y⁴/384)` for
the number of subgroups of the symmetric group, where `R = ⌊n/2⌋`, `ε = n mod 2` and `G_R`
is the number of subspaces of `(ZMod 2)^R`. -/
noncomputable def subgroupCountBenchmark (n : ℕ) : ℝ :=
  let R := n / 2
  let ε := n % 2
  n.factorial * (Nat.card (Submodule (ZMod 2) (Fin R → ZMod 2)) : ℝ) *
    coeff R ((1 + C (1 / 6 : ℝ) * X) ^ ε *
      (exp ℝ).subst (C (1 / 2 : ℝ) * X + C (1 / 6 : ℝ) * X ^ 2 + C (1 / 384 : ℝ) * X ^ 4))

/-- The number of subgroups of `Equiv.Perm (Fin n)` divided by the leading term tends
to one. -/
def SubgroupCountingAsymptotic : Prop :=
  Tendsto (fun n => (Nat.card (Subgroup (Equiv.Perm (Fin n))) : ℝ) / subgroupCountBenchmark n)
    atTop (nhds 1)

/-- The number of subgroups of `Equiv.Perm (Fin n)` divided by Sarid's explicit leading term
tends to one. -/
theorem subgroup_count_asymptotic : SubgroupCountingAsymptotic := by
  sorry

/-- For a uniform subgroup of `Equiv.Perm (Fin n)`, the standardized base-two logarithm of
its order converges in distribution to the standard normal law: the cumulative distribution
converges at every real threshold. For `n ≥ 2` the equation in `hsaddle` has exactly one
positive root, so `hpos` and `hsaddle` determine `r n`. -/
theorem subgroup_order_gaussian (r : ℕ → ℝ)
    (hpos : ∀ n ≥ 2, 0 < r n)
    (hsaddle : ∀ n ≥ 2, ((n / 2 : ℕ) : ℝ) = r n / 2 + (r n)^2 / 3 + (r n)^4 / 96)
    (t : ℝ) :
    Tendsto (fun n => fraction n (fun H =>
      (Real.logb 2 (Nat.card H) - center n (r n)) / (r n / Real.sqrt 24) ≤ t))
      atTop (nhds (((gaussianReal 0 1) (Set.Iic t)).toReal)) := by
  sorry

/-- Without an upper count hypothesis, the number of subgroups is eventually at least
`(1 - δ)` times the leading term, for every `δ > 0`. -/
theorem subgroup_count_benchmark_lower (δ : ℝ) (hδ : 0 < δ) :
    ∀ᶠ n in atTop, (1 - δ) * subgroupCountBenchmark n ≤
      (Nat.card (Subgroup (Equiv.Perm (Fin n))) : ℝ) := by
  sorry

/-- Without an upper count hypothesis, the number of subgroups at or below a normalized
order threshold is eventually at least the Gaussian probability, less any fixed
`δ > 0`, times the leading term. -/
theorem subgroup_order_count_lower (r : ℕ → ℝ)
    (hpos : ∀ n ≥ 2, 0 < r n)
    (hsaddle : ∀ n ≥ 2, ((n / 2 : ℕ) : ℝ) = r n / 2 + (r n)^2 / 3 + (r n)^4 / 96)
    (t δ : ℝ) (hδ : 0 < δ) :
    ∀ᶠ n in atTop, (((gaussianReal 0 1) (Set.Iic t)).toReal - δ) * subgroupCountBenchmark n ≤
      (Nat.card {H : Subgroup (Equiv.Perm (Fin n)) //
        (Real.logb 2 (Nat.card H) - center n (r n)) / (r n / Real.sqrt 24) ≤ t} : ℝ) := by
  sorry

/-- If the number of subgroups is asymptotic to the leading term, then for a uniform
subgroup the standardized base-two logarithm of its order converges in distribution to
the standard normal law. -/
theorem subgroup_order_gaussian_of_counting_asymptotic (hcount : SubgroupCountingAsymptotic)
    (r : ℕ → ℝ) (hpos : ∀ n ≥ 2, 0 < r n)
    (hsaddle : ∀ n ≥ 2, ((n / 2 : ℕ) : ℝ) = r n / 2 + (r n)^2 / 3 + (r n)^4 / 96)
    (t : ℝ) :
    Tendsto (fun n => fraction n (fun H =>
      (Real.logb 2 (Nat.card H) - center n (r n)) / (r n / Real.sqrt 24) ≤ t))
      atTop (nhds (((gaussianReal 0 1) (Set.Iic t)).toReal)) := by
  sorry

/-- Without an upper count hypothesis, the number of subgroups whose base-two log order per
point lies within `ε` of `3/8` is eventually at least `(1 - δ)` times the leading term. -/
theorem subgroup_order_concentration_count_lower (ε δ : ℝ) (hε : 0 < ε) (hδ : 0 < δ) :
    ∀ᶠ n in atTop, (1 - δ) * subgroupCountBenchmark n ≤
      (Nat.card {H : Subgroup (Equiv.Perm (Fin n)) //
        |Real.logb 2 (Nat.card H) / n - 3 / 8| < ε} : ℝ) := by
  sorry

/-- If the number of subgroups is asymptotic to the leading term, the base-two log order per
point of a uniform subgroup converges in probability to `3/8`. -/
theorem subgroup_order_concentration_of_counting_asymptotic (hcount : SubgroupCountingAsymptotic)
    (ε : ℝ) (hε : 0 < ε) : Tendsto (fun n => fraction n (fun H =>
      |Real.logb 2 (Nat.card H) / n - 3 / 8| < ε)) atTop (nhds 1) := by
  sorry

end Erdos1162
